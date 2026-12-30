"""Who files, how, and to which bank account a refund goes. The same in both forms, but for the names of a few places."""
from datetime import date

from prosperr.common import RULES, to_date
from prosperr.tax import age_during_year, slabs_for

from ..config import setting
from .needs import Needs
from .portal import Portal

GROUP, BANK, SIGN = "About the person", "Bank accounts", "Declaration"
SOFTWARE = "SOFTWARE_ID"


def creation(n: Needs, at: str = "CreationInfo") -> dict:
    """The department gives each maker of return software an ID, and refuses files without a real one."""
    software = setting(SOFTWARE)
    if n.form.place(f"{at}.SWCreatedBy").pattern and not (len(software) == 10 and software[:2] == "SW" and software[2:].isdigit()):
        n.case.append(f"The department's software ID is not set. Prosperr gets it by registering as a software provider on the e-filing portal; then add {SOFTWARE}=SW and its 8 digits to data/settings.env")
        software = None
    return {"SWVersionNo": "1.0", "SWCreatedBy": software, "JSONCreatedBy": software, "JSONCreationDate": date.today().isoformat(), "IntermediaryCity": "Delhi", "Digest": "-"}


def personal(n: Needs, p: Portal, at: str, inputs: dict, last: dict) -> dict:
    """`last` is what the form adds of its own: the employer's kind in ITR-1, the status in ITR-2."""
    who, name = p.person, p.person.get("assesseeName") or {}

    def ask(key: str, label: str, place: str, have=None, **more):
        return n.ask(f"person.{key}", label, f"{at}.{place}", have, group=GROUP, **more)
    same = ask("same_address", "Is the second address the same as the main one?", "SecondaryAdd")
    return {
        "AssesseeName": {"FirstName": ask("first_name", "First name", "AssesseeName.FirstName", name.get("firstName"), optional=True), "MiddleName": ask("middle_name", "Middle name", "AssesseeName.MiddleName", name.get("middleName"), optional=True), "SurNameOrOrgName": ask("surname", "Surname, as on the PAN card", "AssesseeName.SurNameOrOrgName", name.get("surNameOrOrgName"))},
        "PAN": ask("pan", "PAN", "PAN", who.get("pan")),
        "Address": {**_address(ask, "", "Address", p.address), **_contact(ask, p.address)},
        "SecondaryAdd": same, "AlternateAddress": _address(ask, "second_", "AlternateAddress", {}) if same == "N" else None,
        "DOB": inputs["date_of_birth"], "AadhaarCardNo": ask("aadhaar", "Aadhaar number", "AadhaarCardNo", who.get("aadhaarCardNo"), optional=True), **last}


def _address(ask, prefix: str, at: str, have: dict) -> dict:
    where = "Second address" if prefix else "Address"

    def line(key: str, label: str, place: str, name: str, **more):
        return ask(prefix + key, f"{where}: {label}", f"{at}.{place}", have.get(name) or None, **more)
    return {"ResidenceNo": line("house", "flat or house number", "ResidenceNo", "residenceNo"), "ResidenceName": line("building", "name of the building", "ResidenceName", "residenceName", optional=True), "RoadOrStreet": line("road", "road or street", "RoadOrStreet", "roadOrStreet", optional=True),
            "LocalityOrArea": line("area", "area", "LocalityOrArea", "localityOrArea"), "CityOrTownOrDistrict": line("city", "city or district", "CityOrTownOrDistrict", "cityOrTownOrDistrict"),
            "StateCode": line("state", "state", "StateCode", "stateCode"), "CountryCode": line("country", "country", "CountryCode", "countryCode"), "PinCode": line("pin", "PIN code", "PinCode", "pinCode")}


def _contact(ask, have: dict) -> dict:
    return {"CountryCodeMobile": ask("mobile_code", "Mobile: country code", "Address.CountryCodeMobile", have.get("countryCodeMobile")), "MobileNo": ask("mobile", "Mobile number", "Address.MobileNo", have.get("mobileNo")),
            "EmailAddress": ask("email", "Email", "Address.EmailAddress", have.get("emailAddress"))}


def filing(n: Needs, inputs: dict, regime: str, income: int) -> dict:
    """Only a first return is made here: on time, u/s 139(1), or late, u/s 139(4)."""
    must = "N"
    if income <= slabs_for(regime, age_during_year(to_date(inputs["date_of_birth"])))[0][0]:
        must = n.ask("person.must_file", "Income is below the taxable limit. Must a return be filed anyway, for large deposits, foreign travel or electricity bills (seventh proviso to s.139(1))?", group=GROUP, choices={"N": "No", "Y": "Yes"})
        if must == "Y":
            n.cannot.append("A return that is due only because of large deposits, foreign travel or electricity bills")
    late = to_date(str(inputs["filing_date"])) > to_date(RULES["due_date"])
    return {"ReturnFileSec": 12 if late else 11, "OptOutNewTaxRegime": "Y" if regime == "old" else "N", "SeventhProvisio139": must, "AsseseeRepFlg": "N", "ItrFilingDueDate": RULES["due_date"]}


def refund(n: Needs, p: Portal, at: str, due: int, flag: dict) -> dict:
    """`flag` is ITR-2's extra mark that there is an account in India."""
    banks, out = p.banks, []
    for i in range(len(banks) or n.count("bank.count", "Bank accounts held in India: how many?", BANK, 1, 1)):
        have = banks[i] if banks else {}

        def ask(key: str, label: str, place: str, value=None, i=i):
            return n.ask(f"bank.{i}.{key}", f"Account {i + 1}: {label}", f"{at}.BankAccountDtls.AddtnlBankDetails.{place}", value, group=BANK)
        out.append({"IFSCCode": ask("ifsc", "IFSC", "IFSCCode", have.get("ifsccode")), "BankName": ask("name", "bank", "BankName", have.get("bankName")),
                    "BankAccountNo": ask("number", "account number", "BankAccountNo", have.get("bankAccountNo")), "AccountType": ask("type", "kind of account", "AccountType", have.get("AccountType")),
                    "UseForRefund": have.get("useForRefund") or ask("refund", "pay the refund here?", "UseForRefund")})
    if out and all(b["UseForRefund"] == "false" for b in out):
        n.case.append("No bank account is marked to receive a refund. Mark one on the portal, under My Bank Accounts, and take a fresh prefilled file")
    return {"RefundDue": due, "BankAccountDtls": {**flag, "AddtnlBankDetails": out}}


def verification(n: Needs, p: Portal, pan: str | None) -> dict:
    who = p.person

    def ask(key: str, label: str, place: str, have=None, **more):
        return n.ask(f"sign.{key}", label, f"Verification.{place}", have, group=SIGN, **more)
    return {"Declaration": {"AssesseeVerName": ask("name", "Full name of the person signing", "Declaration.AssesseeVerName", who.get("assesseeVerName")),
                            "FatherName": ask("father", "Father's name", "Declaration.FatherName", p.father), "AssesseeVerPAN": pan},
            "Capacity": "S", "Place": ask("place", "Place of signing", "Place", hint=p.address.get("cityOrTownOrDistrict"))}
