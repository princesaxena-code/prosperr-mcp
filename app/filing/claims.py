"""Chapter VI-A deductions, and the schedule behind each one. In the new regime only the employer's NPS and the Agniveer fund are left."""
from prosperr.common import RULES, pct
from prosperr.models import CommonFacts

from .house import loans
from .needs import Needs

GROUP = "Deductions"
LOANS = {"80E": ("Education loan", "Schedule80E"), "80EE": ("Home loan, 80EE", "Schedule80EE"), "80EEA": ("Home loan, 80EEA", "Schedule80EEA"), "80EEB": ("Electric vehicle loan", "Schedule80EEB")}
DONATIONS = (("donations_80g_100_no_limit", "Don100Percent", "TotDon100Percent", "TotEligibleDon100Percent", 100, False), ("donations_80g_50_no_limit", "Don50PercentNoApprReqd", "TotDon50PercentNoApprReqd", "TotEligibleDon50Percent", 50, False),
             ("donations_80g_100_with_limit", "Don100PercentApprReqd", "TotDon100PercentApprReqd", "TotEligibleDon100PercentApprReqd", 100, True),
             ("donations_80g_50_with_limit", "Don50PercentApprReqd", "TotDon50PercentApprReqd", "TotEligibleDon50PercentApprReqd", 50, True))


def claims(n: Needs, t: CommonFacts, allowed: dict, old: bool, senior: bool, at: str, room: int) -> tuple[dict, dict]:
    """(the two lists of deductions: as claimed and as allowed, the schedules). `allowed` is the engine's; `at` is where the lists stand in this form;
    `room` is the income that a political donation can be set against (rule 667)."""
    d, o, usr = t.deductions, t.other_sources, f"{at}.UsrDeductUndChapVIA"
    claimed = {"80CCD(2)": sum(s.employer_nps_80ccd2 for s in t.salaries), "80CCH": d.section_80cch_government + (d.section_80cch if old else 0)}
    got = {k: v for k, v in allowed.items() if k != "total_allowed"}
    group = got.pop("80C/80CCC/80CCD(1)", 0)
    got["80C"] = min(d.section_80c, group)
    got["80CCD(1)"] = group - got["80C"]
    facts, schedules = {}, {}
    if old:
        claimed |= {"80C": d.section_80c, "80CCD(1)": d.section_80ccd1, "80CCD(1B)": d.section_80ccd1b, "80D": got.get("80D", 0), "80DD": got.get("80DD", 0), "80DDB": d.section_80ddb, "80U": got.get("80U", 0),
                    "80G": got.get("80G", 0), "80GG": got.get("80GG", 0), "80GGA": got.get("80GGA", 0), "80GGC": got.get("80GGC", 0), "80TTB" if senior else "80TTA": o.savings_interest + (o.deposit_interest if senior else 0),
                    **{k: getattr(d, f"section_{k.lower()}") if k in got else 0 for k in LOANS}}
        facts, schedules = _facts(n, claimed, d, usr), _schedules(n, t, claimed, got, senior, room)
        if "Schedule80GGC" in schedules:  # rule 666
            got["80GGC"] = min(got["80GGC"], schedules["Schedule80GGC"]["TotalEligibleDonationAmt80GGC"])
    names = {k: f"Section{k}" for k in (*claimed, *got)} | {"80CCD(1)": "Section80CCDEmployeeOrSE", "80CCD(1B)": "Section80CCD1B", "80CCD(2)": "Section80CCDEmployer", "80CCH": "AnyOthSec80CCH"}

    def listed(place: str, amounts: dict, total: int) -> dict:
        return {**n.form.empty(f"{at}.{place}"), **{names[k]: v for k, v in amounts.items() if v}, "TotalChapVIADeductions": total}
    return {"UsrDeductUndChapVIA": {**listed("UsrDeductUndChapVIA", claimed, sum(claimed.values())), **facts}, "DeductUndChapVIA": listed("DeductUndChapVIA", got, allowed["total_allowed"])}, schedules


def _facts(n: Needs, claimed: dict, d, usr: str) -> dict:
    """What stands beside the amounts: account and form numbers, and the illness."""
    out = {}
    if claimed["80CCD(1)"] or claimed["80CCD(1B)"]:
        out["PRANDtls"] = [{"PRANNum": n.ask("claim.pran", "NPS account number (PRAN)", f"{usr}.PRANDtls.PRANNum", group=GROUP)}]
    if claimed["80DDB"]:
        out |= {"Section80DDBUsrType": "2" if d.section_80ddb_patient_senior else "1", "NameOfSpecDisease80DDB": n.ask("claim.illness", "80DDB: illness treated", f"{usr}.NameOfSpecDisease80DDB", group=GROUP)}
    if claimed["80GG"]:
        out["Form10BAAckNum"] = n.ask("claim.form10ba", "80GG: acknowledgement number of Form 10BA", f"{usr}.Form10BAAckNum", group=GROUP)
    return out


def _schedules(n: Needs, t: CommonFacts, claimed: dict, got: dict, senior: bool, room: int) -> dict:
    d, out = t.deductions, {}
    if claimed["80C"]:
        rows = n.rows("claim.80c", "80C payments", claimed["80C"], GROUP)
        out["Schedule80C"] = {"Schedule80CDtls": [{"Amount": amount, "IdentificationNo": n.ask(f"{key}.number", f"80C payment {i + 1}: policy, account or receipt number", "Schedule80C.Schedule80CDtls.IdentificationNo", group=GROUP)}
                                                 for i, (key, amount) in enumerate(rows)], "TotalAmt": claimed["80C"]}
    if claimed["80D"]:
        out["Schedule80D"] = {"Sec80DSelfFamSrCtznHealth": _health(n, d, senior or d.self_family_has_senior, got["80D"])}
    for name, (label, schedule) in LOANS.items():
        if claimed[name]:
            extra = {"VehicleRegNo": "vehicle number"} if name == "80EEB" else None
            out[schedule] = {f"{schedule}Dtls": loans(n, f"claim.{name}", label, claimed[name], f"{schedule}.{schedule}Dtls", f"Interest{name}", GROUP, extra=extra), f"TotalInterest{name}": claimed[name]}
    if claimed["80EEA"]:
        out["Schedule80EEA"]["PropStmpDtyVal"] = d.home_loan.house_value if d.home_loan else n.ask("claim.stamp", "80EEA: stamp value of the house", "Schedule80EEA.PropStmpDtyVal", group=GROUP)
    if claimed["80G"]:
        out["Schedule80G"] = _donations(n, d, got["80G"])
    if claimed["80GGA"]:
        out["Schedule80GGA"] = _research(n, claimed["80GGA"])
    if claimed["80GGC"]:
        out["Schedule80GGC"] = _parties(n, claimed["80GGC"], max(0, room))
    for name, given in (("80DD", d.section_80dd), ("80U", d.section_80u)):
        if claimed[name]:
            out[f"Schedule{name}"] = _disability(n, name, given, got[name])
    return out


def _health(n: Needs, d, own_senior: bool, total: int) -> dict:
    r, at = RULES["deductions"], "Schedule80D.Sec80DSelfFamSrCtznHealth"
    own = {"premium": d.section_80d_self_family, "checkup": min(d.preventive_checkup_self_family, r["80d_preventive_cap"]), "medical": d.medical_expense_self_family_senior if own_senior else 0}
    parents = {"premium": d.section_80d_parents, "checkup": min(d.preventive_checkup_parents, r["80d_preventive_cap"]), "medical": d.medical_expense_parents_senior if d.parents_senior else 0}
    own_cap, parent_cap = (r["80d_cap_senior" if x else "80d_cap"] for x in (own_senior, d.parents_senior))
    # Both check-ups together have one limit, so each takes only what still helps.
    own["checkup"] = min(own["checkup"], max(0, own_cap - own["premium"] - own["medical"]))
    parents["checkup"] = min(parents["checkup"], max(0, parent_cap - parents["premium"] - parents["medical"]), r["80d_preventive_cap"] - own["checkup"])
    out = {**n.form.empty(at), "EligibleAmountOfDedn": total}
    for part, cap, senior, flag, none, names in (
            (own, own_cap, own_senior, "SeniorCitizenFlag", "S", (("SelfAndFamily", "HealthInsPremSlfFam", "Sec80DSelfFamHIDtls", "PrevHlthChckUpSlfFam", ""),
                                                                  ("SelfAndFamilySeniorCitizen", "HlthInsPremSlfFamSrCtzn", "Sec80DSelfFamSrCtznHIDtls", "PrevHlthChckUpSlfFamSrCtzn", "MedicalExpSlfFamSrCtzn"))),
            (parents, parent_cap, d.parents_senior, "ParentsSeniorCitizenFlag", "P", (("Parents", "HlthInsPremParents", "Sec80DParentsHIDtls", "PrevHlthChckUpParents", ""),
                                                                                      ("ParentsSeniorCitizen", "HlthInsPremParentsSrCtzn", "Sec80DParentsSrCtznHIDtls", "PrevHlthChckUpParentsSrCtzn", "MedicalExpParentsSrCtzn")))):
        amount = min(cap, sum(part.values()))
        out[flag] = none if not amount else "Y" if senior else "N"
        if not amount:
            continue
        head, premium, policies, checkup, medical = names[bool(senior)]
        whose = "yourself and family" if part is own else "parents"
        out |= {head: amount, premium: part["premium"] or None, checkup: part["checkup"] or None}
        if medical:
            out[medical] = part["medical"] or None
        if part["premium"]:
            rows = n.rows(f"claim.80d.{head}", f"Health insurance for {whose}", part["premium"], GROUP)
            out[policies] = {"Sch80DInsDtls": [{"InsurerName": n.ask(f"{key}.insurer", f"Health insurance for {whose}: insurer", f"{at}.{policies}.Sch80DInsDtls.InsurerName", group=GROUP),
                                                "PolicyNo": n.ask(f"{key}.policy", f"Health insurance for {whose}: policy number", f"{at}.{policies}.Sch80DInsDtls.PolicyNo", group=GROUP), "HealthInsAmt": sum_}
                                               for key, sum_ in rows], "TotalPayments": part["premium"]}
    return out


def _donee(n: Needs, key: str, label: str, at: str, name: str) -> dict:
    def ask(field: str, text: str, place: str):
        return n.ask(f"{key}.{field}", f"{label}: {text}", f"{at}.{place}", group=GROUP)
    return {name: ask("name", "name of who got it", name), "DoneePAN": ask("pan", "their PAN", "DoneePAN"),
            "AddressDetail": {"AddrDetail": ask("address", "their address", "AddressDetail.AddrDetail"), "CityOrTownOrDistrict": ask("city", "city or district", "AddressDetail.CityOrTownOrDistrict"),
                              "StateCode": ask("state", "state", "AddressDetail.StateCode"), "PinCode": ask("pin", "PIN code", "AddressDetail.PinCode")}}


def _paid(n: Needs, key: str, label: str, at: str) -> dict:
    return {"TransactionRefNum": n.ask(f"{key}.reference", f"{label}: UPI, cheque or transfer number", f"{at}.TransactionRefNum", group=GROUP), "IFSCCode": n.ask(f"{key}.ifsc", f"{label}: IFSC of the bank it was paid from", f"{at}.IFSCCode", group=GROUP)}


def _donations(n: Needs, d, total: int) -> dict:
    """Donations in cash up to Rs 2,000 also count, but the case does not say which were in cash: all are taken as paid through a bank."""
    out, left = {}, total - d.donations_80g_100_no_limit - pct(d.donations_80g_50_no_limit, 50)
    given = eligible = 0
    for name, place, sums, eligibles, percent, limited in DONATIONS:
        if not (amount := getattr(d, name)):
            continue
        counts = pct(amount, percent)
        if limited:
            counts = min(counts, max(0, left))
            left -= counts
        at, rows, rest = f"Schedule80G.{place}.DoneeWithPan", [], counts
        parts = n.rows(f"claim.80g.{name}", "Donation (80G)", amount, GROUP)
        for i, (key, part) in enumerate(parts):
            own = rest if i == len(parts) - 1 else min(rest, counts * (part or 0) // amount)
            rest -= own
            label = f"Donation of Rs {part or amount} (80G)"
            rows.append({**_donee(n, key, label, at, "DoneeWithPanName"), **_paid(n, key, label, at), "DonationAmtCash": 0, "DonationAmtOtherMode": part, "DonationAmt": part, "EligibleDonationAmt": own})
        out[place] = {"DoneeWithPan": rows, f"{sums}Cash": 0, f"{sums}OtherMode": amount, sums: amount, eligibles: counts}
        given, eligible = given + amount, eligible + counts
    return {**out, "TotalDonationsUs80GCash": 0, "TotalDonationsUs80GOtherMode": given, "TotalDonationsUs80G": given, "TotalEligibleDonationsUs80G": eligible}


def _research(n: Needs, total: int) -> dict:
    at, label = "Schedule80GGA.DonationDtlsSciRsrchRuralDev", "Donation for research or rural development (80GGA)"
    return {"DonationDtlsSciRsrchRuralDev": [{"RelevantClauseUndrDedClaimed": n.ask(f"{key}.clause", f"{label}: which kind?", f"{at}.RelevantClauseUndrDedClaimed", group=GROUP), **_donee(n, key, label, at, "NameOfDonee"),
                                              "DonationAmtCash": 0, "DonationAmtOtherMode": part, "DonationAmt": part, "EligibleDonationAmt": part} for key, part in n.rows("claim.80gga", label, total, GROUP)],
            "TotalDonationAmtCash80GGA": 0, "TotalDonationAmtOtherMode80GGA": total, "TotalDonationsUs80GGA": total, "TotalEligibleDonationAmt80GGA": total}


def _parties(n: Needs, total: int, room: int) -> dict:
    at, label = "Schedule80GGC.Schedule80GGCDetails", "Political donation (80GGC)"
    rows = [{"DonationDate": n.ask(f"{key}.date", f"{label}: date", f"{at}.DonationDate", group=GROUP), "PoliticalPartyName": n.ask(f"{key}.name", f"{label}: name of the party", f"{at}.PoliticalPartyName", group=GROUP),
                                      "PoliticalPartyPAN": n.ask(f"{key}.pan", f"{label}: PAN of the party", f"{at}.PoliticalPartyPAN", group=GROUP), **_paid(n, key, label, at), "DonationAmtCash": 0, "DonationAmtOtherMode": part,
                                      "DonationAmt": part, "EligibleDonationAmt": min(part or 0, room)} for key, part in n.rows("claim.80ggc", label, total, GROUP)]
    return {"Schedule80GGCDetails": rows, "TotalDonationAmtCash80GGC": 0, "TotalDonationAmtOtherMode80GGC": total, "TotalDonationsUs80GGC": total, "TotalEligibleDonationAmt80GGC": min(room, sum(x["EligibleDonationAmt"] for x in rows))}


def _disability(n: Needs, name: str, given: str, amount: int) -> dict:
    at = f"Schedule{name}"
    out = {"NatureOfDisability": "2" if given == "severe" else "1", "TypeOfDisability": n.ask(f"claim.{name}.type", f"{name}: kind of disability", f"{at}.TypeOfDisability", group=GROUP), "DeductionAmount": amount,
           "Form10IAAckNum": n.ask(f"claim.{name}.form10ia", f"{name}: acknowledgement number of Form 10-IA, if filed", f"{at}.Form10IAAckNum", group=GROUP, optional=True),
           "UDIDNum": n.ask(f"claim.{name}.udid", f"{name}: disability card (UDID) number, if any", f"{at}.UDIDNum", group=GROUP, optional=True)}
    if name == "80DD":
        out |= {"DependentType": n.ask("claim.80DD.who", "80DD: who is it for?", f"{at}.DependentType", group=GROUP), "DependentPan": n.ask("claim.80DD.pan", "80DD: PAN of that person", f"{at}.DependentPan", group=GROUP)}
    return out
