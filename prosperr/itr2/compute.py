"""ITR-2: who can use it here, and one regime from income to net tax."""
from fractions import Fraction

from ..basis import on_portal, rupees
from ..common import RULES
from ..instalments import tax_at_years_rates
from ..interest import TaxPosition
from ..tax import age_during_year
from .allowed import allowed_facts
from .disclosures import schedules_to_fill
from .heads import Heads, income_by_head, with_spouse_interest
from .minimum_tax import foreign_tax_relief, room_for_credit, use_credits
from .models import Itr2Taxpayer
from .periods import arisen_by
from .residence import no_return_needed, wrong_for_residence
from .set_off_order import Outcome, cheapest
from .source_models import INDIVIDUAL_ONLY
from .startup import deferred_tax
from .tax import Income, Person, tax_lines
from .treaties import treaty_choices


def itr2_issues(t: Itr2Taxpayer) -> list[str]:
    self_occupied = sum(h.kind == "self_occupied" for h in t.house_properties)
    checks = [
        (t.has_business_income, "Business or professional income: use ITR-3 or ITR-4"),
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
        (RULES["buyback"] == "capital_gain" and any(s.bought_back and s.promoter for s in t.sales),
         "Shares bought back from a promoter bear extra tax (s.69(2) of the new Act), which is not worked out here: compute it by hand"),
        (t.spouse_income_5a is not None and t.residence == "non_resident" and bool(t.pass_through),
         "Portuguese Civil Code income together with pass-through income of a non-resident is not supported"),
    ]
    return [message for failed, message in checks if failed] + wrong_for_residence(t)


def _income_by_instalment(heads: Heads, best: Outcome, i: int) -> Income:
    """The income that had arisen by instalment `i`: gains, winnings and dividends count only once they arise (s.234C)."""
    pools, income = best.losses.pools, best.income
    dividend = arisen_by(income.dividend, heads.dividend_periods, i)
    gain = pools.get("short_term_slab", 0)
    earlier_gain = arisen_by(gain, heads.gain_periods["short_term_slab"], i) if gain else 0
    slab = max(0, income.at_slab_rates - (income.dividend - dividend) - (gain - earlier_gain))
    lines, flat = [], {line.name: periods for line, periods in heads.flat}
    for line in income.special:
        periods = flat.get(line.name) or heads.gain_periods[line.name]
        lines.append(line._replace(amount=arisen_by(line.amount, periods, i)))
    land = pools.get("long_term_112", 0)
    share = Fraction(next((x.amount for x in lines if x.name == "long_term_112"), 0), land) if land else Fraction(1)
    return Income(slab + sum(x.amount for x in lines), dividend, income.agricultural, tuple(lines), rupees(income.tax_to_ignore * share))


def _with_best_treaty_use(facts: Itr2Taxpayer, regime: str, person: Person, warnings: list) -> tuple[Heads, Outcome]:
    options = []
    for choice in treaty_choices(facts):
        notes: list = []
        heads = income_by_head(choice, regime, notes)
        options.append((heads, cheapest(with_spouse_interest(choice), heads, regime, person), notes))
    heads, best, notes = min(options, key=lambda option: option[1].tax)
    warnings += notes + best.warnings
    return heads, best


def _with_best_royalty_claim(facts: Itr2Taxpayer, regime: str, person: Person, warnings: list) -> tuple[Heads, Outcome]:
    """s.115JEE: minimum tax is only for someone who claims 80QQB or 80RRB, so leaving them out can cost less this year."""
    credits = sum(c.amount for c in facts.minimum_tax_credits)

    def after_credit(x: Outcome) -> tuple[int, int]:
        """(tax less the earlier credit that can be used, that credit)"""
        used = min(credits, room_for_credit(x.lines["tax_with_cess"], x.income.total, x.royalty, regime))
        return x.tax - used, used
    claimed: list = []
    heads, best = _with_best_treaty_use(facts, regime, person, claimed)
    if regime == "old" and (facts.deductions.section_80qqb or facts.deductions.section_80rrb):
        without: list = []
        d = facts.deductions.model_copy(update={"section_80qqb": 0, "section_80rrb": 0})
        plain_heads, plain = _with_best_treaty_use(facts.model_copy(update={"deductions": d}), regime, person, without)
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


def income_and_tax(t: Itr2Taxpayer, regime: str) -> tuple[dict, TaxPosition]:
    """Everything up to net tax: the lines to report, and the figures interest and fees need."""
    warnings: list = []
    huf, facts = t.status == "huf", allowed_facts(t, warnings)
    person = Person(age_during_year(t.date_of_birth) if t.is_resident and not huf else 0, t.is_resident, huf)
    heads, best = _with_best_royalty_claim(facts, regime, person, warnings)
    lines, income = best.lines, best.income

    credit, credit_left = 0, {}
    if t.minimum_tax_credits and regime == "new" and not RULES["minimum_tax"]["credit_in_new_regime"]:
        warnings.append("Minimum tax credit cannot be used in the new regime (s.115JD(7))")
    elif t.minimum_tax_credits:
        credit, credit_left = use_credits(t, room_for_credit(lines["tax_with_cess"], income.total, best.royalty, regime), warnings)
        if credit and regime == "new":
            warnings.append(f"Minimum tax credit of Rs {credit} was used in the new regime, as s.206(2)(i) of the new Act allows it whatever the regime. The earlier Act did not, and "
                            "nobody knows yet what the portal will do: check with a tax professional before filing")
    if RULES["fpi_government_securities_exempt"] and (any(x.kind in ("fpi_income", "fpi_interest_194LD") for x in t.other_sources.flat_rate_income) or any(s.special_section == "115AD" for s in t.sales)):
        warnings.append("Foreign portfolio investor: from April 2026 interest and gains on Government securities are exempt (Schedule VI, no. 13D). Leave them out")
    exemption = person.slabs(regime)[0][0]
    deferred = deferred_tax(t, heads, best.losses, income, exemption, lines, best.minimum)
    due = best.tax - deferred + t.startup_shares.earlier_tax_now_due - credit
    relief = min(t.relief_section_89, max(0, due))
    if relief and not (heads.salary["gross_salary"] or t.other_sources.family_pension):
        warnings.append("Section 89 relief not allowed: there is no salary or family pension")
        relief = 0
    foreign, credit_lost = foreign_tax_relief(t, income, lines, best.minimum, warnings)
    reliefs = relief + sum(foreign.values())
    credit_earned = max(0, best.minimum.tax - lines["tax_with_cess"] - credit_lost)

    def net(tax: int) -> int:
        return max(0, max(tax, best.minimum.tax) - deferred + t.startup_shares.earlier_tax_now_due - credit - reliefs)

    def tax_by_instalment(i: int) -> int:
        part = tax_lines(_income_by_instalment(heads, best, i), regime, person)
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
        "total_income": income.total, "agricultural_income_for_rate": t.agricultural_income,
        "losses_carried_forward": best.losses.carried_forward, "earlier_losses_carried_forward": best.losses.by_year,
        "dividend_with_limited_surcharge": income.dividend, **lines, 
        "minimum_tax": {"deductions_added_back": best.royalty, "adjusted_total_income": best.minimum.income, "tax": best.minimum.tax},
        "startup_share_tax_put_off": deferred, "startup_share_tax_now_due": t.startup_shares.earlier_tax_now_due,
        "minimum_tax_credit_used": credit, "minimum_tax_credit_earned": credit_earned, "minimum_tax_credits_left": credit_left,
        "relief_89": relief, **foreign, "net_tax": net(lines["tax_with_cess"]),
        "schedules_to_fill": schedules_to_fill(t, income.total),
    }
    position = TaxPosition(
        tax=result["net_tax"], tax_by_instalment=tax_by_instalment, age=person.age, total_income=income.total,
        gti=best.gross_total_income + exempt_gains, exemption=exemption,
        must_file=t.residence == "resident" and t.disclosures.has_foreign_assets,
        need_not_file=no_return_needed(t.residence, lines["tax_at_special_rates"], best.gross_total_income, t.tds_tcs))
    return result, position
