"""Figures that were given but look wrong, common to both forms."""
from collections.abc import Iterator

from ..common import RULES, in_words
from ..income import hra_exemption
from ..tax import age_during_year
from .case import Ask, Case, not_given, rupees, today

# Our own signs of a typing mistake. They are not limits in the law.
UNUSUAL_AGE = (18, 100)
ALLOWANCES_PART_OF_SALARY = 10  # exempt LTA and the like above a tenth of salary
TDS_PERCENT_OF_RECEIPTS = 45  # the highest rate of tax is 42.744%
MOSTLY_SALARY_PERCENT = 75


def doubts(case: Case) -> Iterator[Ask]:
    yield from _person(case)
    yield from _filing_date(case)
    yield from _salary(case)
    yield from _late_salary(case)
    yield from _tax_paid(case)


def _person(case: Case) -> Iterator[Ask]:
    age, (low, high) = age_during_year(case.t.date_of_birth), UNUSUAL_AGE
    if not low <= age <= high and not case.is_family:
        yield Ask("age", f"The date of birth makes the person {age}. Is it right?", "Age changes the tax. A minor's income usually goes in a parent's return "
                  "(s.64(1A))", ["date_of_birth"])


def _filing_date(case: Case) -> Iterator[Ask]:
    field, filed_on = case.filing
    if filed_on < today():
        yield Ask("already_filed", f"Was this return really filed on {in_words(filed_on)}? If it has not been filed yet, on what date will it be?",
                  "That date has passed. The regimes that can be used, the interest and the late fee all depend on it", [field])


def _salary(case: Case) -> Iterator[Ask]:
    t, most_professional_tax, limits = case.t, RULES["professional_tax_portal_limit"], RULES["retirement_exempt_limits"]
    own_home = any(h.kind == "self_occupied" for h in t.house_properties)
    for i, s in enumerate(t.salaries, 1):
        at, known = f"salaries[{i}].", s.basic_plus_da + s.hra_received
        if s.employer_nps_80ccd2 and known + s.employer_nps_80ccd2 > s.gross_salary:
            yield Ask(f"nps_in_salary:{i}", "Does the gross salary include the employer's NPS contribution?",
                      "It must, as the contribution is deducted from it. Basic pay, HRA and the contribution together are more than the "
                      "gross salary", [at + "gross_salary", at + "employer_nps_80ccd2"])
        if p := s.retirement_pay:
            yield from _retirement(i, s.employer_category, p, limits)
        if not case.old_matters:
            continue
        extra = s.other_exempt_allowances_old_regime_only
        if extra and (extra * 100 > s.gross_salary * ALLOWANCES_PART_OF_SALARY or known and extra > s.gross_salary - known):
            yield Ask(f"allowances:{i}", f"What is the {rupees(extra)} of exempt allowances made of? Only the part really spent, such as on leave "
                      "travel, is exempt.",
                      "It is a large part of the salary, and the engine takes it as entered", [at + "other_exempt_allowances_old_regime_only"])
        if s.professional_tax > most_professional_tax:
            yield Ask(f"professional_tax:{i}", f"Is the professional tax of {rupees(s.professional_tax)} right for the whole year?",
                      f"The portal does not accept more than {rupees(most_professional_tax)}", [at + "professional_tax"])
        if own_home and hra_exemption(s):
            yield Ask(f"rent_and_own_home:{i}", "Rent is claimed for HRA and a self-occupied house is also entered. Is the rented home a different one, and "
                      "why is the owned one not lived in?", "HRA is exempt only for a home the person does not own. Both are fine if, say, "
                      "the own house is in another city",
                      [at + "rent_paid", "house_properties"])
    if case.old_matters and t.deductions.rent_paid_80gg and own_home:
        yield Ask("80gg_and_own_home", "80GG is claimed for rent, but a self-occupied house is also entered. Where is that house?",
                  "80GG is not allowed if the person owns a home where they live or work, or claims one elsewhere as self-occupied", ["deductions.rent_paid_80gg"])


def _late_salary(case: Case) -> Iterator[Ask]:
    """Relief u/s 89 rests on the earlier years' tax as entered, and a lower tax on a higher income makes it far too large."""
    for i, x in enumerate(case.t.late_salary, 1):
        if x.kind == "arrears" and any(y.tax_with_addition < y.tax for y in x.earlier_years):
            yield Ask(f"earlier_tax_falls:{i}", "For an earlier year, the tax with the arrears added is less than the tax without them. Are the two figures right, or were they swapped?",
                      "Tax hardly ever falls when income goes up. As entered, it makes the relief u/s 89 larger", [f"late_salary[{i}]"])


def _retirement(i: int, category: str, p, limits: dict) -> Iterator[Ask]:
    fields = [f"salaries[{i}].retirement_pay", f"salaries[{i}].employer_category"]
    if category == "pensioner" and (p.gratuity > limits["gratuity"] or p.leave_encashment > limits["leave_encashment"]):
        yield Ask(f"pensioner_employer:{i}", "Was the former employer the central or a state government?",
                  f"If not, only {rupees(limits['gratuity'])} of gratuity and {rupees(limits['leave_encashment'])} of leave encashment are exempt. "
                  "No limit was applied", fields)
    elif category in ("central_government", "state_government") and p.gratuity > limits["government_gratuity_portal"]:
        yield Ask(f"government_gratuity:{i}", f"Is the exempt gratuity of {rupees(p.gratuity)} right?",
                  f"The portal does not accept more than {rupees(limits['government_gratuity_portal'])} (VR 267)", fields)
    if p.retrenchment > limits["retrenchment"]:
        yield Ask(f"retrenchment:{i}", "Was the retrenchment compensation paid under a scheme approved by the Central Government?",
                  f"If not, only {rupees(limits['retrenchment'])} is exempt. The portal accepts no more than that in any case (VR 70, 188)", fields)
    if p.retrenchment and p.voluntary_retirement:
        yield Ask(f"retrenchment_and_vrs:{i}", "Was the payment for retrenchment or for voluntary retirement?", "The portal accepts only one of them (VR 72)",
                  fields)


def _tax_paid(case: Case) -> Iterator[Ask]:
    t, r = case.t, case.best
    if not_given(t, "tds_tcs") and not t.tds_tcs or r is None:
        return
    receipts = _receipts(case)
    if receipts is not None and t.tds_tcs * 100 > receipts * TDS_PERCENT_OF_RECEIPTS:
        yield Ask("tds_high", f"Is the TDS of {rupees(t.tds_tcs)} right? All receipts entered come to {rupees(receipts)}.",
                  "TDS is rarely this large a part of income. Some income may be missing, or the TDS mistyped", ["tds_tcs"])
    paid = t.tds_tcs + sum(p.amount for p in (*t.advance_tax, *t.self_assessment_tax))
    salary = r["salary"]["gross_salary"]
    if salary * 100 >= r["gross_total_income"] * MOSTLY_SALARY_PERCENT and paid * 2 < r["net_tax"] and r["net_tax"] >= RULES["advance_tax"]["threshold"]:
        yield Ask("tds_low", f"Are the salary of {rupees(salary)} and the tax paid of {rupees(paid)} both right?",
                  f"The tax comes to {rupees(r['net_tax'])}, and an employer must deduct it from salary. A zero may be extra, or some TDS missing",
                  ["salaries", "tds_tcs"])


def _receipts(case: Case) -> int | None:
    """Everything received before any deduction. None if part of it is income of someone else, for which TDS works differently."""
    t = case.t
    total = sum(s.gross_salary for s in t.salaries) + sum(h.annual_rent + h.arrears_of_rent_received for h in t.house_properties)
    o = t.other_sources
    total += o.savings_interest + o.deposit_interest + o.dividend + o.family_pension + o.other
    if case.is_itr3:
        return None
    if case.is_itr4:
        p = t.presumptive
        return total + t.ltcg_112a + sum(b.turnover for b in p.businesses) + sum(x.receipts for x in p.professions) if not p.goods_carriages else None
    if not case.is_itr2:
        return total + t.ltcg_112a
    if t.income_of_others or t.pass_through or t.spouse_income_5a or t.tds_details or t.startup_shares.earlier_tax_now_due:
        return None
    total += o.machinery_rent + o.compensation_interest + o.race_horse_receipts + sum(x.amount for x in (*o.flat_rate_income, *o.treaty_income))
    total += sum(x.received for x in o.insurance_payouts) + (o.provident_fund_withdrawn_early.income if o.provident_fund_withdrawn_early else 0)
    return total + sum(x.sale_price for x in (*t.sales, *t.crypto_sales))
