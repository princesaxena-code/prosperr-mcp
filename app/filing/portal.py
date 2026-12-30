"""What the portal's prefilled file says about the person, for the return file. Read in memory for one request and never stored."""
import re
from typing import NamedTuple


class Portal(NamedTuple):
    data: dict

    def _get(self, *path, default=None):
        node = self.data
        for name in path:
            node = node.get(name) if isinstance(node, dict) else None
        return default if node is None else node

    @property
    def person(self) -> dict:
        return self._get("personalInfo", default={})

    @property
    def address(self) -> dict:
        return self._get("personalInfo", "address", default={})

    @property
    def father(self) -> str:
        return self.person.get("fatherName") or self._get("verification", "declaration", "fatherName", default="")

    @property
    def banks(self) -> list[dict]:
        return [b for x in self._get("bankAccountDtls", default=[]) for b in x.get("addtnlBankDetails") or [] if b.get("bankAccountNo")]

    @property
    def employers(self) -> list[dict]:
        """One per employer, from the employers' own TDS returns, or else from the AIS."""
        out = {}
        for part in ("form24q", "insights"):
            for x in self._get(part, "salaries", "salary", default=[]):
                if x.get("nameOfEmployer"):
                    out.setdefault(x.get("tanOfEmployer") or x["nameOfEmployer"], x)
        return list(out.values())

    @property
    def salary_tds(self) -> list[dict]:
        return [{**_deductor(x), "income": x.get("incChrgSal") or 0, "tax": x["totalTDSSal"]} for x in self._get("form26as", "tdsOnSalaries", "tdsOnSalary", default=[]) if x.get("totalTDSSal")]

    @property
    def other_tds(self) -> list[dict]:
        return [{**_deductor(x), "section": x.get("sectionCode"), "head": x.get("headOfIncome"), "gross": x.get("grossAmount"), "tax": tax, "own": x.get("TDSCreditName") in (None, "", "S")}
                for x in self._get("form26as", "tdsOnOthThanSals", "tdSonOthThanSal", default=[]) if (tax := _tax(x))]

    @property
    def buyer_tds(self) -> list[dict]:
        """Tax deducted by a tenant, or by the buyer of a house."""
        return [{"pan": x.get("panOfTenant"), "name": x.get("nameOfTenant"), "section": x.get("sectionCode"), "head": x.get("HeadOfIncome"), "gross": x.get("grossAmount"), "tax": tax,
                 "own": x.get("TDSCreditName") in (None, "", "S")} for x in self._get("form26as", "scheduleTDS3Dtls", "tds3Details", default=[]) if (tax := _tax(x))]

    @property
    def tcs(self) -> list[dict]:
        return [{**_deductor(x), "tax": x.get("amtTCSClaimedThisYear") or x.get("amtfrm26AS"), "own": x.get("TCSCreditName") in (None, "", "S", "1")}
                for x in self._get("form26as", "scheduleTCS", "tcs", default=[]) if x.get("amtTCSClaimedThisYear") or x.get("amtfrm26AS")]

    @property
    def payments(self) -> list[dict]:
        return [{"on": (x.get("dateDep") or "")[:10], "amount": x.get("amt"), "bsr": x.get("bsrCode"), "serial": x.get("srlNoOfChaln")} for x in self._get("form26as", "taxPayments", "taxPayment", default=[])]

    @property
    def last_houses(self) -> list[dict]:
        """Houses in the last filed return. Only a hint: the person may have moved, sold or bought since."""
        return self._get("lastFiledITR", "scheduleHP", "propertyDetails", default=[])

    def filed_on(self, assessment_year: str) -> str | None:
        """When the return that carried a loss forward was filed."""
        dates = [x.get("DateOfFiling") for x in self._get("scheduleCFL", "CarryFwdLossDetail", default=[]) if x.get("AssessmentYear") == assessment_year]
        return (dates[0] or "")[:10] or None if dates else None


def _deductor(x: dict) -> dict:
    d = x.get("employerOrDeductorOrCollectDetl") or {}
    return {"tan": d.get("tan"), "name": d.get("employerOrDeductorOrCollecterName")}


def _tax(x: dict) -> int:
    return (x.get("taxDeductCreditDtls") or {}).get("taxClaimedOwnHands") or 0


def section_code(code: str | None, choices: dict[str, str]) -> str | None:
    """Form 26AS and the return file write some sections differently: 4JB is 94J-B. A code that could mean two sections is left to the user."""
    if not code:
        return None
    other = [c for c, text in choices.items() if re.search(rf"/{re.escape(code)}\s*-", text)]
    if code in choices:
        return code if not other else None
    return other[0] if other else None  # the first is for a resident, where a non-resident has another
