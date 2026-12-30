"""Tax already paid: deducted by others, collected by sellers, and paid by challan. The rows have to add up to what the case claims."""
from typing import NamedTuple

from .needs import Needs
from .portal import Portal, section_code

GROUP, CHALLANS = "Tax deducted (TDS and TCS)", "Challans"


class Credits(NamedTuple):
    salary: list[dict]
    other: list[dict]
    buyer: list[dict]
    tcs: list[dict]

    @property
    def tds(self) -> int:
        return sum(x["tax"] for part in (self.salary, self.other, self.buyer) for x in part)

    @property
    def collected(self) -> int:
        return sum(x["tax"] for x in self.tcs)


KINDS = {"salary": "TDS on salary", "other": "TDS on other income", "tcs": "TCS"}


def credits(n: Needs, p: Portal, claimed: int, places: dict[str, str]) -> Credits:
    """`places` says where this form keeps a TAN, a TDS section and so on. Tax claimed in the case but not in the prefilled file is asked for, row by row."""
    out = Credits(p.salary_tds, p.other_tds, p.buyer_tds, p.tcs)
    if any(not x.get("own", True) for x in (*out.other, *out.buyer, *out.tcs)):
        n.cannot.append("Tax deducted in another person's name")
    short = claimed - out.tds - out.collected
    if short < 0:
        n.case.append(f"The portal's file shows Rs {out.tds + out.collected} of tax deducted and collected, but this case claims Rs {claimed}. Correct the case, or take a fresh prefilled file")
    more = {"salary": [], "other": [], "tcs": []}
    for key, amount in n.rows("tds", f"Tax of Rs {short} that is not in the portal's file", short, GROUP) if short > 0 else []:
        kind = n.ask(f"{key}.kind", "What is it?", group=GROUP, choices=KINDS)
        more[kind or "other"].append({"key": key, "tax": amount or 0, "tan": None, "name": None, "own": True})
    out = Credits(out.salary + more["salary"], out.other + more["other"], out.buyer, out.tcs + more["tcs"])
    for part, rows in zip(("salary", "other", "buyer", "tcs"), out):
        for i, x in enumerate(rows):
            _complete(n, x, x.get("key", f"credit.{part}.{i}"), part, places)
    return out


def _complete(n: Needs, x: dict, key: str, part: str, places: dict[str, str]) -> None:
    who = x.get("name") or f"the entry of Rs {x['tax']}"

    def ask(name: str, label: str, place: str, have=None):
        return n.ask(f"{key}.{name}", f"{label}, {who}", places[place], have, group=GROUP)
    if part == "buyer":
        x["pan"] = ask("pan", "PAN of the tenant or buyer", "pan", x.get("pan"))
    else:
        x["tan"] = ask("tan", "TAN", "tan", x.get("tan"))
    x["name"] = n.ask(f"{key}.name", f"Name of who deducted Rs {x['tax']}", places["name"], x.get("name"), group=GROUP)
    if part == "salary":
        x["income"] = x.get("income") or n.ask(f"{key}.income", f"Salary on which it was deducted, {who}", group=GROUP, kind="amount")
    elif part != "tcs":
        x["section"] = ask("section", "TDS section", "section", section_code(x.get("section"), n.form.place(places["section"]).choices))
        x["gross"] = x.get("gross") or n.ask(f"{key}.gross", f"Amount paid before TDS, {who}", group=GROUP, kind="amount")
        if places.get("head"):
            x["head"] = ask("head", "Kind of income", "head", x.get("head"))


def challans(n: Needs, p: Portal, inputs: dict, at: str) -> list[dict]:
    left, out = p.payments, []
    for i, paid in enumerate([*inputs.get("advance_tax", []), *inputs.get("self_assessment_tax", [])]):
        same = next((x for x in left if x["on"] == str(paid["paid_on"]) and x["amount"] == paid["amount"]), None)
        if same:
            left = [x for x in left if x is not same]

        def ask(key: str, label: str, place: str, have=None, i=i, paid=paid):
            return n.ask(f"challan.{i}.{key}", f"{label}, Rs {paid['amount']} paid on {paid['paid_on']}", f"{at}.{place}", have, group=CHALLANS)
        out.append({"BSRCode": ask("bsr", "BSR code", "BSRCode", same and same["bsr"]), "DateDep": str(paid["paid_on"]),
                    "SrlNoOfChaln": ask("serial", "Challan serial number", "SrlNoOfChaln", same and same["serial"]), "Amt": paid["amount"]})
    if left:
        n.case.append(f"The portal's file has {len(left)} challan{'s' if len(left) > 1 else ''} that this case does not have, Rs {sum(x['amount'] or 0 for x in left)} in all. Add them under Tax, Add or change a figure")
    return out
