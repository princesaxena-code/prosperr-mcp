"""Income under each head for the year, before losses are set off, with income shared with or received through others."""
from datetime import date
from fractions import Fraction
from typing import NamedTuple

from ..basis import on_portal
from ..business.profit import BusinessIncome, Filing, business_income
from ..common import RULES, to_date
from ..income import house_property_income, salary_income
from ..models import CommonFacts
from .gains import capital_gains
from .models import Itr2Taxpayer
from .periods import NONE, Periods, add, in_period
from .rates import percent, special
from .shared_models import IncomeByHead, IncomeOfOthers
from .source_models import FlatRateIncome
from .sources import other_sources
from .tax import Special
from .treaties import ordinary_rate, treaty_rate

GAIN_POOLS = ("short_term_slab", "short_term_111A", "long_term_112", "long_term_112A")


class Heads(NamedTuple):
    salary: dict
    salary_income: int  # with a spouse's salary taxed here
    house: int  # negative for a loss
    sources: int  # other sources at slab rates; negative for a loss
    source_lines: dict
    dividend: int  # part of `sources`, after any loss under the same head
    dividend_periods: Periods
    race_horses: int
    gains: dict[str, int]
    gain_periods: dict[str, Periods]
    treaty_rates: dict[str, Fraction]
    tax_to_ignore: int
    gain_lines: list[dict]
    flat: list[tuple[Special, Periods]]  # income at a flat rate
    filing: Filing | None = None  # only in ITR-3
    business: BusinessIncome | None = None
    promoter: dict[str, Periods] = {}  # gains of a promoter on a buy-back, by rate

    @property
    def due_date(self) -> date:
        return self.filing.due if self.filing else to_date(RULES["due_date"])

    def winnings(self) -> dict[str, Special]:
        """Income at a flat rate that a house or other-source loss can be set against. s.70 and 71 allow it and s.58(4) bars only expenditure and
        allowances from winnings u/s 115BB. s.115BBE and 115BBH bar it, and s.115BBJ taxes net online winnings whatever the rest of the
        Act says. The portal has no place for it. From April 2026, s.194(1) of the new Act taxes all winnings irrespective of its
        other provisions, so it is barred for them too."""
        if on_portal() or not RULES["losses"]["against_winnings"]:
            return {}
        return {line.name: line for line, _ in self.flat if line.name.startswith("lottery")}


class _Totals:
    """Running totals of everything but salary."""

    def __init__(self):
        self.house = self.sources = self.dividend = 0
        self.dividend_periods = NONE
        self.gains: dict[str, Periods] = {}
        self.crypto = NONE
        self.flat: list[tuple[str, int, Periods, Fraction | None]] = []
        self.promoter: dict[str, Periods] = {}

    def add(self, x: IncomeByHead) -> None:
        self.house += x.house_property
        self.sources += x.other_sources + x.dividend
        self.dividend += x.dividend
        self.dividend_periods = add(self.dividend_periods, in_period(x.dividend, x.arisen_on))
        self.crypto = add(self.crypto, in_period(x.crypto, x.arisen_on))
        for pool in GAIN_POOLS:
            if amount := getattr(x, pool):
                self.gains[pool] = add(self.gains.get(pool, NONE), in_period(amount, x.arisen_on))

    def halve(self) -> None:
        """s.5A: each spouse is taxed on half of the income under every head but salary."""
        def half(periods: Periods) -> Periods:
            return tuple(half_of(p) for p in periods)
        self.house, self.sources, self.dividend = half_of(self.house), half_of(self.sources), half_of(self.dividend)
        self.dividend_periods, self.crypto = half(self.dividend_periods), half(self.crypto)
        self.gains, self.promoter = ({pool: half(p) for pool, p in x.items()} for x in (self.gains, self.promoter))
        self.flat = [(name, half_of(amount), half(p), rate) for name, amount, p, rate in self.flat]


def half_of(amount: int) -> int | Fraction:
    """Half a rupee is dropped only at total income (s.288A). The portal takes whole rupees, so there it is rounded up."""
    if amount % 2 and not on_portal():
        return Fraction(amount, 2)
    return (abs(amount) + 1) // 2 * (1 if amount >= 0 else -1)


def _flat_rate(items: list[FlatRateIncome], resident: bool, warnings: list) -> list[tuple[str, int, Periods, Fraction | None]]:
    out = []
    for x in items:
        rate = treaty_rate(x.treaty, percent(x.kind), resident, warnings)
        out.append((x.kind, x.amount, in_period(x.amount, x.received_on), rate))
    return out


def _less_minor_exemption(x: IncomeOfOthers) -> tuple[IncomeOfOthers, int]:
    """(a minor child's income without the exempt part, that part). s.10(32): Rs 1,500 for each child. The Act does not say which
    income it comes off: slab-rate income first."""
    left, change = RULES["minor_child_exemption"], {}
    for name in ("other_sources", "dividend", "house_property", *GAIN_POOLS, "crypto"):
        exempt = min(left, max(0, getattr(x, name)))
        change[name] = getattr(x, name) - exempt
        left -= exempt
    return x.model_copy(update=change), RULES["minor_child_exemption"] - left


def with_spouse_interest(t: Itr2Taxpayer) -> CommonFacts:
    """The taxpayer with half of their own savings and deposit interest, for the limits of s.80TTA and 80TTB, if s.5A applies."""
    if not t.spouse_income_5a:
        return t
    o = t.other_sources
    return t.model_copy(update={"other_sources": o.model_copy(update={
        "savings_interest": half_of(o.savings_interest), "deposit_interest": half_of(o.deposit_interest)})})


def income_by_head(t: Itr2Taxpayer, regime: str, warnings: list, filing: Filing | None = None) -> Heads:
    """`filing` is given for ITR-3 only, and brings in the business income."""
    o, resident, totals = t.other_sources, t.is_resident, _Totals()
    salary = salary_income(t, regime, warnings)
    gains = capital_gains(t.sales, t.withdrawn_exemptions, t.crypto_sales, resident, warnings)
    sources = other_sources(t, o, regime, gains.buyback_dividend, resident, warnings)
    accounts = t.retirement_accounts_abroad
    if resident and t.residence == "resident":
        accounts_income = accounts.income_accrued - accounts.deferred + accounts.withdrawn  # s.89A, Rule 21AAA
    else:
        accounts_income = 0
    totals.house, totals.sources = house_property_income(t, regime), sources.net + accounts_income
    totals.dividend, totals.dividend_periods = sources.dividend, sources.dividend_periods
    totals.gains, totals.crypto, totals.promoter = dict(gains.periods), gains.crypto, dict(gains.promoter)
    totals.flat = _flat_rate(o.flat_rate_income, resident, warnings)
    totals.flat += [(x.kind, x.amount, in_period(x.amount, None), ordinary_rate(x, resident, [])) for x in o.treaty_income
                    if ordinary_rate(x, resident, []) is not None]
    if not resident:  # s.115A(1)(a)(i): all dividends, with no deduction
        periods = add(tuple(o.dividend_by_period) if o.dividend_by_period else in_period(o.dividend, None), gains.buyback_dividend)
        if sum(periods):
            totals.flat.append(("dividend_115A", sum(periods), periods, None))
    race_horses, business = sources.race_horses, None
    if filing:
        elsewhere = salary["income_from_salary"] + totals.house + totals.sources + race_horses + sum(map(sum, totals.gains.values()))
        business = business_income(t, regime, filing.due, elsewhere, warnings)
        for gain, sold_on in business.gains:  # s.50: always short-term, at slab rates
            totals.gains["short_term_slab"] = add(totals.gains.get("short_term_slab", NONE), in_period(gain, sold_on))
    if t.spouse_income_5a:
        totals.add(t.spouse_income_5a)
        for pool in GAIN_POOLS[1:]:
            if amount := getattr(t.spouse_income_5a, f"promoter_{pool}"):
                totals.promoter[pool] = add(totals.promoter.get(pool, NONE), in_period(amount, t.spouse_income_5a.arisen_on))
        if business:
            business = business.with_spouse(t.spouse_income_5a, half_of)
        totals.flat += _flat_rate(t.spouse_income_5a.flat_rate_income, resident, warnings)
        race_horses = half_of(race_horses + t.spouse_income_5a.race_horses)
        totals.halve()
    exemption = 0
    for x in (*t.income_of_others, *t.pass_through):
        if regime == "old" and isinstance(x, IncomeOfOthers) and x.whose == "minor_child":  # not in the new regime: s.115BAC(2)(i)
            x, exempt = _less_minor_exemption(x)
            exemption += exempt
        totals.add(x)
        totals.flat += _flat_rate(x.flat_rate_income, resident, warnings)
        if business and isinstance(x, IncomeOfOthers):
            business = business._replace(ordinary=business.ordinary + x.business)

    crypto = in_period(sum(totals.crypto), None) if on_portal() else totals.crypto  # its s.234C formula does not look at when crypto was sold
    flat = [("crypto", sum(crypto), crypto, None)] if sum(crypto) else []
    lines = [(special(name if rate is None else f"{name}_treaty_{float(rate):g}", amount, regime, rate), periods)
             for name, amount, periods, rate in flat + _merged(totals.flat) if amount]
    if o.provident_fund_withdrawn_early:
        pf = o.provident_fund_withdrawn_early
        lines.append((Special("provident_fund_withdrawn_early", pf.income, Fraction(0), tax=pf.tax), in_period(pf.income, None)))
    return Heads(
        salary=salary, salary_income=salary["income_from_salary"] + sum(x.salary for x in t.income_of_others),
        house=totals.house, sources=totals.sources,
        source_lines={**sources.lines, "retirement_accounts_abroad": accounts_income, "minor_child_exemption": exemption,
                      "income_from_other_sources": totals.sources},
        dividend=max(0, min(totals.dividend, totals.sources)), dividend_periods=totals.dividend_periods, race_horses=race_horses,
        gains={pool: sum(p) for pool, p in totals.gains.items()}, gain_periods=totals.gains,
        treaty_rates=gains.treaty_rates, tax_to_ignore=half_of(gains.tax_to_ignore) if t.spouse_income_5a else gains.tax_to_ignore,
        gain_lines=gains.lines, flat=lines, filing=filing, business=business, promoter=totals.promoter)


def _merged(items: list) -> list:
    """One line for each kind and rate."""
    out: dict = {}
    for name, amount, periods, rate in items:
        before = out.get((name, rate), (0, NONE))
        out[name, rate] = (before[0] + amount, add(before[1], periods))
    return [(name, amount, periods, rate) for (name, rate), (amount, periods) in out.items()]
