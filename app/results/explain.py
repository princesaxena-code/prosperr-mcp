"""How each line was worked out. The steps are built again from the inputs and the rules, and must add up to the engine's figure.
`adds_up` says whether they do; the tests require it for every line that has steps."""
from datetime import date

from prosperr.common import RULES, in_words, month_number, one_percent, pct, to_date
from prosperr.income import hra_exemption, self_occupied_interest
from prosperr.sections import cite, in_words_of_the_act
from prosperr.tax import age_during_year, slabs_for
from prosperr.years import FIRST, in_year

from ..engine import MODELS
from .lines import LABELS, lines

RULE = {
    "gross_salary": "s.17(1), 17(2) and 17(3)", "income_from_salary": "s.10, s.16", "income_from_house_property": "s.22 to 25A", "income_from_other_sources": "s.56, 57",
    "income_from_business": "s.28, 30 to 38, 43B, 44AD, 44ADA, 44AE", "relief_share_of_association": "s.86",
    "short_term_gains": "s.45, 48, 111A", "long_term_gains": "s.45, 48, 112, 112A", "crypto_gains": "s.115BBH", "losses_set_off": "s.70, 71, 74",
    "gross_total_income": "s.14, 80B(5)", "total_deductions": "Chapter VI-A (80C to 80U)", "total_income": "s.2(45), rounded to ₹10 by s.288A",
    "rebate_87A": "s.87A",
    "relief_89": "s.89", "foreign_tax_relief": "s.90, 90A, 91", "interest_234A": "s.234A, Rule 119A", "interest_234B": "s.234B, Rule 119A",
    "interest_234C": "s.234C, Rule 119A", "fee_234F": "s.234F", "total_liability": "s.140A", "tds_tcs": "s.199, 206C(4)", "advance_tax": "s.208 to 211",
    "self_assessment_tax": "s.140A", "tax_payable": "s.140A, rounded to ₹10 by s.288B", "refund": "s.237, rounded to ₹10 by s.288B",
}
FROM_THE_RULES = {"tax_at_special_rates": "special_rates", "surcharge": "surcharge", "cess": "cess_percent", "net_tax": "cess_percent"}  # already in the words of the year's Act
WITH_PAISE = {"tax_at_slab_rates", "tax_at_special_rates", "surcharge", "cess", "foreign_tax_relief", "relief_share_of_association", "net_tax"}
ROUNDED_APART = {"income_from_business", "total_deductions"}  # their parts can end in half a rupee
POOLS = {"short_term_slab": "Short-term, at slab rates", "short_term_111A": "Short-term on listed shares", "long_term_112": "Long-term, 12.5%",
         "long_term_112A": "Long-term on listed shares", "crypto": "Crypto", "lottery": "Winnings", "other_heads": "Other income"}
PRESUMED = {"44AD": "Business, 6% or 8% of turnover, s.44AD", "44ADA": "Profession, half of the receipts, s.44ADA", "44AE": "Goods vehicles, s.44AE", "non_resident": "Non-resident's business, a share of receipts"}


def money(n: int) -> str:
    s, out = str(abs(int(n))), ""
    s, out = s[:-3], s[-3:]
    while s:
        s, out = s[:-2], f"{s[-2:]},{out}"
    return f"{'-' if n < 0 else ''}₹{out}"


def _name(pool: str) -> str:
    return POOLS.get(pool, pool.replace("_", " ").capitalize())


def loss_name(kind: str) -> str:
    return "This year's depreciation" if kind == "this_years_depreciation" else kind.replace("_", " ").capitalize()


class _Explain:
    def __init__(self, form: str, inputs: dict, r: dict):
        self.t, self.r, self.regime = MODELS[form](**inputs), r, r["regime"]
        self.itr2 = form in ("ITR-2", "ITR-3")  # the long forms, with capital gains, losses and special rates
        self.all = lines(r)
        resident = getattr(self.t, "status", "individual") == "individual" and (not self.itr2 or self.t.is_resident)
        self.slabs = slabs_for(self.regime, age_during_year(self.t.date_of_birth) if resident else 0)

    def line(self, name: str) -> dict:
        value = self.all[name]
        steps, text = getattr(self, f"_{name}", lambda: ([], ""))()
        steps = [{"text": what, "amount": amount} for what, amount in steps if amount or len(steps) == 1]
        total = sum(s["amount"] for s in steps)
        half = self.itr2 and self.t.spouse_income_5a is not None  # shared income can have half a rupee in every line
        # The first are rounded to Rs 10 by law. Tax keeps its paise until then (s.288B), but each line is shown in whole rupees.
        close = 5 if name in ("total_income", "tax_payable", "refund") else 3 if name in WITH_PAISE | ROUNDED_APART or half else 0
        if name in FROM_THE_RULES:
            rule = RULES["sources"][FROM_THE_RULES[name]].split(";" if name == "tax_at_special_rates" else "\n")[0]
        elif name == "tax_at_slab_rates":
            rule = cite("s.115BAC(1A)") if self.regime == "new" else "FA 2026, First Schedule"
        else:
            rule = cite(RULE.get(name, ""))
        return {"line": name, "label": LABELS[name], "value": value, "steps": steps, "text": text, "rule": rule,
                "adds_up": abs(total - value) <= close if steps else None}

    # Income

    def _gross_salary(self):
        return [(f"Employer {i}", s.gross_salary) for i, s in enumerate(self.t.salaries, 1)], ""

    def _income_from_salary(self):
        s = self.r["salary"]
        text = ""
        if s["hra_exemption"]:
            text = "HRA exempt is the least of: HRA received, rent paid less 10% of basic pay, and " + ("50%" if any(x.metro for x in self.t.salaries) else "40%") \
                + " of basic pay. For each employer: " + ", ".join(money(hra_exemption(x)) for x in self.t.salaries)
        elif self.regime == "new" and any(x.hra_received or x.other_exempt_allowances_old_regime_only for x in self.t.salaries):
            text = "The new regime does not exempt HRA and similar allowances"
        return [("Gross salary", s["gross_salary"]), ("HRA exempt, s.10(13A)", -s["hra_exemption"]), ("Other exempt pay, s.10", -s["other_exempt_allowances"]),
                ("Standard deduction, s.16(ia)", -s["standard_deduction"]), ("Entertainment allowance, s.16(ii)", -s["entertainment_allowance"]),
                ("Professional tax, s.16(iii)", -s["professional_tax"])], text

    def _income_from_house_property(self):
        steps, rate = [], RULES["house_property"]["standard_deduction_percent"]
        for i, h in enumerate(self.t.house_properties, 1):
            if h.arrears_of_rent_received:
                steps.append((f"House {i}: arrears of rent, less 30%", h.arrears_of_rent_received - pct(h.arrears_of_rent_received, rate)))
            if h.kind == "let_out":
                value = max(0, h.annual_rent - h.unrealised_rent - h.municipal_taxes_paid)
                steps += [(f"House {i}: rent less municipal tax", value), (f"House {i}: 30% deduction, s.24(a)", -pct(value, rate)),
                          (f"House {i}: home loan interest, s.24(b)", -h.loan_interest)]
        if self.regime == "old" and (interest := self_occupied_interest(self.t)):
            steps.append(("Own home: loan interest, up to ₹2 lakh", -interest))
        text = "The new regime allows no loan interest on an own home" if self.regime == "new" and any(h.kind == "self_occupied" and h.loan_interest for h in self.t.house_properties) else ""
        gap = self.all["income_from_house_property"] - sum(a for _, a in steps)
        if gap > 0 and not self.itr2:
            steps.append(("Loss that cannot be used this year", gap))
        return steps, text

    def _income_from_business(self):
        b = self.r["business"]
        if not self.itr2:
            steps = [(PRESUMED[k], b[f"income_{k}"]) for k in ("44AD", "44ADA", "44AE")]
            text = "; ".join(f"{what} {money(b[k])}" for k, what in (("turnover_44AD", "Turnover"), ("receipts_44ADA", "Receipts of the profession")) if b[k])
            return steps, text + ". More counts if more was declared" if text else "A fixed sum for each vehicle and month"
        steps = [(f"{x['name']}: profit" if x["profit"] >= 0 else f"{x['name']}: loss", x["profit"]) for x in b["businesses"]] + [(PRESUMED[k], v) for k, v in b["presumptive"].items()]
        steps += [("Interest and pay from firms", b["interest_and_pay_from_firms"]), ("Share of associations", b["share_of_associations"]), ("Received from a closed business", b["closed_businesses"]),
                  ("Head office expenses above the limit", b["head_office_expenses_not_allowed"])]
        rest = self.all["income_from_business"] - sum(a for _, a in steps)
        if abs(rest) > 1:
            shared = self.t.spouse_income_5a is not None
            steps.append(("The spouse's business income, and half of all of it left to the spouse" if shared else "Business income of others, taxed here", rest))
        return steps, "Before losses of other years. A loss is set off below" if any(a < 0 for _, a in steps) else ""

    def _income_from_other_sources(self):
        o, x = self.t.other_sources, self.r["other_sources"]
        here = not self.itr2 or self.t.is_resident
        steps = [("Savings interest", o.savings_interest), ("FD and RD interest", o.deposit_interest), ("Dividend", o.dividend if here else 0),
                 ("Family pension", o.family_pension), ("Other", o.other), ("Family pension deduction, s.57(iia)", -x["family_pension_deduction"])]
        done = {"family_pension_deduction", "income_from_other_sources"}
        for k, v in x.items():
            if k not in done and v:
                steps.append((k.replace("_", " ").capitalize(), -v if k in ("interest_on_loan_for_dividend", "other_expenses", "minor_child_exemption") else v))
        return steps, ""

    def _sales(self, prefix: str):
        pools = self.r["capital_gains"]["by_rate"] if self.itr2 else {}
        return [(_name(k), v) for k, v in pools.items() if k.startswith(prefix) and v > 0]

    def _short_term_gains(self):
        return self._sales("short_term"), "Before losses"

    def _long_term_gains(self):
        if not self.itr2:
            return [("Gain on listed shares and equity funds, tax free", self.all["long_term_gains"])], ""
        return self._sales("long_term"), "Before losses"

    def _crypto_gains(self):
        return [("Crypto gains, with no set-off of losses", self.all["crypto_gains"])], ""

    def _losses_set_off(self):
        return [(loss_name(k), v) for k, v in self.r["losses_set_off"].items()], "Used in the order that gives the lowest tax"

    def _gross_total_income(self):
        a = self.all
        if not self.itr2:
            return [("Salary", a["income_from_salary"]), ("House property", a["income_from_house_property"]), ("Business or profession", a.get("income_from_business", 0)), ("Other sources", a["income_from_other_sources"]),
                    ("Tax-free gain on listed shares", a["long_term_gains"])], ""
        left = self.r["capital_gains"]["after_losses"]
        special = {k: v["income"] for k, v in self.r["tax_at_special_rates"].items()}
        gains = sum(v for k, v in left.items() if k == "short_term_slab")
        slab = a["gross_total_income"] - sum(special.values()) - gains
        kinds = "Salary, house, business and other income" if "business" in self.r else "Salary, house and other income"
        return [(f"{kinds} at slab rates, after losses", slab), ("Short-term gains at slab rates", gains),
                *((_name(k), v) for k, v in special.items())], ""

    def _total_deductions(self):
        d = self.r["deductions_chapter_via"]
        text = "The new regime allows only the employer's NPS contribution and a few others" if self.regime == "new" else "After the limit in each section"
        steps = [(k, v) for k, v in d.items() if k != "total_allowed"]
        if (over := sum(v for _, v in steps) - d["total_allowed"]) > 1:
            steps.append(("Deductions cannot be more than the income they are set against", -over))
        return steps, text

    def _total_income(self):
        return [("Gross total income", self.all["gross_total_income"]), ("Deductions", -self.all["total_deductions"])], ""

    # Tax

    @property
    def at_slab(self) -> int:
        if not self.itr2:
            return self.r["income_taxed_at_slab_rates"]
        return max(0, self.all["total_income"] - sum(x["income"] for x in self.r["tax_at_special_rates"].values()))

    def _slabs(self, income: int, sign: int = 1):
        lower = 0
        for upper, rate in self.slabs:
            part = max(0, (income if upper is None else min(income, upper)) - lower)
            if part and rate:
                yield f"{rate}% on {money(part)}" + (f" (up to {money(upper)})" if upper and income > upper else ""), sign * part * rate / 100
            lower = upper or lower

    def _tax_at_slab_rates(self):
        if self.r.get("taxed_as_a_firm"):
            return [(f"{RULES['firm']['percent']}% on {money(self.at_slab)}", self.all["tax_at_slab_rates"])], "A firm pays one rate on all its income"
        farm, income = (self.t.agricultural_income if self.itr2 else 0), self.at_slab
        free = self.slabs[0][0]
        if farm > RULES["agricultural_income_limit"] and income > free:
            whole, less = sum(a for _, a in self._slabs(income + farm)), sum(a for _, a in self._slabs(farm + free))
            steps = [(f"Slab tax on {money(income + farm)}, with farm income", _half_up(whole)), (f"Less slab tax on {money(farm + free)}", -_half_up(less))]
        else:
            steps = list(self._slabs(income))
            if steps:  # each part can have paise; the sum is rounded once
                exact = sum(a for _, a in steps)
                steps = _whole(steps, _half_up(exact))
        return steps, f"Income at slab rates: {money(income)}. The first {money(free)} is tax free"

    def _tax_at_special_rates(self):
        return [(f"{_name(k)}: on {money(v['taxable'])}", v["tax"]) for k, v in self.r["tax_at_special_rates"].items()], \
            "₹1.25 lakh of long-term gain on listed shares is tax free" if "long_term_112A" in self.r["tax_at_special_rates"] else ""

    def _rebate_87A(self):
        limit = RULES[self.regime]["rebate_income_limit"]
        most = RULES[self.regime]["rebate_max"]
        text = f"For income up to {money(limit)}, up to {money(most)}." + (" Gains and winnings count for the limit, but the tax on them is not rebated. Just above it, tax cannot be more than the income above the limit"
                                                                                 if self.regime == "new" else "")
        return [("Rebate", self.all["rebate_87A"])], text

    def _surcharge(self):
        r = self.r
        return [("Surcharge before relief", r.get("surcharge_before_relief", self.all["surcharge"])), ("Marginal relief", -r.get("marginal_relief", 0))], \
            "Starts when total income is above ₹50 lakh"

    def _cess(self):
        base = self.r["tax_after_rebate"] + self.all.get("surcharge", 0)
        return [(f"4% of {money(base)}", pct(base, RULES["cess_percent"]))], ""

    def _relief_89(self):
        return [("Relief for salary arrears", self.all["relief_89"])], ""

    def _foreign_tax_relief(self):
        return [("With a treaty, s.90", self.r["relief_90"]), ("Without a treaty, s.91", self.r["relief_91"])], ""

    def _relief_share_of_association(self):
        return [("At the average rate of tax", self.all["relief_share_of_association"])], "The association has paid tax on this share already"

    def _net_tax(self):
        a, r = self.all, self.r
        steps = [("Tax at slab rates", a["tax_at_slab_rates"]), ("Tax at special rates", a.get("tax_at_special_rates", 0)), ("Rebate u/s 87A", -a["rebate_87A"]),
                 ("Surcharge", a.get("surcharge", 0)), ("Cess", a["cess"]), ("Relief u/s 89", -a["relief_89"]), ("Relief for foreign tax", -a.get("foreign_tax_relief", 0)),
                 ("Relief for a share of an association", -a.get("relief_share_of_association", 0))]
        if self.itr2:
            steps += [("Raised to minimum tax, s.115JC", max(0, r["minimum_tax"]["tax"] - r["tax_with_cess"])),
                      ("Minimum tax credit used", -r["minimum_tax_credit_used"]), ("Tax on start-up shares put off", -r["startup_share_tax_put_off"]),
                      ("Tax on start-up shares now due", r["startup_share_tax_now_due"])]
            if a["net_tax"] == 0 and (over := -sum(x for _, x in steps)) > 0:
                steps.append(("Tax cannot go below zero", over))
        return steps, ""

    # Interest and payment

    @property
    def assessed(self) -> int:
        return max(0, self.all["net_tax"] - self.all["tds_tcs"])

    @property
    def due(self) -> str:
        """With business income the last date is later, and later still with an audit."""
        return str(self.r.get("due_date", RULES["due_date"]))

    @property
    def after(self) -> int:
        """The calendar year in which the year ends."""
        return to_date(RULES["fy_end"]).year

    def _interest_234A(self):
        if not self.all["interest_234A"]:
            return [("Filed by the due date, or no tax left to pay", 0)], ""
        months = month_number(self.t.filing_date) - month_number(to_date(self.due))
        steps = [(f"1% of {money(self._short // 100 * 100)} × {months} months", one_percent(self._short) * months)]
        return self._if_right(steps, "interest_234A", f"1% for each month after {in_words(self.due)}, on tax unpaid. Tax paid after that date does not reduce it")

    @property
    def _short(self) -> int:
        return max(0, self.assessed - self.all["advance_tax"])

    def _interest_234B(self):
        if not self.all["interest_234B"]:
            return [("90% of the tax was paid in time, or less than ₹10,000 was due", 0)], ""
        months = month_number(self.t.filing_date) - month_number(to_date(RULES["fy_end"]))
        steps = [(f"1% of {money(self._short // 100 * 100)} × {months} months from April {self.after}", one_percent(self._short) * months)]
        return self._if_right(steps, "interest_234B", f"1% a month from April {self.after}, as under 90% of the tax was paid in advance. Part payments reduce it month by month")

    def _interest_234C(self):
        if not self.all["interest_234C"]:
            return [("Instalments were paid in time, or none were needed", 0)], ""
        steps = []
        for q in RULES["advance_tax"]["instalments"]:
            paid = sum(p.amount for p in self.t.advance_tax if p.paid_on <= to_date(q["pay_by"]))
            if paid * 100 < self.assessed * q["safe_percent"]:
                short = self.assessed * q["required_percent"] // 100 - paid
                steps.append((f"By {date.fromisoformat(q['pay_by']):%d %b %Y}: {money(short)} short of {q['required_percent']}%, 1% × {q['months']}", one_percent(short) * q["months"]))
        return self._if_right(steps, "interest_234C", "1% a month on each advance tax instalment that fell short. Gains and dividends count only after they arose, if all the tax on them was "
                              f"paid by {in_words(RULES['fy_end'])}")

    def _if_right(self, steps, name: str, text: str):
        """Part payments and dated income need the engine's month-by-month working, so simple steps are shown only if they give its figure."""
        return (steps, text) if sum(a for _, a in steps) == self.all[name] else ([], text)

    def _fee_234F(self):
        return [(f"Fee for filing after {in_words(self.due)}" if self.all["fee_234F"] else "Filed in time, or not required to file", self.all["fee_234F"])], \
            "₹1,000 if total income is up to ₹5 lakh, otherwise ₹5,000" if self.all["fee_234F"] else ""

    def _total_liability(self):
        a = self.all
        return [("Net tax", a["net_tax"]), ("Interest u/s 234A", a["interest_234A"]), ("Interest u/s 234B", a["interest_234B"]),
                ("Interest u/s 234C", a["interest_234C"]), ("Late filing fee", a["fee_234F"])], ""

    def _tds_tcs(self):
        return [("Tax deducted and collected at source", self.all["tds_tcs"])], ""

    def _advance_tax(self):
        return [(f"Paid on {p.paid_on:%d %b %Y}", p.amount) for p in self.t.advance_tax], ""

    def _self_assessment_tax(self):
        return [(f"Paid on {p.paid_on:%d %b %Y}", p.amount) for p in self.t.self_assessment_tax], ""

    def _balance(self):
        a = self.all
        return [("Tax, interest and fee", a["total_liability"]), ("TDS and TCS", -a["tds_tcs"]), ("Advance tax", -a["advance_tax"]), ("Self-assessment tax", -a["self_assessment_tax"])]

    def _tax_payable(self):
        return (self._balance(), "") if self.all["tax_payable"] else ([("Nothing more to pay", 0)], "")

    def _refund(self):
        return ([(what, -amount) for what, amount in self._balance()], "") if self.all["refund"] else ([("No refund", 0)], "")


def _half_up(x: float) -> int:
    return int(x + 0.5)


def _whole(steps: list, total: int) -> list:
    """Whole rupees that still add up: the last step takes the rounding."""
    whole = [(what, _half_up(a)) for what, a in steps]
    what, last = whole[-1]
    return [*whole[:-1], (what, last + total - sum(a for _, a in whole))]


def explain(form: str, inputs: dict, regime_result: dict) -> list[dict]:
    """Every line of one regime. Empty if the engine could not compute the tax."""
    if "net_tax" not in regime_result or "refund" not in regime_result:
        return []
    with in_year(inputs.get("income_year", FIRST)):
        e = _Explain(form, inputs, regime_result)
        return [{**x, "label": cite(x["label"]), "text": cite(x["text"]), "steps": in_words_of_the_act(x["steps"])} for x in map(e.line, e.all)]
