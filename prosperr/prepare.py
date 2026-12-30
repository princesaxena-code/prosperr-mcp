"""Facts turned into the figures the computation uses: retirement payments, large employer contributions, rent and interest before a house was ready."""
from fractions import Fraction

from .common import RULES, nearest, to_date
from .models import CommonFacts, HouseProperty
from .retirement import with_exempt_retirement_pay

YEARS_OF_EARLIER_INTEREST = 5


def prepared(t: CommonFacts, warnings: list) -> CommonFacts:
    changed = {}
    if any(s.retirement_benefits for s in t.salaries) or t.employer_funds:
        salaries = [with_exempt_retirement_pay(s, warnings) for s in t.salaries]
        if extra := _employer_funds(t, warnings):
            salaries[0] = salaries[0].model_copy(update={"gross_salary": salaries[0].gross_salary + extra})
        changed["salaries"] = salaries
    if any(h.expected_rent or h.interest_before_completion for h in t.house_properties):
        changed["house_properties"] = [_house(h, warnings) for h in t.house_properties]
    return t.model_copy(update=changed) if changed else t


def _employer_funds(t: CommonFacts, warnings: list) -> int:
    """What s.17(2)(vii) and (viia) add to the salary, beyond what the Forms 16 hold. Rule 3B; Rule 16 from April 2026."""
    f = t.employer_funds
    if not f:
        return 0
    excess = max(0, f.contributed - RULES["employer_funds_limit"])
    earlier = min(f.earlier_excess + f.earlier_income_taxed, f.opening_balance)
    average = Fraction(f.opening_balance + f.closing_balance, 2)
    income = nearest((Fraction(excess, 2) + earlier) * f.income_of_year / average) if average else 0
    if excess + income:
        warnings.append(f"Employers' contributions to provident fund, NPS and superannuation above Rs {RULES['employer_funds_limit']}: Rs {excess} and Rs {income} of income on "
                        f"the excess are salary (s.17(2)(vii)). Rs {f.already_in_gross_salary} was already in the gross salary")
    return max(0, excess + income - f.already_in_gross_salary)


def _house(h: HouseProperty, warnings: list) -> HouseProperty:
    changed = {}
    if h.expected_rent:  # s.23(1): the higher of the two, unless a vacancy made the rent lower
        actual = h.annual_rent - h.unrealised_rent
        value = actual if h.vacant_part_of_year else max(actual, h.expected_rent)
        changed = {"annual_rent": value + h.unrealised_rent, "expected_rent": 0}
        if value > actual:
            warnings.append(f"The house is taxed on the rent it could fetch, Rs {value}, as the rent received was lower (s.23(1))")
    if h.interest_before_completion:
        years = to_date(RULES["fy_end"]).year - 1 - (h.completed_on.year - (h.completed_on.month < 4))
        share = nearest(Fraction(h.interest_before_completion, YEARS_OF_EARLIER_INTEREST)) if 0 <= years < YEARS_OF_EARLIER_INTEREST else 0
        changed |= {"loan_interest": h.loan_interest + share, "interest_before_completion": 0}
        warnings.append(f"Interest of the years before the house was ready: a fifth, Rs {share}, counts this year (s.24)" if share else
                        "Interest of the years before the house was ready counts only in the year it was ready and the next four (s.24): nothing this year")
    return h.model_copy(update=changed)
