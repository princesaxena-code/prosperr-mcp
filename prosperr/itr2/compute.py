"""ITR-2: who can use it here, and one regime from income to net tax."""
from datetime import date
from fractions import Fraction

from ..basis import on_portal, rupees
from ..business.profit import Filing
from ..common import RULES, to_date
from ..income import stock_issue
from ..instalments import tax_at_years_rates
from ..interest import TaxPosition
from ..tax import age_during_year
from .allowed import allowed_facts
from .business_losses import BUSINESS_POOLS
from .disclosures import schedules_to_fill
from .heads import Heads, income_by_head, with_spouse_interest
from .minimum_tax import foreign_tax_relief, room_for_credit, use_credits
from .models import Itr2Taxpayer
from .periods import arisen_by
from .promoter import PREFIX, extra_tax
from .residence import no_return_needed, wrong_for_residence
from .set_off_order import Outcome, cheapest
from .source_models import INDIVIDUAL_ONLY
from .startup import deferred_tax
from .tax import Income, Person, tax_lines
from .treaties import treaty_choices


def itr2_issues(t: Itr2Taxpayer) -> list[str]:
    return (["Business or professional income: use ITR-3 or ITR-4"] if t.has_business_income else []) + shared_issues(t)


def shared_issues(t: Itr2Taxpayer) -> list[str]:
    """What ITR-3 cannot take either."""
    self_occupied = sum(h.kind == "self_occupied" for h in t.house_properties)
    of_a_business = any(s.became_stock_on or s.industrial_undertaking for s in t.sales) or any(h.kind == "unsold_stock" for h in t.house_properties)
    checks = [
        (self_occupied > RULES["max_self_occupied_houses"],
         "Only two houses can be self-occupied (s.23(4)): enter the others as let_out, with the rent they could fetch as annual_rent"),
        (t.status == "huf" and bool(t.salaries or t.income_of_others or t.spouse_income_5a),
         "A Hindu undivided family cannot have salary, a spouse's or a child's income"),
        (t.status == "huf" and (t.other_sources.family_pension > 0 or t.retirement_accounts_abroad.income_accrued > 0
                                or t.startup_shares.value_taxed_this_year > 0),
         "A Hindu undivided family cannot have a family pension, retirement accounts abroad or start-up shares from an employer"),
        (t.status == "huf" and (any(x.kind in INDIVIDUAL_ONLY for x in t.other_sources.flat_rate_income)
                                or any(s.special_section in ("115ACA", "115AD", "115E") for s in t.sales)),
         "A Hindu undivided family cannot have income that sections 115ACA, 115AD, 115BBA, 115BBF or 115E give to individuals"),
        (t.spouse_income_5a is not None and t.residence == "non_resident" and bool(t.pass_through),
         "Portuguese Civil Code income together with pass-through income of a non-resident is not supported"),
    ]
    checks.append((bool(stock_issue(t)), stock_issue(t)))
    if of_a_business and not hasattr(t, "businesses"):
        checks.append((True, "Stock-in-trade and industrial undertakings belong to a business: use ITR-3"))
    return [message for failed, message in checks if failed] + wrong_for_residence(t)


def _income_by_instalment(heads: Heads, best: Outcome, i: int, business_started: date | None) -> Income:
    """The income that had arisen by instalment `i`: gains, winnings and dividends count only once they arise (s.234C)."""
    pools, income = best.losses.pools, best.income
    dividend = arisen_by(income.dividend, heads.dividend_periods, i)
    gain = pools.get("short_term_slab", 0)
    earlier_gain = arisen_by(gain, heads.gain_periods["short_term_slab"], i) if gain else 0
    not_yet = 0
    if business_started and i < 4 and business_started > to_date(RULES["advance_tax"]["income_counted_until"][i]):
        not_yet = sum(pools.get(pool, 0) for pool in (*BUSINESS_POOLS, "presumptive"))  # s.234C(1), first proviso (c)
    if on_portal() and heads.business and i < 3:
        not_yet = max(not_yet, heads.business.due_in_march)
    slab = max(0, income.at_slab_rates - (income.dividend - dividend) - (gain - earlier_gain) - not_yet)
    lines, flat = [], {line.name: periods for line, periods in heads.flat}
    for line in income.special:
        if line.name.startswith(PREFIX):
            continue
        periods = flat.get(line.name) or heads.gain_periods[line.name]
        lines.append(line._replace(amount=arisen_by(line.amount, periods, i)))
    lines += extra_tax({pool: sum(p[:i + 1]) for pool, p in heads.promoter.items()}, {x.name: x.amount for x in lines})
    land = pools.get("long_term_112", 0)
    share = Fraction(next((x.amount for x in lines if x.name == "long_term_112"), 0), land) if land else Fraction(1)
    return Income(slab + sum(x.amount for x in lines), dividend, income.agricultural, tuple(lines), rupees(income.tax_to_ignore * share))


def _with_best_treaty_use(facts: Itr2Taxpayer, regime: str, person: Person, warnings: list, filing: Filing | None) -> tuple[Heads, Outcome]:
    options = []
    for choice in treaty_choices(facts):
        notes: list = []
        heads = income_by_head(choice, regime, notes, filing)
        if heads.business and heads.business.farm:
            choice = choice.model_copy(update={"agricultural_income": choice.agricultural_income + heads.business.farm})
        options.append((heads, cheapest(with_spouse_interest(choice), heads, regime, person), notes))
    heads, best, notes = min(options, key=lambda option: option[1].tax)
    warnings += notes + best.warnings
    return heads, best


def _with_best_royalty_claim(facts: Itr2Taxpayer, regime: str, person: Person, warnings: list, filing: Filing | None) -> tuple[Heads, Outcome]:
    """s.115JEE: minimum tax is only for someone who claims 80QQB or 80RRB, so leaving them out can cost less this year."""
    credits, lower = sum(c.amount for c in facts.minimum_tax_credits), getattr(facts, "ifsc_unit_income", 0)

    def after_credit(x: Outcome) -> tuple[int, int]:
        """(tax less the earlier credit that can be used, that credit)"""
        used = min(credits, room_for_credit(x.lines["tax_with_cess"], x.income.total, x.royalty, regime, lower))
        return x.tax - used, used
    claimed: list = []
    heads, best = _with_best_treaty_use(facts, regime, person, claimed, filing)
    if regime == "old" and (facts.deductions.section_80qqb or facts.deductions.section_80rrb):
        without: list = []
        d = facts.deductions.model_copy(update={"section_80qqb": 0, "section_80rrb": 0})
        plain_heads, plain = _with_best_treaty_use(facts.model_copy(update={"deductions": d}), regime, person, without, filing)
        (tax, used), (plain_tax, plain_used) = after_credit(best), after_credit(plain)
        if plain_tax < tax:
            more_credit = max(0, best.minimum.tax - best.lines["tax_with_cess"]) + plain_used - used
            choice = (f"Claiming 80QQB and 80RRB brings in minimum tax (s.115JC): the tax is Rs {tax} with them and Rs {plain_tax} without them. "
                      f"Claiming leaves up to Rs {more_credit} more credit for later years in the old regime. ")
            if not d.claim_royalties_despite_minimum_tax:
                warnings += [*without, choice + "They were left out. Set claim_royalties_despite_minimum_tax to claim them"]
                return plain_heads, plain
            claimed.append(choice + "They were claimed, as asked")
    warnings += claimed
    return heads, best


def income_and_tax(t: Itr2Taxpayer, regime: str, filing: Filing | None = None) -> tuple[dict, TaxPosition]:
    """Everything up to net tax: the lines to report, and the figures interest and fees need. `filing` is for ITR-3: see itr3/compute.py."""
    warnings: list = []
    huf, facts = t.status == "huf", allowed_facts(t, warnings)
    person = Person(age_during_year(t.date_of_birth) if t.is_resident and not huf else 0, t.is_resident, huf)
    heads, best = _with_best_royalty_claim(facts, regime, person, warnings, filing)
    lines, income = best.lines, best.income

    credit, credit_left = 0, {}
    if t.minimum_tax_credits and regime == "new" and not RULES["minimum_tax"]["credit_in_new_regime"]:
        warnings.append("Minimum tax credit cannot be used in the new regime (s.115JD(7))")
    elif t.minimum_tax_credits:
        credit, credit_left = use_credits(t, room_for_credit(lines["tax_with_cess"], income.total, best.royalty, regime, getattr(t, "ifsc_unit_income", 0)), warnings)
        if credit and regime == "new":
            warnings.append(f"Minimum tax credit of Rs {credit} was used in the new regime, as s.206(2)(i) of the new Act allows it whatever the regime. The earlier Act did not, and "
                            "nobody knows yet what the portal will do: check with a tax professional before filing")
    if RULES["fpi_government_securities_exempt"] and (any(x.kind in ("fpi_income", "fpi_interest_194LD") for x in t.other_sources.flat_rate_income) or any(s.special_section == "115AD" for s in t.sales)):
        warnings.append("Foreign portfolio investor: from April 2026 interest and gains on Government securities are exempt (Schedule VI, no. 13D). Leave them out")
    if RULES["promoter_buyback_extra_percent"] and any(s.promoter and s.bought_back and s.treaty for s in t.sales):
        warnings.append("Buy-back from a promoter with a tax treaty: the treaty's rate was compared with the Act's rate and the extra tax together (s.69(2) and s.159(4) of the new Act), and the lower "
                        "one used. Check that the treaty's article covers this gain")
    if t.spouse_income_5a and heads.promoter:
        warnings.append("The extra tax of a promoter was worked out on half of the gain, as the gain itself is shared (s.10 of the new Act). The other half belongs in the spouse's return, also with the extra tax. "
                        "The Act does not say this in so many words: check with a tax professional")
    if any(line.name.startswith(PREFIX) for line in income.special):
        warnings.append("Shares bought back from a promoter bear extra tax (s.69(2) of the new Act). It was worked out on the gain left after losses, without taking off "
                        "the Rs 1.25 lakh or an unused basic exemption, as the Act does not say: check with a tax professional")
    exemption = person.slabs(regime)[0][0]
    deferred = deferred_tax(t, heads, best.losses, income, exemption, lines, best.minimum)
    due = best.tax - deferred + t.startup_shares.earlier_tax_now_due - credit
    relief = min(t.relief_section_89, max(0, due))
    if relief and not (heads.salary["gross_salary"] or t.other_sources.family_pension):
        warnings.append("Section 89 relief not allowed: there is no salary or family pension")
        relief = 0
    foreign, credit_lost = foreign_tax_relief(t, income, lines, best.minimum, warnings)
    member = heads.business.association_share if heads.business else 0  # s.86 and 110: relief at the average rate of tax
    association = {"relief_share_of_association": rupees(Fraction(best.tax * min(member, income.total), income.total or 1))} if member else {}
    reliefs = relief + sum(foreign.values()) + sum(association.values())
    credit_earned = max(0, best.minimum.tax - lines["tax_with_cess"] - credit_lost)

    def net(tax: int) -> int:
        return max(0, max(tax, best.minimum.tax) - deferred + t.startup_shares.earlier_tax_now_due - credit - reliefs)

    def tax_by_instalment(i: int) -> int:
        part = tax_lines(_income_by_instalment(heads, best, i, getattr(t, "first_business_started_on", None)), regime, person)
        return net(tax_at_years_rates(part["tax_after_rebate"] + part["rebate_87A"], lines) if on_portal() else part["tax_with_cess"])

    exempt_gains = sum(sum(x.get("exemptions", {}).values()) for x in heads.gain_lines)
    result = {
        "regime": regime, "usable": True, "issues": [], "warnings": list(dict.fromkeys(warnings)),
        "salary": heads.salary, "salary_of_spouse_taxed_here": heads.salary_income - heads.salary["income_from_salary"],
        "income_from_house_property": heads.house,
        "house_property_loss_set_off": best.losses.set_off["house_property_loss"],
        "other_sources": heads.source_lines, "race_horses": heads.race_horses,
        "capital_gains": {"sales": heads.gain_lines, "by_rate": heads.gains,
                          "after_losses": {k: v for k, v in best.losses.pools.items() if k != "other_heads" and k in heads.gains},
                          "tax_on_old_land_ignored": heads.tax_to_ignore},
        "losses_set_off": {k: v for k, v in best.losses.set_off.items() if v}, "losses_set_off_against": best.losses.against,
        "gross_total_income": best.gross_total_income, "deductions_chapter_via": best.deductions,
        "total_income": income.total, "agricultural_income_for_rate": income.agricultural,
        "losses_carried_forward": best.losses.carried_forward, "earlier_losses_carried_forward": best.losses.by_year,
        "dividend_with_limited_surcharge": income.dividend, **lines, 
        "minimum_tax": {"deductions_added_back": best.royalty, "adjusted_total_income": best.minimum.income, "tax": best.minimum.tax},
        "startup_share_tax_put_off": deferred, "startup_share_tax_now_due": t.startup_shares.earlier_tax_now_due,
        "minimum_tax_credit_used": credit, "minimum_tax_credit_earned": credit_earned, "minimum_tax_credits_left": credit_left,
        "relief_89": relief, **foreign, **association, "net_tax": net(lines["tax_with_cess"]),
        "schedules_to_fill": schedules_to_fill(t, income.total, heads.due_date),
    }
    if heads.business:
        b = heads.business  # as it counts here: after the spouse's half, and with a business of others that is taxed here
        losses = b.depreciation_left + sum(max(0, -x) for x in (b.ordinary, b.speculation, b.specified))
        result["business"] = {**b.lines, "income_or_loss": b.income - losses, "losses_and_unused_depreciation": losses, "taxable_profits": heads.business.taxable_profits, "income_after_losses": sum(best.losses.pools.get(pool, 0) for pool in (*BUSINESS_POOLS, "presumptive"))}
    position = TaxPosition(
        tax=result["net_tax"], tax_by_instalment=tax_by_instalment, age=person.age, total_income=income.total,
        gti=best.gross_total_income + exempt_gains, exemption=exemption,
        must_file=t.residence == "resident" and t.disclosures.has_foreign_assets,
        need_not_file=no_return_needed(t.residence, lines["tax_at_special_rates"], best.gross_total_income, t.tds_tcs))
    return result, position
