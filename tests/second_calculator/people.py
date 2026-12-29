"""Random ITR-1 taxpayers as plain values, many of them at a limit: incomes near a slab, payments on an instalment date, birthdays on 1 April."""
from datetime import date, timedelta

from tests.next_year import move

INSTALMENT_DAYS = [date(2025, 6, 15), date(2025, 6, 16), date(2025, 6, 17), date(2025, 9, 15), date(2025, 9, 16), date(2025, 12, 15), date(2025, 12, 16),
                   date(2026, 3, 15), date(2026, 3, 16), date(2026, 3, 17), date(2026, 3, 31)]
FILING_DAYS = [date(2026, 7, 31), date(2026, 8, 1), date(2026, 8, 31), date(2026, 9, 1), date(2026, 12, 31)]
BIRTHDAYS = [date(y, m, d) for y in (1946, 1966) for m, d in ((3, 31), (4, 1), (4, 2))] + [date(1960, 2, 29)]
ODD_DEDUCTIONS = {"section_80d_self_family": 60000, "preventive_checkup_self_family": 8000, "medical_expense_self_family_senior": 60000,
                  "section_80d_parents": 60000, "preventive_checkup_parents": 8000, "medical_expense_parents_senior": 60000, "section_80c": 250000,
                  "section_80ccd1": 90000, "section_80ccd1b": 90000, "section_80ddb": 150000, "section_80e": 100000, "section_80eeb": 200000,
                  "section_80gga": 50000, "section_80ggc": 50000, "section_80cch": 90000, "section_80cch_government": 90000}
DONATIONS = {"donations_80g_100_no_limit": 50000, "donations_80g_50_no_limit": 50000, "donations_80g_100_with_limit": 200000,
             "donations_80g_50_with_limit": 200000}


def itr1_person(rng, income_year: str = "2025-26") -> dict:
    p = _person(rng) | {"income_year": income_year}
    return p if income_year == "2025-26" else move(p)


def _person(rng) -> dict:
    def some(limit, chance=0.5):
        return rng.randrange(limit) if rng.random() < chance else 0

    def day(first, last):
        return first + timedelta(days=rng.randrange((last - first).days + 1))

    def one_salary() -> dict:
        near = rng.choice([500000, 550000, 575000, 1200000, 1275000, 5075000]) + rng.choice([0, 1, -1, 5, -5, rng.randrange(-60000, 60000)])
        gross = rng.choice([near, rng.randrange(50000, 4500000)])
        basic = gross * rng.randrange(20, 60) // 100
        s = dict(employer_category=rng.choice(["central_government", "state_government", "psu", "other", "pensioner"]), gross_salary=gross, basic_plus_da=basic,
                 hra_received=min(some(gross // 3), gross - basic), rent_paid=some(500000), metro=rng.random() < 0.5, professional_tax=some(2600),
                 other_exempt_allowances_old_regime_only=some(60000, 0.3), exempt_allowances_both_regimes=0, employer_nps_80ccd2=some(basic // 5),
                 entertainment_allowance=some(9000, 0.2))
        if rng.random() < 0.12:
            pay = dict(gratuity=some(2600000), leave_encashment=some(3000000), commuted_pension=some(900000, 0.2), voluntary_retirement=some(700000, 0.3))
            s |= dict(gross_salary=gross + sum(pay.values()), exempt_allowances_both_regimes=sum(pay.values()), retirement_pay=pay | dict(
                gratuity_exempt_earlier=some(900000, 0.2), leave_encashment_exempt_earlier=some(900000, 0.2)))
        return s

    def one_house() -> dict:
        own = rng.random() < 0.5
        rent = 0 if own else rng.randrange(1, 700000)
        return dict(kind="self_occupied" if own else "let_out", annual_rent=rent, unrealised_rent=0 if own else some(rent, 0.2),
                    municipal_taxes_paid=0 if own else some(rent + 5000, 0.4), arrears_of_rent_received=some(40000, 0.1), loan_interest=some(400000),
                    repairs_or_pre_1999_loan=own and rng.random() < 0.3)

    dividends = [some(90000) for _ in range(5)] if rng.random() < 0.4 else None
    filed = rng.choice([day(date(2026, 4, 1), date(2026, 12, 31)), *FILING_DAYS])
    return dict(
        date_of_birth=rng.choice([day(date(1935, 1, 1), date(2005, 1, 1)), rng.choice(BIRTHDAYS)]), filing_date=filed,
        salaries=[one_salary() for _ in range(rng.choice([0, 1, 1, 1, 2, 3]))], house_properties=[one_house() for _ in range(rng.choice([0, 0, 1, 2]))],
        other_sources=dict(savings_interest=some(60000), deposit_interest=some(400000), dividend=sum(dividends) if dividends else some(200000, 0.2),
                           dividend_by_period=dividends, family_pension=some(200000, 0.2), other=some(1500000, 0.3)),
        deductions={k: some(limit, 0.3) for k, limit in (ODD_DEDUCTIONS | DONATIONS).items()} | dict(
            self_family_has_senior=rng.random() < 0.2, parents_senior=rng.random() < 0.5, section_80ddb_patient_senior=rng.random() < 0.5,
            section_80dd=rng.choice(["none"] * 4 + ["disability", "severe"]), section_80dd_spent=rng.choice([0, 30000, 75000, 125001]), section_80u=rng.choice(["none"] * 4 + ["disability", "severe"]),
            rent_paid_80gg=some(300000, 0.3), rent_months_80gg=rng.choice([12, 12, 6, 1])),
        ltcg_112a=rng.choice([0, 0, 125000, some(125000)]), agricultural_income=some(5000, 0.2), relief_section_89=some(40000, 0.1),
        tds_tcs=rng.choice([0, 24999, 25000, 49999, 50000, some(600000)]), meets_other_filing_condition=rng.random() < 0.1,
        advance_tax=[dict(paid_on=rng.choice([day(date(2025, 4, 1), date(2026, 3, 31)), rng.choice(INSTALMENT_DAYS)]),
                          amount=rng.randrange(1, rng.choice([5000, 50000, 400000]))) for _ in range(rng.choice([0, 0, 1, 2, 4]))],
        self_assessment_tax=[dict(paid_on=rng.choice([day(date(2026, 4, 1), filed), filed, min(filed, date(2026, 7, 31))]),
                                  amount=rng.randrange(1, rng.choice([5000, 50000, 400000]))) for _ in range(rng.choice([0, 0, 1, 2, 3]))])
