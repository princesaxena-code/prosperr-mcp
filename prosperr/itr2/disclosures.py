"""Schedules and forms the return needs that do not change the tax."""
from ..common import RULES
from .models import Itr2Taxpayer


def schedules_to_fill(t: Itr2Taxpayer, total_income: int) -> list[str]:
    d, ordinary = t.disclosures, t.residence == "resident"
    checks = [
        (total_income > RULES["assets_disclosed_above"], "Schedule AL: assets and liabilities, as total income is above Rs 1 crore"),
        (ordinary and d.has_foreign_assets, "Schedule FA: foreign assets held in the calendar year 2025"),
        (d.director_in_company, "Part A: names and DIN for each company in which the taxpayer was a director"),
        (d.held_unlisted_shares, "Part A: unlisted shares held, bought and sold during the year"),
        (ordinary and bool(t.foreign_income), "Schedules FSI and TR, and Form 67 by 31 Mar 2027 (Rule 128(9)), for foreign income and tax"),
        (bool(t.retirement_accounts_abroad.deferred), "Form 10-EE for the retirement accounts abroad (by 31 Jul 2026)"),
        (bool(t.income_of_others), "Schedule SPI: income of the spouse, minor child or others"),
        (bool(t.pass_through), "Schedule PTI: pass-through income"),
        (t.spouse_income_5a is not None, "Schedule 5A: income shared under the Portuguese Civil Code"),
        (bool(t.deductions.section_80qqb), "Form 10CCD for section 80QQB"),
        (bool(t.deductions.section_80rrb), "Form 10CCE for section 80RRB"),
    ]
    return [text for needed, text in checks if needed]
