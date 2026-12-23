"""The yes/no questions that decide the ITR form. Documents can hint at an answer but never give it: silence is not a no."""
from typing import NamedTuple


class Question(NamedTuple):
    id: str
    ask: str
    help: str = ""
    kind: str = "yesno"  # yesno, amount, date, choice
    choices: tuple[tuple[str, str], ...] = ()
    only_if: tuple[str, object] | None = None  # another question's id and answer


QUESTIONS = [
    Question("date_of_birth", "Date of birth?", "Age changes the tax slabs", "date"),
    Question("filing_date", "When was the return filed, or when will it be?", "For a filed return, use the date on its acknowledgement", "date"),
    Question("residence", "Where did you live in this and recent years?", "Resident means mostly in India, this year and before", "choice",
             (("resident", "India, as usual"), ("not_ordinarily_resident", "Came back recently (RNOR)"), ("non_resident", "Abroad (NRI)"))),
    Question("business", "Any business, freelance or professional income, or a share in a partnership firm?", "Includes consulting, tuition, commission and online sales"),
    Question("fno", "Any trading in futures and options, or intraday trading?", "The tax law treats both as business"),
    Question("presumptive", "Was the profit declared as a fixed share of the receipts, without keeping books?",
             "Say yes if ITR-4 was or will be filed. It means at least half of professional fees (44ADA), 6% or 8% of business sales (44AD), or a fixed sum per goods vehicle (44AE)", only_if=("business", True)),
    Question("sold", "Any shares, mutual funds, property, gold or bonds sold?", "From April 2025 to March 2026", "choice",
             (("none", "Nothing sold"), ("only_112a", "Only shares or equity funds held over a year, with no loss"), ("other", "Something else, or a loss"))),
    Question("gain_112a", "Total gain on those shares and equity funds?", "Up to ₹1,25,000 is tax free", "amount", only_if=("sold", "only_112a")),
    Question("crypto", "Any crypto or NFT sold or swapped?"),
    Question("foreign", "Any asset, bank account, employer shares or income abroad?", "Includes foreign stocks held through an app, and signing authority in an account"),
    Question("director", "Director of any company?"),
    Question("unlisted", "Held shares of a company that is not on the stock exchange?", "Includes startup shares and exercised ESOPs"),
    Question("many_houses", "Own more than two houses or flats?"),
    Question("losses", "Any loss brought forward from an earlier year, or a loss this year?", "Schedule CFL of last year's return shows it"),
    Question("farm", "Income from farming?", "Exempt, but above ₹5,000 it changes the form. Enter 0 if none", "amount"),
    Question("special", "Any lottery, betting, game show or online game winnings?"),
    Question("rare", "Any of these: income shared under the Goa civil code, a retirement account abroad, TDS on cash withdrawals, or start-up shares with tax put off?"),
]
BY_ID = {q.id: q for q in QUESTIONS}


def asked(answers: dict) -> list[Question]:
    """Those that apply, given the answers so far."""
    return [q for q in QUESTIONS if q.only_if is None or answers.get(q.only_if[0]) == q.only_if[1]]


def unanswered(answers: dict) -> list[str]:
    return [q.id for q in asked(answers) if q.id not in answers]
