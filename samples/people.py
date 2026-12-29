"""Eight invented people: four for ITR-1 and four for ITR-2."""
from typing import NamedTuple

from tests.app import documents as d

PASSWORD = "abcpe1234f15061990"  # of the made-up AIS
NOTHING_ELSE = dict(residence="resident", business=False, fno=False, sold="none", crypto=False, foreign=False, director=False, unlisted=False, many_houses=False,
                    losses=False, farm=0, special=False, rare=False)


class Sample(NamedTuple):
    label: str
    form: str
    answers: dict
    typed: dict = {}
    files: tuple = ()  # name, content, password
    finished: bool = True
    income_year: str = "2025-26"


def files(sale: int = 0) -> tuple:
    return (("form16.pdf", d.form16(), ""), ("26as.txt", d.form26as_text().encode(), ""), ("ais.pdf", d.ais(sale=sale, password=PASSWORD), PASSWORD))


def samples() -> list[Sample]:
    return [
        Sample("Sample 1: Salary, read from documents", "ITR-1", dict(date_of_birth="1990-06-15", filing_date="2026-07-20"),
               {"salaries[1].basic_plus_da": 700000, "salaries[1].employer_category": "other", "deductions.section_80d_self_family": 25000}, files()),
        Sample("Sample 2: Pensioner with deposits", "ITR-1", dict(date_of_birth="1957-03-12", filing_date="2026-07-08"),
               {"salaries": [dict(employer_category="pensioner", gross_salary=960000)], "house_properties": [],
                "other_sources": dict(savings_interest=22000, deposit_interest=410000, dividend=0, family_pension=0, other=0),
                "deductions": dict(section_80c=100000, section_80d_self_family=48000, self_family_has_senior=True), "tds_tcs": 41000, "advance_tax": []}),
        Sample("Sample 3: Two jobs, rent and a home loan", "ITR-1", dict(date_of_birth="1986-11-02", filing_date="2026-07-28"),
               {"salaries": [dict(employer_category="other", gross_salary=900000, basic_plus_da=440000, hra_received=220000, rent_paid=250000, metro=True, professional_tax=1000),
                             dict(employer_category="other", gross_salary=1300000, basic_plus_da=640000, hra_received=320000, rent_paid=350000, metro=True, professional_tax=1500)],
                "house_properties": [dict(kind="self_occupied", loan_interest=200000)], "other_sources": dict(savings_interest=9000, deposit_interest=0, dividend=0, family_pension=0, other=0),
                "deductions": dict(section_80c=150000, section_80ccd1b=50000, section_80d_self_family=25000, section_80d_parents=50000, parents_senior=True), "tds_tcs": 185000, "advance_tax": []}),
        Sample("Sample 4: Filed late, with fund gains", "ITR-1", dict(date_of_birth="1994-01-25", filing_date="2026-11-15", sold="only_112a", gain_112a=96000),
               {"salaries": [dict(employer_category="other", gross_salary=1840000, basic_plus_da=800000)], "house_properties": [],
                "other_sources": dict(savings_interest=14000, deposit_interest=120000, dividend=18000, family_pension=0, other=0), "tds_tcs": 120000, "advance_tax": []}),
        Sample("Sample 5: Salary and shares sold", "ITR-2", dict(date_of_birth="1990-06-15", filing_date="2026-07-20", sold="other", more_sales="no"),
               {"salaries[1].basic_plus_da": 700000, "salaries[1].employer_category": "other",
                "sales": [dict(kind="listed_equity", sold_on="2025-11-10", bought_on="2023-06-01", sale_price=400000, cost=150000)]}, files(sale=400000)),
        Sample("Sample 6: Flat sold, new home bought", "ITR-2", dict(date_of_birth="1979-08-09", filing_date="2026-07-25", sold="other"),
               {"salaries": [dict(employer_category="psu", gross_salary=1650000, basic_plus_da=900000)], "house_properties": [],
                "other_sources": dict(savings_interest=31000, deposit_interest=85000, dividend=0, family_pension=0, other=0),
                "sales": [dict(kind="land_or_building", sold_on="2025-09-18", bought_on="2015-05-20", sale_price=9500000, stamp_value=9200000, transfer_expenses=95000, cost=4200000,
                               residential_house=True, reinvestments=[dict(section="54", spent=4000000, bought_on="2026-01-12", constructed=False, two_houses=False)])],
                "tds_tcs": 225000, "advance_tax": [dict(paid_on="2025-12-12", amount=120000)]}),
        Sample("Sample 7: NRI with rent and deposits", "ITR-2", dict(date_of_birth="1983-04-30", filing_date="2026-07-15", residence="non_resident"),
               {"salaries": [], "house_properties": [dict(kind="let_out", annual_rent=720000, municipal_taxes_paid=24000, loan_interest=180000)],
                "other_sources": dict(savings_interest=12000, deposit_interest=640000, dividend=55000, family_pension=0, other=0), "tds_tcs": 430000, "advance_tax": []}),
        Sample("Sample 8: High income, crypto. Not finished", "ITR-2", dict(date_of_birth="1988-12-19", filing_date="2026-07-30", crypto=True, foreign=True),
               {"salaries": [dict(employer_category="other", gross_salary=6200000, basic_plus_da=2800000)],
                "crypto_sales": [dict(sale_price=540000, cost=310000, sold_on="2025-10-04")], "tds_tcs": 1450000}, finished=False),
    ]
