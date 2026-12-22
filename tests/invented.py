"""Random taxpayers for comparing the engine with the official utilities."""
from datetime import date, timedelta

from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import Taxpayer

PLAIN_DEDUCTIONS = """section_80c section_80ccd1b section_80d_self_family section_80d_parents section_80ddb section_80e section_80eeb
    donations_80g_100_no_limit donations_80g_50_no_limit donations_80g_100_with_limit donations_80g_50_with_limit
    rent_paid_80gg section_80gga section_80ggc section_80cch""".split()


def itr1_taxpayer(rng) -> Taxpayer:
    """A random ITR-1 taxpayer. NPS stays within 10% of basic pay: see test_nps_limit_follows_the_act."""
    def some(limit, chance=0.5):
        return rng.randrange(limit) if rng.random() < chance else 0

    def day(start, end):
        return start + timedelta(days=rng.randrange((end - start).days + 1))
    salaries, houses = [], []
    if rng.random() < 0.85:
        gross, pensioner = rng.randrange(100000, 4000000), rng.random() < 0.15
        basic = gross * rng.randrange(30, 60) // 100
        salaries = [dict(
            employer_category="pensioner" if pensioner else rng.choice(["central_government", "state_government", "psu", "other"]),
            gross_salary=gross, basic_plus_da=basic, hra_received=some(gross // 4), rent_paid=some(600000, 0.8), metro=rng.random() < 0.5,
            other_exempt_allowances_old_regime_only=some(50000), exempt_allowances_both_regimes=some(gross // 4, 0.15),
            professional_tax=some(2500), entertainment_allowance=some(9000, 0.2),
            employer_nps_80ccd2=0 if pensioner else some(basic // 12))]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        if rng.random() < 0.5:
            houses.append(dict(kind="self_occupied", loan_interest=some(300000), repairs_or_pre_1999_loan=rng.random() < 0.2))
        else:
            rent = rng.randrange(1000, 600000)
            houses.append(dict(kind="let_out", annual_rent=rent, unrealised_rent=some(rent, 0.2), municipal_taxes_paid=some(20000),
                               arrears_of_rent_received=some(50000, 0.1), loan_interest=some(200000)))
    deductions = {k: some(200000, 0.35) for k in PLAIN_DEDUCTIONS} | {
        "section_80ccd1": some(3000), rng.choice(["section_80ee", "section_80eea"]): some(200000, 0.3),
        "parents_senior": rng.random() < 0.5, "section_80ddb_patient_senior": rng.random() < 0.5,
        "section_80dd": rng.choice(["none", "none", "disability", "severe"]),
        "section_80u": rng.choice(["none", "none", "disability", "severe"])}
    return Taxpayer(
        date_of_birth=day(date(1940, 1, 1), date(2004, 1, 1)), filing_date=day(date(2026, 4, 1), date(2026, 12, 31)),
        salaries=salaries, house_properties=houses, deductions=deductions,
        other_sources=dict(savings_interest=some(60000), deposit_interest=some(300000), dividend=some(100000),
                           family_pension=some(300000, 0.15), other=some(900000, 0.3)),
        ltcg_112a=some(125000, 0.3), tds_tcs=some(500000), relief_section_89=some(20000, 0.1),
        advance_tax=[dict(paid_on=day(date(2025, 4, 1), date(2026, 3, 31)), amount=some(150000)) for _ in range(rng.randrange(3))])


def itr2_taxpayer(rng) -> Itr2Taxpayer:
    """Incomes gather around the surcharge limits, with large dividends, several houses and agricultural income."""
    def some(limit, chance=0.5):
        return rng.randrange(limit) if rng.random() < chance else 0
    gross = rng.choice([rng.randrange(100000, 5000000), rng.randrange(5000000, 90000000),
                        rng.choice([5000000, 10000000, 20000000, 50000000]) + rng.randrange(-300000, 2500000)])
    houses = [dict(kind="let_out", annual_rent=rng.randrange(1000, 900000), municipal_taxes_paid=some(20000), loan_interest=some(900000))
              for _ in range(rng.choice([0, 0, 1, 2, 3, 4]))]
    houses += [dict(kind="self_occupied", loan_interest=some(300000)) for _ in range(rng.randrange(3))]
    return Itr2Taxpayer(
        date_of_birth=date(1940, 1, 1) + timedelta(days=rng.randrange(23000)), filing_date=date(2026, 7, 20),
        salaries=[dict(gross_salary=gross)] if rng.random() < 0.9 else [], house_properties=houses,
        agricultural_income=some(rng.choice([6000, 900000]), 0.4),
        other_sources=dict(savings_interest=some(30000), deposit_interest=some(400000), other=some(3000000, 0.2),
                           dividend=some(rng.choice([300000, 20000000]))),
        deductions=dict(section_80c=some(200000), section_80ggc=some(100000, 0.2)))
