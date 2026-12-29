"""The questions for the income of 2026-27. Most are the same ones a year on, in the section numbers of the 2025 Act. `REWORDED` holds those that need more."""
import re

from prosperr.sections import cite
from prosperr.years import FIRST, FILES, RULES, current_year, in_year

from .base import OLD, ORDINARY, RESIDENT, Rule, years_on

NOT_YET = {"assets_schedule"}  # rests on the portal's validation rules, which are not out for this year
SAME_ID = "Sections of the 1961 Act in the choices are only code words: write them as given, without what stands in brackets after them."
REWORDED = {
    "itr1_income_limit": dict(question=f"{ORDINARY} Income is only interest and a long-term gain on listed shares under section 112A. Nothing else rules out Form ITR-1. Does the income limit of the form allow ITR-1? The Income-tax Rules decide this."),
    "revised_fee": dict(question=f"{ORDINARY} The first return was filed on 20 July 2026. What fee is due under section 234-I on a revised return for assessment year 2026-27? Say in `notes` if the words can be read in two ways."),
    "buyback": dict(question=f"{ORDINARY} A listed Indian company bought back its shares from the person on 1 August 2025. They were bought in 2020. The person is not a promoter of the company. How is it taxed?"),
    "savings": dict(question=f"{OLD} The person works for a private company and pays into approved savings and into the National Pension System (NPS). The person has no other deduction. How much is deductible in all for the three payments, under section 80C and the section on pension schemes?"),
    "nps_no_job": dict(question=f"{OLD} The person has only interest income, no salary and no business, and pays into the NPS. The person has no other deduction. How much is deductible under section 80CCD(1) alone, leaving out the extra amount under section 80CCD(1B)?"),
    "donations": dict(inputs={"gross_total_income": "gross total income, a multiple of 1,000", "full_no_limit": "donations deductible in full, outside the limit that is linked to gross total income", "half_no_limit": "donations deductible at half, outside that limit",
                              "full_with_limit": "donations deductible in full, but counted for that limit", "half_with_limit": "donations deductible at half and counted for that limit"}),
    "royalties": dict(question=f"{OLD} The person wrote a book of literature and holds a patent registered in India, and gets royalties on both that qualify in full under sections 80QQB and 80RRB. The flat rate for patent royalty is not opted for. Other income is Rs 5,00,000 of interest. "
                               "How much is deductible under the two sections together?"),
    "life_insurance": dict(question=f"{ORDINARY} A life insurance policy, not a unit linked one, matured in the year. It is not exempt under Schedule II. No premium was ever claimed as a deduction and there was no earlier payout. How much is taxed?"),
    "trust_repayments": dict(question=f"{ORDINARY} The person holds units of a business trust, bought when the trust issued them. The trust paid out sums that are not interest, dividend or rent and are not taxed in any other way. How much is income from other sources of this year?"),
    "hra": dict(question=f"{RESIDENT} The person lives in a rented home for the whole year and gets a house rent allowance for it from the employer. How much of the allowance is exempt? Try every city.",
                inputs={"city": "the city of the home: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad, Jaipur or Lucknow"}),
    "regime_deductions": dict(question=f"{RESIDENT} The person works for a private company, gets no house rent allowance and meets every condition of the section named. Is a deduction under it allowed? Give one case for each section in each regime. {SAME_ID}"),
    "who_can_claim": dict(question="Someone who opted out of section 115BAC(1A) (the old regime) has only interest from India and meets every condition of the provision named, other than those about who they are. Is the benefit open to them? Give a case for each benefit for a non-resident "
                                   f"and for a family, and a few for a resident. {SAME_ID}"),
    "home_loan": dict(question=f"{OLD} The person lives in a house bought with a bank loan; it was acquired in time. Interest is first deducted under section 24(b), as far as that section allows. How much is deductible under the other section named in `section`, on top of that? "
                               f"Every condition not mentioned is met. {SAME_ID}"),
}
CHOICES = {"section", "benefit"}  # inputs whose words the engine's side looks up
_WAS_NOW = re.compile(r"s\.(\w+) \(earlier (\w+(?:\(\w+\))?)\)")


def _a_year_on(text: str) -> str:
    """Moves the years of the question on: 2025-08-01, 1 August 2025, 2025-26. Older years are facts of the case and stay."""
    def later(m: re.Match) -> str:
        year = int(m[1])
        if year < 2025:
            return m[0]
        pair = m[2] and int(m[2]) == (year + 1) % 100 and not m[3]
        return f"{year + years_on()}" + (f"-{int(m[2]) + years_on():02d}" if pair else f"-{m[2]}{m[3] or ''}" if m[2] else "")
    text = text.replace("assessment year 2026-27", "tax year TAX_YEAR")
    text = re.sub(r"\b(20\d\d)(?:-(\d\d)(-\d\d)?)?\b", later, text)
    return text.replace("TAX_YEAR", current_year())


def _new_words(text: str, choice: bool = False) -> str:
    text = _a_year_on(cite(text)).replace("sub-section (2A)", "sub-section (4)")
    return _WAS_NOW.sub(r"\2 (now section \1)", text).replace("87A (total", "87A (now section 156; total").replace("s.156 (total income", "87A (now section 156; total income") if choice else text


def _our_source(text: str) -> str:
    """The place in the law we noted for this year, where the note is one of the rules file."""
    with in_year(FIRST):
        old = dict(RULES["sources"])
    for name in sorted(old, key=lambda n: -len(old[n])):
        if old[name] and old[name] in text:
            text = text.replace(old[name], f"\0{name}\0")
    text = cite(text)
    return re.sub("\0(.+?)\0", lambda m: RULES["sources"][m[1]], text)


def for_this_year(rules: list[Rule]) -> list[Rule]:
    """The questions for the year being checked. Those of 2025-26 are as written."""
    if current_year() == FIRST:
        return rules
    assert current_year() in FILES
    out = []
    for r in rules:
        if r.id in NOT_YET:
            continue
        new = REWORDED.get(r.id, {})
        r = r._replace(question=new.get("question", r.question), inputs=r.inputs | new.get("inputs", {}))
        out.append(r._replace(name=_new_words(r.name), question=_new_words(r.question), inputs={k: _new_words(v, k in CHOICES) for k, v in r.inputs.items()}, output=_new_words(r.output), ours=_our_source(r.ours)))
    return out
