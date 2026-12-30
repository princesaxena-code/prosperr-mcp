"""Taxpayer input. All amounts are whole rupees. No name or PAN is ever needed."""
from datetime import date
from typing import Any, Literal

from pydantic import Field, ModelWrapValidatorHandler, model_validator

from .base import Base, Rupees
from .salary_models import EmployerFunds, LateSalary, RetirementBenefits
from .years import FILES, FIRST, in_year

Disability = Literal["none", "disability", "severe"]
IncomeYear = Literal[*FILES]


class RetirementPay(Base):
    """What `exempt_allowances_both_regimes` is made of, if it has any of these. Enter the exempt part of each."""
    gratuity: Rupees = Field(0, description="s.10(10).")
    leave_encashment: Rupees = Field(0, description="Unused leave paid at retirement or on leaving, s.10(10AA).")
    commuted_pension: Rupees = Field(0, description="Lump sum taken in place of a part of the pension, s.10(10A).")
    retrenchment: Rupees = Field(0, description="Compensation to a workman, s.10(10B).")
    voluntary_retirement: Rupees = Field(0, description="s.10(10C). Not exempt if it was exempt in any earlier year.")
    gratuity_exempt_earlier: Rupees = Field(0, description="Gratuity that was exempt in earlier years, from any employer. It uses up the limit.")
    leave_encashment_exempt_earlier: Rupees = Field(0, description="The same for leave encashment.")

    @property
    def total(self) -> int:
        return self.gratuity + self.leave_encashment + self.commuted_pension + self.retrenchment + self.voluntary_retirement


class Salary(Base):
    """One per employer (one per Form 16). HRA is exempt only for a rented home the taxpayer does not own. If rent, city or basic pay changed during the
    year, split the employer into one entry per period so HRA is worked out correctly."""
    employer_category: Literal["central_government", "state_government", "psu", "other", "pensioner"] = "other"
    gross_salary: Rupees = Field(description="Form 16 Part B 1(d): s.17(1) salary + 17(2) perquisites + 17(3), before any exemption or deduction. Includes employer NPS contribution.")
    basic_plus_da: Rupees = Field(0, description="Basic + DA forming part of retirement benefits. Needed for HRA and the NPS percentage limits.")
    hra_received: Rupees = Field(0, description="HRA received, included in gross_salary. The engine works out the exemption.")
    rent_paid: Rupees = Field(0, description="Rent paid for the same period.")
    metro: bool = Field(False, description="Home is in Mumbai, Delhi, Kolkata or Chennai. For income_year 2026-27 also Hyderabad, Pune, Ahmedabad or Bengaluru (Rule 279).")
    other_exempt_allowances_old_regime_only: Rupees = Field(0, description="Exempt amount of LTA and other s.10(14) allowances. Not HRA, unless only the final exempt HRA is known.")
    exempt_allowances_both_regimes: Rupees = Field(0, description="Exempt u/s 10 in both regimes. Enter the exempt part only. Limits: gratuity Rs 20 lakh (Rs 25 lakh for government), leave encashment on retirement Rs 25 lakh for non-government, voluntary retirement Rs 5 lakh.")
    retirement_pay: RetirementPay | None = Field(None, description="The retirement payments inside exempt_allowances_both_regimes. Needed if that is above Rs 5 lakh, so that the limits can be applied.")
    retirement_benefits: RetirementBenefits | None = Field(None, description="Payments on retirement or leaving as received, when their exempt part is not known: the engine works it out. Use this or retirement_pay, not both, and leave them out of exempt_allowances_both_regimes.")
    professional_tax: Rupees = Field(0, description="Professional tax paid. Old regime only.")
    employer_nps_80ccd2: Rupees = Field(0, description="Employer NPS contribution, also included in gross_salary.")
    entertainment_allowance: Rupees = Field(0, description="Included in gross_salary. Deductible only for central and state government employees, old regime (s.16(ii)), and not for income_year 2026-27.")

    @model_validator(mode="after")
    def _check_salary(self):
        if self.hra_received and self.rent_paid and not self.basic_plus_da:
            raise ValueError("basic_plus_da is needed to work out the HRA exemption")
        if self.basic_plus_da + self.hra_received > self.gross_salary:
            raise ValueError("basic_plus_da + hra_received cannot exceed gross_salary")
        if self.retirement_pay and self.retirement_pay.total > self.exempt_allowances_both_regimes:
            raise ValueError("retirement_pay is part of exempt_allowances_both_regimes, so it cannot be more")
        if b := self.retirement_benefits:
            if self.retirement_pay:
                raise ValueError("give retirement_benefits or retirement_pay, not both")
            if self.employer_category == "pensioner":
                raise ValueError("retirement_benefits needs the former employer's category, not pensioner")
            if b.received + self.basic_plus_da + self.hra_received > self.gross_salary:
                raise ValueError("retirement_benefits are part of gross_salary, so they cannot be more")
        return self


class HouseProperty(Base):
    """The taxpayer's own share only, if co-owned."""
    kind: Literal["self_occupied", "let_out", "unsold_stock"] = Field(description="unsold_stock: a builder's finished house held for sale and not let at any time in the year. Its annual value is nil for two years from the end of the year of the completion certificate (s.23(5)). After that enter it as let_out, with the rent it could fetch.")
    completed_on: date | None = Field(None, description="unsold_stock: date of the completion certificate. null if there is none yet. Other kinds: the day the house was bought or finished, needed for interest_before_completion.")
    annual_rent: Rupees = Field(0, description="Gross annual value for let-out property: the higher of expected and actual rent, or the actual rent if it was lower because of vacancy (s.23(1)). Or the actual rent alone, with expected_rent beside it.")
    expected_rent: Rupees = Field(0, description="let_out: rent the house could reasonably fetch for the whole year, not above any standard rent under a rent control law. The engine then takes the higher of the two.")
    vacant_part_of_year: bool = Field(False, description="let_out, with expected_rent: the actual rent is below it because the house stood empty for a part of the year (s.23(1)(c)).")
    unrealised_rent: Rupees = Field(0, description="Part of annual_rent that could not be recovered.")
    municipal_taxes_paid: Rupees = 0
    arrears_of_rent_received: Rupees = Field(0, description="Rent arrears or earlier unrealised rent received this year; 30% is deducted.")
    loan_interest: Rupees = Field(0, description="s.24(b) interest for the year, including 1/5th of pre-construction interest. Leave out interest payable outside India on which no tax was deducted (s.25). Or without that 1/5th, with interest_before_completion beside it.")
    interest_before_completion: Rupees = Field(0, description="All interest of the years before the one in which the house was bought or finished. A fifth counts in that year and each of the next four. Needs completed_on.")
    repairs_or_pre_1999_loan: bool = Field(False, description="True limits self-occupied interest to Rs 30,000 (s.24(b)). Set it if the loan was for repairs or renewal, was taken before 1 Apr 1999, or the house was not completed within 5 years from the end of the year of borrowing.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind == "unsold_stock" and self.annual_rent:
            raise ValueError("unsold_stock has no annual_rent: it is for a house not let in the year")
        if self.kind == "self_occupied" and (self.annual_rent or self.municipal_taxes_paid):
            raise ValueError("a self-occupied property cannot have rent or municipal tax; use let_out")
        if self.kind == "let_out" and not (self.annual_rent or self.expected_rent):
            raise ValueError("a let-out property needs annual_rent")
        if (self.expected_rent or self.vacant_part_of_year) and self.kind != "let_out" or self.vacant_part_of_year and not self.expected_rent:
            raise ValueError("expected_rent is for let_out, and vacant_part_of_year goes with it")
        if self.interest_before_completion and not self.completed_on:
            raise ValueError("interest_before_completion needs completed_on")
        if self.unrealised_rent > self.annual_rent:
            raise ValueError("unrealised_rent cannot exceed annual_rent")
        return self


class OtherSources(Base):
    savings_interest: Rupees = 0
    deposit_interest: Rupees = Field(0, description="FD/RD interest from banks, co-operative banks and post office.")
    dividend: Rupees = Field(0, description="Total dividend for the year, with any loan from a closely held company that counts as dividend, s.2(22)(e).")
    dividend_by_period: list[Rupees] | None = Field(None, min_length=5, max_length=5, description="Dividend received up to 15 Jun, 16 Jun-15 Sep, 16 Sep-15 Dec, 16 Dec-15 Mar, 16-31 Mar. Used only for 234C interest. Put a loan that counts as dividend, s.2(22)(e), in the first period: s.234C gives it no relief.")
    family_pension: Rupees = 0
    other: Rupees = Field(0, description="Other normal-rate income, e.g. interest on income tax refund, bond interest, taxable provident fund interest, an advance forfeited on a cancelled sale, and 80C deductions of earlier years taken back because the house was sold within five years or the policy was stopped (s.80C(5)).")

    @model_validator(mode="after")
    def _check_dividend(self):
        if self.dividend_by_period is not None and sum(self.dividend_by_period) != self.dividend:
            raise ValueError("dividend_by_period must add up to dividend")
        return self


class HomeLoan(Base):
    """The loan for which 80EE or 80EEA is claimed."""
    sanctioned_on: date
    loan_amount: Rupees = Field(description="Amount sanctioned.")
    house_value: Rupees = Field(description="Value of the house; for 80EEA its stamp value.")
    owned_a_house_then: bool = Field(description="The taxpayer owned any other house on the date the loan was sanctioned.")


class Deductions(Base):
    """Actual amounts paid; the engine applies the limits. Old regime unless stated. For 80D, leave out premium paid in
    cash, and enter only this year's share of a premium paid for several years."""
    section_80c: Rupees = Field(0, description="80C + 80CCC: EPF, PPF, ELSS, LIC, home loan principal, tuition etc.")
    section_80ccd1: Rupees = Field(0, description="Own NPS contribution claimed within the Rs 1.5 lakh limit.")
    section_80ccd1b: Rupees = Field(0, description="Additional own NPS contribution, including to a minor child's account. Do not repeat in 80ccd1.")
    section_80d_self_family: Rupees = Field(0, description="Health insurance premium for self, spouse, children.")
    preventive_checkup_self_family: Rupees = 0
    medical_expense_self_family_senior: Rupees = Field(0, description="Medical expenses of a senior citizen (self or spouse) who has no health insurance.")
    self_family_has_senior: bool = Field(False, description="Spouse is 60 or older. The taxpayer's own age is handled automatically.")
    section_80d_parents: Rupees = Field(0, description="Health insurance premium for parents.")
    preventive_checkup_parents: Rupees = 0
    medical_expense_parents_senior: Rupees = Field(0, description="Medical expenses of senior citizen parents who have no health insurance.")
    parents_senior: bool = False
    section_80dd: Disability = Field("none", description="Dependant with a disability. A flat amount for income_year 2025-26.")
    section_80dd_spent: Rupees = Field(0, description="Spent in the year on that dependant's treatment, training or care, or paid into an approved scheme for them. For income_year 2026-27 the deduction is this amount, up to the limit (s.127).")
    section_80u: Disability = Field("none", description="Taxpayer's own disability. Flat amount.")
    section_80ddb: Rupees = Field(0, description="Specified disease treatment cost, less any insurance or employer reimbursement.")
    section_80ddb_patient_senior: bool = False
    section_80e: Rupees = Field(0, description="Education loan interest.")
    section_80ee: Rupees = Field(0, description="Home loan interest beyond the s.24(b) limit; loan sanctioned 1 Apr 2016 to 31 Mar 2017.")
    section_80eea: Rupees = Field(0, description="Home loan interest beyond the s.24(b) limit; loan sanctioned 1 Apr 2019 to 31 Mar 2022.")
    section_80eeb: Rupees = Field(0, description="Electric vehicle loan interest; loan sanctioned 1 Apr 2019 to 31 Mar 2023.")
    home_loan: HomeLoan | None = Field(None, description="Needed for 80EE and 80EEA, to check their conditions.")
    vehicle_loan_sanctioned_on: date | None = Field(None, description="Needed for 80EEB.")
    donations_80g_100_no_limit: Rupees = Field(0, description="80G donations, 100%, no qualifying limit, e.g. PM National Relief Fund. Leave out cash donations above Rs 2,000 in all 80G fields.")
    donations_80g_50_no_limit: Rupees = 0
    donations_80g_100_with_limit: Rupees = 0
    donations_80g_50_with_limit: Rupees = Field(0, description="80G donations, 50%, with qualifying limit, e.g. most charitable trusts.")
    rent_paid_80gg: Rupees = Field(0, description="Rent paid when no HRA is received. Not allowed if the taxpayer, spouse or minor child owns a home where the taxpayer lives or works, or the taxpayer claims another home as self-occupied.")
    section_80gga: Rupees = Field(0, description="Donations for scientific research or rural development, not in cash above Rs 2,000.")
    section_80ggc: Rupees = Field(0, description="Political party contributions, not in cash.")
    rent_months_80gg: int = Field(12, ge=1, le=12, description="Months for which rent_paid_80gg was paid. The limit is Rs 5,000 a month.")
    section_80cch: Rupees = Field(0, description="Agniveer's own contribution to the Agniveer Corpus Fund (s.80CCH(1)).")
    section_80cch_government: Rupees = Field(0, description="Central Government's contribution to the Agniveer Corpus Fund (s.80CCH(2)), also included in gross_salary. Allowed in both regimes.")

    @model_validator(mode="after")
    def _check_home_loan(self):
        if self.section_80ee and self.section_80eea:
            raise ValueError("only one of 80EE and 80EEA can be claimed")
        return self


class TaxPayment(Base):
    paid_on: date
    amount: Rupees


class CommonFacts(Base):
    """What every return form needs."""
    income_year: IncomeYear = Field(FIRST, description="The year the income was earned. 2025-26: Apr 2025 to Mar 2026, assessment year 2026-27, Income-tax Act 1961. 2026-27: Apr 2026 to Mar 2027, tax year 2026-27, Income-tax Act 2025. Never mix the two in one return.")
    date_of_birth: date
    filing_date: date = Field(description="Date the original (first) return was or will be filed. For an updated or special return with no earlier return, the date of that return.")
    salaries: list[Salary] = Field(default_factory=list)
    house_properties: list[HouseProperty] = Field(default_factory=list)
    other_sources: OtherSources = Field(default_factory=OtherSources)
    agricultural_income: Rupees = 0
    deductions: Deductions = Field(default_factory=Deductions)
    meets_other_filing_condition: bool = Field(False, description="Must file even with income below the exemption limit (s.139(1) seventh proviso, Rule 12AB): in the year, deposited over Rs 1 crore in current accounts or Rs 50 lakh or more in savings accounts, or spent over Rs 2 lakh on foreign travel or over Rs 1 lakh on electricity. Affects only the late fee. The TDS/TCS condition is checked automatically.")
    tds_tcs: Rupees = Field(0, description="Total TDS + TCS claimed (salary and other).")
    advance_tax: list[TaxPayment] = Field(default_factory=list, description="Challans paid within the year, 1 Apr to 31 Mar.")
    self_assessment_tax: list[TaxPayment] = Field(default_factory=list, description="Challans paid after the year, from 1 Apr up to filing. For a revised return, include those paid with the original. For an updated return, only those claimed in the earlier return; never the tax now due u/s 140B.")
    relief_section_89: Rupees = Field(0, description="Arrears relief from Form 10E, if already worked out. Otherwise use late_salary.")
    late_salary: list[LateSalary] = Field(default_factory=list, description="Arrears, gratuity and the like, for which the engine works out the relief u/s 89.")
    employer_funds: EmployerFunds | None = Field(None, description="Only if employers put more than Rs 7.5 lakh a year into provident fund, NPS and superannuation.")
    confirmed: list[str] = Field(default_factory=list, description="Ids from `questions` and `doubts` of an earlier result that the user has answered with 'none' or 'it is correct as entered'. Add an id only after the user has said so. Copy it from the latest result: it ends when the figures it is about change.")

    @model_validator(mode="wrap")
    @classmethod
    def _read_in_its_year(cls, data: Any, handler: ModelWrapValidatorHandler):
        """The dates inside sales and the like are checked against the year of this return."""
        year = data.get("income_year", FIRST) if isinstance(data, dict) else getattr(data, "income_year", FIRST)
        with in_year(year if year in FILES else FIRST):
            return handler(data)

    @model_validator(mode="after")
    def _check_late_salary(self):
        if self.late_salary and self.relief_section_89:
            raise ValueError("give late_salary or relief_section_89, not both")
        if self.employer_funds and not self.salaries:
            raise ValueError("employer_funds needs a salary")
        salary = sum(x.amount for x in self.late_salary if not x.of_family_pension)
        pension = sum(x.amount for x in self.late_salary if x.of_family_pension)
        if salary > sum(s.gross_salary for s in self.salaries) or pension > self.other_sources.family_pension:
            raise ValueError("late_salary is part of gross_salary or family_pension, so it cannot be more")
        return self


class Taxpayer(CommonFacts):
    """An ITR-1 taxpayer. The yes/no fields decide whether ITR-1 can be used at all."""
    resident_ordinarily: bool = Field(True, description="Resident and ordinarily resident.")
    ltcg_112a: Rupees = Field(0, description="Net long-term gain on listed shares or equity mutual funds (s.112A). ITR-1 allows up to Rs 1.25 lakh, tax free.")
    has_other_capital_gains_or_losses: bool = Field(False, description="Any other capital gain, or any capital loss.")
    has_business_income: bool = False
    has_foreign_assets_or_income: bool = Field(False, description="Any foreign asset, foreign income, or signing authority in an account abroad.")
    is_company_director: bool = False
    held_unlisted_shares: bool = False
    has_brought_forward_loss: bool = Field(False, description="Any loss brought forward or to be carried forward.")
    has_section_5a_or_89a_income: bool = Field(False, description="Income shared with a spouse under the Portuguese Civil Code (s.5A), or income or relief from a foreign retirement account (s.89A).")
    has_lottery_or_other_special_rate_income: bool = False
    has_tds_194n_or_deferred_esop_tax: bool = False
    has_income_with_tds_in_another_name: bool = Field(False, description="Has to show income on which tax was deducted in another person's name, such as interest of a minor child or a joint deposit.")


Regime = Literal["new", "old"]


class RevisedReturn(Base):
    """Revised return u/s 139(5). `Taxpayer` holds the corrected figures for the whole year,
    with `filing_date` as the date of the original return."""
    filing_date: date = Field(description="Date the revised return was or will be filed.")
    original_regime: Regime = Field(description="Regime used in the original return.")
    refund_received: Rupees = Field(0, description="Refund already received on the original return, including interest u/s 244A.")
    assessment_completed: bool = Field(False, description="Assessment for the year is complete. An intimation u/s 143(1) is not an assessment.")


class SpecialReturn(Base):
    """Return filed in reply to a notice, or after the last date with the department's permission. `Taxpayer` holds the
    corrected figures for the whole year. If a return was filed before, `Taxpayer.filing_date` is the date of the first one;
    otherwise it is the date of this return. In self_assessment_tax, leave out any s.234-I fee paid earlier."""
    filed_under: Literal["142(1)", "148", "139(9)", "119(2)(b)"] = Field(description="142(1): no return was filed and the officer asked for one. 148: the officer says income escaped tax. 139(9): the return was defective and is being corrected (if the defective return was itself a revised return or ITR-U, use that tool instead). 119(2)(b): first return, filed after the last date for a belated return (31 Dec) with an order allowing the delay.")
    filing_date: date = Field(description="Date this return was or will be filed.")
    notice_or_order_date: date = Field(description="Date of the notice, or of the order allowing the delay.")
    reply_by: date | None = Field(None, description="Last date the notice allows, including any extra time granted. Required for a notice; for an order, only if it sets a date.")
    earlier_regime: Regime | None = Field(None, description="Regime of the last return filed for the year. Required for 139(9). For 148, leave out only if no return was filed. Never for 142(1) or 119(2)(b).")
    refund_received: Rupees = Field(0, description="Refund already received on the earlier return, including interest u/s 244A.")

    @model_validator(mode="after")
    def _check(self):
        if self.reply_by is None and self.filed_under != "119(2)(b)":
            raise ValueError("reply_by is needed: the last date the notice allows")
        if self.filed_under == "139(9)" and self.earlier_regime is None:
            raise ValueError("earlier_regime is needed: the regime of the defective return")
        if self.filed_under in ("142(1)", "119(2)(b)") and self.earlier_regime is not None:
            raise ValueError(f"a return u/s {self.filed_under} is for someone who has not filed: leave out earlier_regime")
        if self.refund_received and self.earlier_regime is None:
            raise ValueError("refund_received needs an earlier return")
        return self


class EarlierReturn(Base):
    """The last valid return for the year (the revised one, if any), before the updated return."""
    filing_date: date = Field(description="Date of the last valid return.")
    regime: Regime
    net_tax: Rupees = Field(description="Tax after rebate, cess and relief, before interest and fee.")
    interest_234a_paid: Rupees = 0
    interest_234b_234c_paid: Rupees = Field(0, description="Interest u/s 234B and 234C paid with the earlier return.")
    fees_paid: Rupees = Field(0, description="Fees u/s 234F and 234-I paid with the earlier return.")
    refund_claimed: Rupees = Field(0, description="Refund claimed in the earlier return.")
    refund_received: Rupees = Field(0, description="Refund actually received, including interest u/s 244A.")
    amount_left_unpaid: Rupees = Field(0, description="Amount payable shown in the earlier return, after the self-assessment tax claimed in it (ITR-U line 5).")
    losses_carried_forward: Rupees = Field(0, description="ITR-2: all losses of the year carried forward in the earlier return. Needed if it was a return of loss filed by the due date.")
    minimum_tax_credit: Rupees = Field(0, description="ITR-2: minimum tax credit of the year carried forward in the earlier return.")
    regular_assessment_tax_paid: Rupees = Field(0, description="Tax paid on a later demand, over and above amount_left_unpaid (ITR-U line 8).")


class UpdatedReturn(Base):
    """Updated return (ITR-U) u/s 139(8A). `Taxpayer` holds the corrected figures for the whole year.
    Ask the user about every flag: any one of them can bar an updated return."""
    filing_date: date = Field(description="Date the updated return was or will be filed.")
    earlier_return: EarlierReturn | None = Field(None, description="Leave out only if no return was filed for the year.")
    updated_return_already_filed: bool = False
    search_survey_or_seizure: bool = Field(False, description="Search, requisition, survey or seized material concerning the taxpayer, for this year or a year it affects.")
    assessment_pending_or_completed: bool = Field(False, description="Any assessment, reassessment or revision for the year, other than one started by the s.148 notice this return answers.")
    information_received_or_prosecution: bool = Field(False, description="Information under the black money, benami, PMLA or SAFEMA laws or a tax treaty was communicated to the taxpayer, or prosecution has started, or the CBDT has notified the taxpayer's class as ineligible.")
    notice_148a_after_36_months: bool = Field(False, description="Show-cause notice u/s 148A issued more than 36 months after the assessment year, unless the order found no case for s.148.")
    notice_148_reply_by: date | None = Field(None, description="Only if this return answers a s.148 notice: last date allowed in the notice. Adds 10% to the additional tax.")
