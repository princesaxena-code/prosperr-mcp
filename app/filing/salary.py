"""Salary: each employer's split into salary, perquisites and profits in lieu, and what is exempt. Used by both forms."""
from typing import NamedTuple

from prosperr.common import pct
from prosperr.income import hra_exemption
from prosperr.models import CommonFacts

from .needs import Needs
from .portal import Portal

GROUP = "Salary"
PENSIONS = ("PE", "PESG", "PEPS", "PEO")
CATEGORY = {"central_government": "CGOV", "state_government": "SGOV", "psu": "PSU", "other": "OTH"}
RETIREMENT = {"gratuity": "10(10)", "commuted_pension": "10(10A)", "leave_encashment": "10(10AA)", "retrenchment": "10(10B)(i)", "voluntary_retirement": "10(10C)"}
ONLY_OLD = ("10(5)", "10(14)(i)", "10(14)(ii)", "10(17)")


class Employer(NamedTuple):
    key: str
    have: dict  # from the portal's file; empty if none matches
    gross: int
    salary: int | None
    perquisites: int | None
    profits: int | None


def _split(x: dict) -> tuple[int, int, int]:
    s = x.get("salarys") or {}
    return s.get("salary") or 0, s.get("valueOfPerquisites") or 0, s.get("profitsinLieuOfSalary") or 0


def employers(n: Needs, p: Portal, t: CommonFacts) -> list[Employer]:
    """An employer in the portal's file is taken only if its salary is the one in the case, to the rupee."""
    left, out = p.employers, []
    for i, s in enumerate(t.salaries):
        key, who = f"employer.{i}", f"Employer {i + 1} (gross salary Rs {s.gross_salary})"
        have = next((x for x in left if sum(_split(x)) == s.gross_salary), None)
        if have:
            left = [x for x in left if x is not have]
            out.append(Employer(key, have, s.gross_salary, *_split(have)))
            continue
        have = left[0] if len(left) == len(t.salaries) == 1 else {}  # the only employer there is: the name is right, the split is not
        perquisites = n.ask(f"{key}.perquisites", f"{who}: perquisites, s.17(2)", group=GROUP, kind="amount")
        profits = n.ask(f"{key}.profits", f"{who}: profits in lieu of salary, s.17(3)", group=GROUP, kind="amount")
        salary = None if perquisites is None or profits is None else s.gross_salary - perquisites - profits
        if salary is not None and salary < 0:
            n.case.append(f"{who}: perquisites and profits in lieu are more than the gross salary")
        out.append(Employer(key, have, s.gross_salary, salary, perquisites, profits))
    return out


def category(n: Needs, key: str, given: str, at: str) -> str | None:
    if given in CATEGORY:
        return CATEGORY[given]
    kinds = {k: v for k, v in n.form.place(at).choices.items() if k in PENSIONS}
    return n.ask(f"{key}.pension", "Pension from which kind of employer?", group=GROUP, choices=kinds)


def exempt(n: Needs, t: CommonFacts, salary: dict, old: bool, at: str) -> list[dict]:
    """Rows of what is exempt u/s 10. `salary` is the engine's; its total is what the rows have to make."""
    found = {code: sum(getattr(s.retirement_pay, name) for s in t.salaries if s.retirement_pay) for name, code in RETIREMENT.items()}
    if salary["hra_exemption"]:
        found["10(13A)"] = salary["hra_exemption"]
    rest = salary["other_exempt_allowances"] - sum(v for k, v in found.items() if k != "10(13A)")
    if rest < 0:
        n.cannot.append("Retirement pay above the exempt limit: enter only the exempt part in the case")
    if rest > 0:
        left_out = {*RETIREMENT.values(), "10(13A)", "10(10B)(ii)", *(["10(14)(i)(115BAC)", "10(14)(ii)(115BAC)"] if old else ONLY_OLD)}
        choices = {k: v for k, v in n.form.place(at).choices.items() if k not in left_out}
        for key, amount in n.rows("allowance", f"Exempt allowances, Rs {rest} in all", rest, GROUP):
            kind = n.ask(f"{key}.kind", "Which exempt allowance?", group=GROUP, choices=choices)
            if kind:
                found[kind] = found.get(kind, 0) + (amount or 0)
    return [{"SalNatureDesc": k, "SalOthAmount": v} for k, v in found.items() if v]


def rent_table(n: Needs, t: CommonFacts, salary: dict) -> dict | None:
    """The working of the house rent exemption. The format has one table for the year, so several employers or periods have to give the same total in it."""
    if not salary["hra_exemption"]:
        return None
    paid = [s for s in t.salaries if hra_exemption(s)]
    basic, received, rent = (sum(getattr(s, name) for s in paid) for name in ("basic_plus_da", "hra_received", "rent_paid"))
    metro, tenth = paid[0].metro, pct(basic, 10)
    share = pct(basic, 50 if metro else 40)
    if len({s.metro for s in paid}) > 1 or abs(max(0, min(received, rent - tenth, share)) - salary["hra_exemption"]) > 1:
        n.cannot.append("House rent exemption worked out for more than one period or employer: the format has a single table for the year")
        return None
    more = {"BasicSalary": basic} if n.form.root in ("ITR1", "ITR4") else {}  # basic pay and dearness allowance are one figure in the case
    return {"Placeofwork": "1" if metro else "2", "ActlHRARecv": received, "ActlRentPaid": rent, "DtlsSalUsSec171": basic, **more,
            "ActlRentPaid10Per": max(0, rent - tenth), "Sal40Or50Per": share, "EligbleExmpAllwncUs13A": salary["hra_exemption"]}


# Where the format asks what a part of the salary is made of: (the field here, its name in the portal's file, in words)
NATURE = {"NatureOfSalary": ("salary", "natureOfSalary", "salary"), "NatureOfPerquisites": ("perquisites", "natureOfPerquisites", "perquisites"),
          "NatureOfProfitInLieuOfSalary": ("profits", "natureOfProfitInLieuOfSalary", "profits in lieu of salary")}


def nature(n: Needs, e: Employer, i: int, at: str, field: str, portal_name: str, words: str) -> dict | None:
    """What the amount is made of. The portal's own split is used if it adds up; else the user gives one."""
    total, place = getattr(e, field), n.form.place(f"{at}.OthersIncDtls.NatureDesc")
    if not total:
        return None
    given = [(str(x.get("natureDesc")), x["othAmount"]) for x in ((e.have.get("salarys") or {}).get(portal_name) or {}).get("othersIncDtls") or [] if x.get("othAmount")]
    if given and sum(amount for _, amount in given) == total and all(code in place.choices and code != "OTH" for code, _ in given):
        return {"OthersIncDtls": [{"NatureDesc": code, "OthAmount": amount} for code, amount in given]}
    rows = []
    for key, amount in n.rows(f"{e.key}.{field}.part", f"Employer {i + 1}: kinds of pay within {words}, Rs {total}", total, GROUP):
        code = n.ask(f"{key}.kind", f"Employer {i + 1}: which kind of {words}?", f"{at}.OthersIncDtls.NatureDesc", group=GROUP)
        rows.append({"NatureDesc": code, "OthAmount": amount, "OthNatOfInc": n.ask(f"{key}.text", f"Employer {i + 1}: describe this part of {words}", f"{at}.OthersIncDtls.OthNatOfInc", group=GROUP) if code == "OTH" else None})
    return {"OthersIncDtls": rows}
