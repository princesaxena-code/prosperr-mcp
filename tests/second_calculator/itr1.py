"""ITR-1 for one regime, from the input as plain values to the balance. Nothing here is taken from the engine."""
from datetime import date, timedelta
from fractions import Fraction as F

NEW_BANDS = [(400000, 800000, 5), (800000, 1200000, 10), (1200000, 1600000, 15), (1600000, 2000000, 20), (2000000, 2400000, 25), (2400000, None, 30)]
GOVERNMENT = ("central_government", "state_government")
FLAT = {"none": 0, "disability": 75000, "severe": 125000}
# What differs between the years: 31 March, instalments (15 Jun 2025 and 15 Mar 2026 were Sundays), family pension limit in the new regime, entertainment allowance limit
YEARS = {"2025-26": dict(end=date(2026, 3, 31), days=[date(2025, 6, 16), date(2025, 9, 15), date(2025, 12, 15), date(2026, 3, 16)], pension=15000, entertainment=5000),
         "2026-27": dict(end=date(2027, 3, 31), days=[date(2026, 6, 15), date(2026, 9, 15), date(2026, 12, 15), date(2027, 3, 15)], pension=25000, entertainment=0)}
INSTALMENTS = [(15, 12, 3), (45, 36, 3), (75, 75, 3), (100, 100, 1)]


def rupee(x) -> int:
    return int(F(x) + F(1, 2))


def ten(x: int) -> int:
    return (abs(x) + 5) // 10 * 10 * (1 if x >= 0 else -1)


def has_turned(born: date, age: int, year_end: date) -> bool:
    """By 31 March. Someone born on 1 April turns a year older on 31 March (CBDT Circular 28/2016)."""
    birthday = date(born.year + age, 3, 1) - timedelta(days=1) if (born.month, born.day) == (2, 29) else born.replace(year=born.year + age)
    return birthday - timedelta(days=(born.month, born.day) == (4, 1)) <= year_end


def slab_tax(income: int, regime: str, exemption: int) -> F:
    bands = NEW_BANDS if regime == "new" else [(exemption, 500000, 5), (500000, 1000000, 20), (1000000, None, 30)]
    return sum(F(max(0, min(income, top or income) - low) * rate, 100) for low, top, rate in bands)


def tax_on(slab_income: int, total: int, regime: str, exemption: int) -> tuple[F, F]:
    """(tax after rebate, cess), with paise: s.288B rounds only the final amount"""
    tax = slab_tax(slab_income, regime, exemption)
    if regime == "new":
        tax = max(0, tax - 60000) if total <= 1200000 else min(tax, total - 1200000)
    elif total <= 500000:
        tax = max(0, tax - 12500)
    return F(tax), F(tax * 4) / 100


def salary(p: dict, old: bool) -> int:
    exempt = gratuity = leave = retirement = entertainment = 0
    used = {"gratuity_exempt_earlier": 0, "leave_encashment_exempt_earlier": 0}
    for s in p["salaries"]:
        basic, pay = s["basic_plus_da"], s.get("retirement_pay")
        exempt += s["exempt_allowances_both_regimes"]
        if old:
            exempt += s["other_exempt_allowances_old_regime_only"] + max(
                0, min(s["hra_received"], s["rent_paid"] - rupee(F(basic, 10)), rupee(F(basic * (5 if s["metro"] else 4), 10))))
            entertainment += min(s["entertainment_allowance"], basic // 5) if s["employer_category"] in GOVERNMENT else 0
        if pay:
            retirement += pay["voluntary_retirement"]
        if pay and s["employer_category"] in ("psu", "other"):
            gratuity, leave = gratuity + pay["gratuity"], leave + pay["leave_encashment"]
            used = {k: max(v, pay[k]) for k, v in used.items()}
    exempt -= max(0, gratuity - max(0, 2000000 - used["gratuity_exempt_earlier"]))
    exempt -= max(0, leave - max(0, 2500000 - used["leave_encashment_exempt_earlier"])) + max(0, retirement - 500000)
    left = max(0, sum(s["gross_salary"] for s in p["salaries"]) - exempt)
    left = max(0, left - (50000 if old else 75000))
    if old:
        left = max(0, left - min(YEARS[p["income_year"]]["entertainment"], entertainment))
        left = max(0, left - sum(s["professional_tax"] for s in p["salaries"]))
    return left


def house(p: dict, old: bool) -> int:
    total, normal, limited = 0, 0, 0
    for h in p["house_properties"]:
        total += h["arrears_of_rent_received"] - rupee(F(h["arrears_of_rent_received"] * 3, 10))
        if h["kind"] == "let_out":
            value = max(0, h["annual_rent"] - h["unrealised_rent"] - h["municipal_taxes_paid"])
            total += value - rupee(F(value * 3, 10)) - h["loan_interest"]
        elif h["repairs_or_pre_1999_loan"]:
            limited += h["loan_interest"]
        else:
            normal += h["loan_interest"]
    return total - (min(200000, normal + min(30000, limited)) if old else 0)


def health(d: dict, senior: bool) -> int:
    """80D: the best way to share the Rs 5,000 for check-ups between the family and the parents."""
    own_limit, parent_limit = 50000 if senior else 25000, 50000 if d["parents_senior"] else 25000
    own = d["section_80d_self_family"] + (d["medical_expense_self_family_senior"] if senior else 0)
    parents = d["section_80d_parents"] + (d["medical_expense_parents_senior"] if d["parents_senior"] else 0)
    own_check, parent_check = d["preventive_checkup_self_family"], d["preventive_checkup_parents"]
    shares = {0, 5000, 5000 - min(5000, parent_check), 5000 - min(5000, max(0, parent_limit - parents)), min(5000, max(0, own_limit - own))}
    return max(min(own_limit, own + min(own_check, x)) + min(parent_limit, parents + min(parent_check, 5000 - x)) for x in shares)


def deductions(p: dict, old: bool, age: int, gti: int) -> F:
    d, o, employed = p["deductions"], p["other_sources"], [s for s in p["salaries"] if s["employer_category"] != "pensioner"]
    total = F(sum(min(s["employer_nps_80ccd2"], rupee(F(s["basic_plus_da"] * (14 if not old or s["employer_category"] in GOVERNMENT else 10), 100)))
                  for s in employed))
    central = sum(s["gross_salary"] for s in p["salaries"] if s["employer_category"] == "central_government")
    total += min(d["section_80cch_government"] + (d["section_80cch"] if old else 0), rupee(F(central * 462, 1000)))
    if old:
        nps = min(d["section_80ccd1"], rupee(F(sum(s["basic_plus_da"] for s in employed), 10)) if employed else rupee(F(gti, 5)))
        total += min(150000, d["section_80c"] + nps) + min(50000, d["section_80ccd1b"]) + health(d, age >= 60 or d["self_family_has_senior"])
        total += FLAT[d["section_80dd"]] if p["income_year"] == "2025-26" else min(FLAT[d["section_80dd"]], d["section_80dd_spent"])  # s.127: "up to"
        total += FLAT[d["section_80u"]] + min(d["section_80ddb"], 100000 if d["section_80ddb_patient_senior"] else 40000)
        total += d["section_80e"] + min(150000, d["section_80eeb"]) + d["section_80gga"] + d["section_80ggc"]
        on_interest = min(50000, o["savings_interest"] + o["deposit_interest"]) if age >= 60 else min(10000, o["savings_interest"])
        total += min(on_interest, p.get("interest_left", on_interest))
        rent = 0 if any(s["hra_received"] for s in p["salaries"]) else d["rent_paid_80gg"]
        given = for_rent = F(0)
        for _ in range(100):  # 80G and 80GG each depend on the other: exact fractions, until they settle
            limit = max(F(0), gti - total - for_rent) / 10
            full = min(F(d["donations_80g_100_with_limit"]), limit)
            given = d["donations_80g_100_no_limit"] + F(d["donations_80g_50_no_limit"], 2) + full + min(F(d["donations_80g_50_with_limit"]), limit - full) / 2
            income = max(F(0), gti - total - given)
            for_rent = max(F(0), min(rent - income / 10, F(5000 * d["rent_months_80gg"]), income / 4))
        total += given + for_rent
    return min(total, F(gti))


def interest_and_fee(p: dict, regime: str, age: int, exemption: int, tax: F, relief: int, gti: int, taxable: int, total: int) -> dict:
    year = YEARS[p["income_year"]]
    due_date = date(year["end"].year, 7, 31)
    filed, tds, paid = p["filing_date"], p["tds_tcs"], sum(x["amount"] for x in p["advance_tax"])
    must_file = gti > exemption or tds >= (50000 if age >= 60 else 25000) or p["meets_other_filing_condition"]
    fee = (1000 if total <= 500000 else 5000) if filed > due_date and must_file else 0
    due, late_instalments = max(0, tax - tds), 0
    liable = age < 60 and due >= 10000
    # s.234C: dividend that came later is left out of an instalment only if all the tax on it was paid in the instalments after that, or by
    # 31 March. Less than Rs 100 unpaid bears no interest anyway.
    def came_by(i: int) -> F:
        later = sum((p["other_sources"]["dividend_by_period"] or [])[i + 1:])
        return max(F(0), sum(tax_on(max(0, taxable - later), max(0, total - later), regime, exemption)) - relief - tds)
    by = [sum(x["amount"] for x in p["advance_tax"] if x["paid_on"] <= day) for day in year["days"]]
    unpaid_later = [due - came_by(i) - (paid - by[i]) - max(0, by[i] - came_by(i)) for i in range(4)]
    for i, (percent, enough, months) in enumerate(INSTALMENTS if liable else []):
        base = came_by(i) if max(unpaid_later[i:]) < 100 else due
        if by[i] < base * enough / 100:
            late_instalments += max(0, base * percent / 100 - by[i]) // 100 * months
    # A month at a time. Each challan pays the fee and interest due so far, and only then tax. Tax paid after the
    # due date does not reduce s.234A, which names only advance tax and TDS.
    unpaid, a, b, used, to_tax, in_time = max(0, due - paid), 0, 0, 0, 0, 0
    for year, month in [(due_date.year, m) for m in range(4, filed.month + 1)]:
        b += max(0, unpaid - to_tax) // 100 if liable and paid * 10 < due * 9 else 0
        a += max(0, unpaid - in_time) // 100 if month > 7 else 0
        for x in sorted(p["self_assessment_tax"], key=lambda x: x["paid_on"]):
            if (x["paid_on"].year, x["paid_on"].month) == (year, month):
                charges = min(x["amount"], max(0, (fee if x["paid_on"] > due_date else 0) + a + b + late_instalments - used))
                used, to_tax = used + charges, to_tax + x["amount"] - charges
                in_time = to_tax if x["paid_on"] <= due_date else in_time
    return {"interest_234A": a, "interest_234B": b, "interest_234C": int(late_instalments), "fee_234F": fee}


def compute(p: dict, regime: str) -> dict:
    """The same names as the engine's lines. Without `net_tax` if the income is too high for ITR-1."""
    old, o = regime == "old", p["other_sources"]
    year = YEARS[p["income_year"]]
    age = next((a for a in (80, 60) if has_turned(p["date_of_birth"], a, year["end"])), 0)
    exemption = {0: 250000, 60: 300000, 80: 500000}[age] if old else 400000
    pension = o["family_pension"] - min(rupee(F(o["family_pension"], 3)), 15000 if old else year["pension"])
    pay, other = salary(p, old), o["savings_interest"] + o["deposit_interest"] + o["dividend"] + o["other"] + pension
    home = house(p, old)
    set_off = max(home, -200000, -(pay + other)) if old else max(home, 0)
    income = pay + set_off + other
    left = rupee(income - deductions(p, old, age, income))
    taxable, total = ten(left), ten(left + p["ltcg_112a"])
    out = {"gross_total_income": income + p["ltcg_112a"], "income_taxed_at_slab_rates": taxable, "total_income": total,
           "loss_to_carry": old and set_off > home}
    if total > 5000000:
        return out
    after_rebate, cess = tax_on(taxable, total, regime, exemption)
    relief = min(p["relief_section_89"], after_rebate + cess) if p["salaries"] or o["family_pension"] else 0
    tax = after_rebate + cess - relief
    charges = interest_and_fee(p, regime, age, exemption, tax, relief, income + p["ltcg_112a"], taxable, total)
    paid = p["tds_tcs"] + sum(x["amount"] for x in (*p["advance_tax"], *p["self_assessment_tax"]))
    return {**out, "tax_after_rebate": rupee(after_rebate), "cess": rupee(cess), "net_tax": rupee(tax), **charges, "balance": ten(tax + sum(charges.values()) - paid)}
