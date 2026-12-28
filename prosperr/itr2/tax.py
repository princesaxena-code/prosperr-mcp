"""Tax on total income: slab tax with agricultural income, special rates, rebate, surcharge with marginal relief, and cess."""
from fractions import Fraction
from typing import NamedTuple

from ..common import RULES, nearest, pct
from ..tax import rebate_87a, rebate_by_the_act, slab_tax, slabs_for


class Special(NamedTuple):
    """Income taxed at a flat rate."""
    name: str
    amount: int
    rate: Fraction  # per cent
    capped: bool = False  # surcharge limited to 15%
    exemption_turn: int = 0  # order in which the unused basic exemption is set against it; 0 if it cannot be
    free: int = 0  # part on which there is no tax: Rs 1.25 lakh u/s 112A
    fixed_surcharge: int = 0  # per cent, whatever the income: s.115BBE
    treaty: bool = False  # treaty rates carry no surcharge
    tax: int | None = None  # tax worked out separately, instead of a rate: s.111

    def tax_on(self, taxable: int, ignore: int) -> int:
        if self.tax is not None:
            return self.tax
        return nearest(max(Fraction(0), max(0, taxable - self.free) * self.rate / 100 - ignore))


class Person(NamedTuple):
    age: int
    resident: bool = True  # an ordinary resident or not ordinarily resident
    huf: bool = False

    def slabs(self, regime: str) -> list:
        """Higher exemptions of the old regime are for resident individuals only."""
        return slabs_for(regime, self.age if self.resident and not self.huf else 0)


class Income(NamedTuple):
    total: int  # total income
    dividend: int = 0  # part of the income taxed at slab rates on which surcharge is limited to 15%
    agricultural: int = 0  # net agricultural income, on top of total income
    special: tuple[Special, ...] = ()
    tax_to_ignore: int = 0  # land and buildings bought before 23 Jul 2024: s.112(1)(a) second proviso
    rebate_by_the_act: bool = False  # new regime: only to work out a warning, see act_differences.py

    @property
    def at_slab_rates(self) -> int:
        return max(0, self.total - sum(s.amount for s in self.special))


class Tax(NamedTuple):
    slab: int  # on income at slab rates, or on that plus agricultural income
    agricultural_relief: int  # tax on agricultural income plus the basic exemption, taken out again
    rebate: int
    special: tuple[tuple[Special, int, int], ...]  # (income, taxable part, tax)
    on_dividend: Fraction  # the dividend's share of slab tax

    @property
    def after_rebate(self) -> int:
        return max(0, self.slab - self.agricultural_relief) + sum(tax for _, _, tax in self.special) - self.rebate

    def on(self, which) -> int:
        return sum(tax for line, _, tax in self.special if which(line))


def _taxable_special(income: Income, regime: str, person: Person) -> list[tuple[Special, int]]:
    """Each special-rate income, less the basic exemption that income at slab rates did not use (residents only)."""
    unused = max(0, person.slabs(regime)[0][0] - income.at_slab_rates) if person.resident else 0
    taxable = {}
    for line in sorted(income.special, key=lambda s: s.exemption_turn):
        used = min(unused, line.amount) if line.exemption_turn else 0
        unused -= used
        taxable[id(line)] = line.amount - used
    return [(line, taxable[id(line)]) for line in income.special]


def _tax(at_slab_rates: int, special: list[tuple[Special, int]], income: Income, total: int, regime: str, person: Person) -> Tax:
    slabs, relief, agricultural = person.slabs(regime), 0, income.agricultural
    exemption, plain = slabs[0][0], slab_tax(at_slab_rates, slabs)
    slab = plain
    # FA 2026 s.2(2): agricultural income above Rs 5,000 counts only if the other income is above the exemption.
    if agricultural > RULES["agricultural_income_limit"] and at_slab_rates > exemption:
        slab, relief = slab_tax(at_slab_rates + agricultural, slabs), slab_tax(agricultural + exemption, slabs)
    lines = tuple((line, taxable, line.tax_on(taxable, income.tax_to_ignore if line.name == "long_term_112" else 0))
                  for line, taxable in special)
    rebate = 0
    if person.resident and not person.huf:
        # Old regime: rebate also covers tax at special rates, but not on gains u/s 112A (s.112A(6)).
        covered = sum(tax for line, _, tax in lines if line.name != "long_term_112A") if regime == "old" else 0
        if income.rebate_by_the_act and regime == "new":
            rebate = rebate_by_the_act(max(0, slab - relief), sum(tax for _, _, tax in lines), total)
        else:
            rebate = rebate_87a(max(0, slab - relief) + covered, at_slab_rates, total, regime)
    # The Act does not say how to split the slab tax: the utility gives dividends their share of the tax without agricultural
    # income. The rebate is taken off that share too.
    on_dividend = Fraction(max(0, plain - rebate) * min(income.dividend, at_slab_rates), at_slab_rates or 1)
    return Tax(slab, relief, rebate, lines, on_dividend)


def tax_before_surcharge(income: Income, regime: str, person: Person) -> Tax:
    return _tax(income.at_slab_rates, _taxable_special(income, regime, person), income, income.total, regime, person)


def _surcharge(total: int, capped_income: int, tax: Tax, regime: str) -> Fraction:
    """FA 2026 s.2(4) table row 10 (new regime) and First Schedule Paragraph F (old). The rates above 15% look only at income
    other than dividends and gains, and never apply to the tax on them. Leaves out the fixed surcharge of s.115BBE."""
    rates, limit = RULES[regime]["surcharge"], RULES["surcharge_limit_on_dividends_and_gains"]
    base = max((rate for floor, rate in rates if rate <= limit and total > floor), default=0)
    high = max((rate for floor, rate in rates if rate > limit and total - capped_income > floor), default=base)
    on_capped = tax.on_dividend + tax.on(lambda s: s.capped)
    others = tax.after_rebate - on_capped - tax.on(lambda s: s.fixed_surcharge or s.treaty)
    return (on_capped * base + others * high) / 100


def _fixed_surcharge(tax: Tax) -> int:
    return sum(pct(amount, line.fixed_surcharge) for line, _, amount in tax.special)


def _at_floor(floor: int, income: Income, tax: Tax, regime: str, person: Person) -> tuple[Tax, int]:
    """(tax, income on which surcharge is capped) if total income were only `floor`. The Act does not say which income to
    leave out: the utility fills the amount with untaxed income first, then the lowest rates."""
    left = floor - sum(line.amount for line, _, _ in tax.special if line.treaty)
    parts, lower = [], 0
    for upper, rate in person.slabs(regime):
        within = max(0, (income.at_slab_rates if upper is None else min(income.at_slab_rates, upper)) - lower)
        parts.append(((0, Fraction(rate), 1), None, within, 0))
        lower = upper or 0
    for line, taxable, _ in tax.special:
        if not line.treaty:
            untaxed = line.amount - taxable + min(line.free, taxable)
            order = {"long_term_112A": -1}.get(line.name, 0) if line.capped else 1
            parts += [((0, Fraction(0), order), line, untaxed, line.amount - taxable),
                      ((1 if line.fixed_surcharge else 0, line.rate, order), line, line.amount - untaxed, 0)]
    slab, special, capped = 0, {id(line): 0 for line, _, _ in tax.special}, 0
    for _, line, amount, exempt in sorted(parts, key=lambda p: p[0]):
        taken = min(amount, max(0, left))
        left -= taken
        if line is None:
            slab += taken
        else:
            special[id(line)] += max(0, taken - exempt)
            capped += taken if line.capped else 0
    lines = [(line, taxable if line.treaty else special[id(line)]) for line, taxable, _ in tax.special]
    # As in the utility, the dividend keeps the tax share it has in the full income.
    return _tax(slab, lines, income, floor, regime, person)._replace(on_dividend=tax.on_dividend), capped + min(income.dividend, slab)


def surcharge_with_relief(income: Income, tax: Tax, regime: str, person: Person) -> tuple[int, int]:
    """(surcharge, marginal relief). FA 2026 s.2(5) and Paragraph F: tax and surcharge cannot exceed those on Rs 50 lakh (or
    1, 2 or 5 crore) by more than the income above that amount."""
    capped = income.dividend + sum(s.amount for s in income.special if s.capped)
    fixed, normal = _fixed_surcharge(tax), nearest(_surcharge(income.total, capped, tax, regime))
    floor = max((f for f, _ in RULES[regime]["surcharge"] if income.total > f), default=None)
    if floor is None:
        return fixed, 0
    lower, capped_lower = _at_floor(floor, income, tax, regime, person)
    most = (lower.after_rebate + _fixed_surcharge(lower) + _surcharge(floor, capped_lower, lower, regime) + income.total - floor)
    after = nearest(min(Fraction(normal), max(Fraction(0), most - tax.after_rebate - fixed)))
    return fixed + after, normal - after


def tax_lines(income: Income, regime: str, person: Person) -> dict:
    """Every line from slab tax to tax with cess."""
    tax = tax_before_surcharge(income, regime, person)
    surcharge, relief = surcharge_with_relief(income, tax, regime, person)
    cess = pct(tax.after_rebate + surcharge, RULES["cess_percent"])
    return {"tax_at_slab_rates": tax.slab, "relief_on_agricultural_income": tax.agricultural_relief,
            "tax_at_special_rates": {line.name: {"income": line.amount, "taxable": taxable, "tax": amount}
                                     for line, taxable, amount in tax.special},
            "rebate_87A": tax.rebate, "tax_after_rebate": tax.after_rebate, "surcharge_before_relief": surcharge + relief,
            "marginal_relief": relief, "surcharge": surcharge, "cess": cess, "tax_with_cess": tax.after_rebate + surcharge + cess}
