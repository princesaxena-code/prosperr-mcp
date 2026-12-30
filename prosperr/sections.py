"""Messages name sections of the Income-tax Act, 1961. For a year under the 2025 Act they are put into its sections, rules and forms here,
in one place. Read from the headings and text of the 2025 Act and the 2026 Rules in reference/law/.

A message written only for the new Act says "s.69(2) of the new Act": that is left as it is."""
import re

from .years import RULES

SECTIONS = {
    "5A": "10", "6(1)": "6(2)", "6(1A)": "6(7)", "6(2)": "6(9)", "6(6)": "6(13)", "10": "11", "10(5)": "11", "10(10)": "19(1)", "10(10A)": "19(1)", "10(10AA)": "19(1)",
    "10(10B)": "19(1)", "10(10C)": "19(1)", "10(10D)": "11", "10(13A)": "11", "10(14)": "11", "10(32)": "11", "14": "13", "16": "19", "17": "16", "17(1)": "16", "17(2)": "17", "17(3)": "18",
    "22": "20", "23": "21", "23(4)": "21(7)", "24": "22", "24(a)": "22(1)(a)", "24(b)": "22(1)(b)", "25A": "23", "23(5)": "21(5)", "2(22)(e)": "2(40)(e)", "2(45)": "2",
    "45": "67", "45(2)": "67(6)", "45(3)": "67(9)", "45(4)": "67(10)", "9B": "8", "17(2)(vii)": "17(1)(h)", "17(2)(viia)": "17(1)(i)", "23(1)": "21(1)", "23(1)(c)": "21(2)", "10(23AAB)": "19(1)", "48": "72", "49": "73", "50AA": "76", "50B": "77", "50C": "78", "50CA": "79", "54": "82", "54B": "83", "54D": "84", "54G": "87", "54GA": "88", "54EC": "85", "54F": "86", "55": "90",
    "56": "92", "56(2)(x)": "92(2)(m)", "57": "93", "57(iia)": "93(1)(d)", "58": "94", "60": "96", "61": "97", "64": "99", "68": "102", "69D": "106", "70": "108", "71": "109", "74": "111", "80": "121",
    "80AC": "122(5)", "80B(5)": "122", "87A": "156", "89": "157", "89A": "158", "90": "159", "90A": "159", "90(4)": "159(8)", "91": "160",
    "80-IAC": "140", "94": "175", "111": "191", "111A": "196", "112": "197", "112A": "198", "115A": "207", "115AC": "209", "115ACA": "193", "115AD": "210", "115BB": "194(1)", "115BBA": "211",
    "115BBE": "195", "115BBF": "194(1)", "115BBG": "194(1)", "115BBH": "194(1)", "115BBJ": "194(1)", "115BAC": "202", "115E": "214", "115F": "215",
    "115UB": "224", "115JC": "206(2)", "115JD": "206(2)", "115JEE": "206(2)",
    "119(2)(b)": "239(3)(b)", "139": "263", "139(1)": "263(1)", "139(3)": "263(1)", "139(5)": "263(5)", "139(8A)": "263(6)", "139(9)": "263(7)", "140A": "266", "140B": "267",
    "142(1)": "268(1)", "143(1)": "270(1)", "144": "271", "148": "280", "148(2)": "280(3)", "148A": "281", "192A": "392", "194N": "393(3)", "194LB": "393(2)", "194LBA": "393(2)",
    "194LC": "393(2)", "194LD": "393(2)", "191(2)": "391(2)", "198": "396", "199": "390", "206C(4)": "390", "208": "404", "211": "408", "234A": "423", "234B": "424", "234C": "425", "234D": "426", "234E": "427",
    "10AA": "144", "10(2A)": "11", "14A": "14", "28": "26", "30": "28", "32": "33", "33AB": "48", "33ABA": "49", "35": "45", "35AD": "46", "35CCC": "47", "35D": "44", "35DDA": "52", "35E": "51", "36": "32",
    "36(1)(iii)": "32", "37": "34", "37(1)": "34", "38": "28", "38(2)": "28", "40": "35", "40(b)": "35(e)", "40(a)(ii)": "35", "40(a)(v)": "35", "40A": "36", "41": "38", "43(1)": "39", "43(5)": "2", "43B": "37", "43CA": "53",
    "44AA": "62", "44AB": "63", "44AD": "58", "44ADA": "58", "44AE": "58", "44B": "61", "44BB": "61", "44BBA": "61", "44BBC": "61", "44BBD": "61", "44C": "60", "44DA": "59",
    "67A": "309", "72": "112", "73": "113", "73A": "114", "80-IA": "138", "80-IAB": "139", "80-IB": "141", "80-IBA": "142", "80-IE": "143", "80JJA": "145", "80JJAA": "146", "80LA": "147", "86": "310", "92CE": "170", "92E": "172",
    "145A": "277", "176": "320", "271A": "441", "271B": "428(c)", "50": "74",
    "234F": "428", "234-I": "428(b)", "237": "431", "244A": "437", "288A": "516", "288B": "516"}
# People still know these by their old names, so both are shown.
DEDUCTIONS = {
    "80C": "123", "80CCC": "123", "80CCD(1)": "123", "80CCD(1B)": "124", "80CCD(2)": "124", "80CCH": "125", "80CCH(1)": "125", "80CCH(2)": "125", "80D": "126", "80DD": "127", "80DDB": "128", "80E": "129",
    "80EE": "130", "80EEA": "131", "80EEB": "132", "80G": "133", "80GG": "134", "80GGA": "135", "80GGC": "137", "80QQB": "151", "80RRB": "152", "80TTA": "153", "80TTB": "153", "80U": "154"}
PHRASES = {
    "Chapter VI-A (80C to 80U)": "Chapter VIII (s.123 to 154)", "Chapter VI-A": "Chapter VIII", "80CCD1B": "s.124 (earlier 80CCD(1B))", "80CCD1": "s.123 (earlier 80CCD(1))", "80CCD2": "s.124 (earlier 80CCD(2))",
    "Chapter XII-A": "s.212 to 217", "80C/80CCC/80CCD(1)": "s.123 (earlier 80C)", "s.68 to 69D": "s.102 to 106",
    "s.6(1), (2) and (6)": "s.6(2), (9) and (13)", "s.6(1) Explanation 1(b), 6(6)(c)": "s.6(5), 6(13)", "s.6(1A), 6(6)(d)": "s.6(7), 6(13)",
    "s.94(7) and (8)": "s.175", "(54, 54B, 54F)": "(s.82, 83, 86)", "(54 or 54B)": "(s.82 or 83)", "Form 64B, 64C or 64F": "the statement it gives", "s.48 first proviso": "s.72(6)", "s.139(8A), seventh proviso": "s.263(6)(e)", "s.17(1) salary + 17(2) perquisites + 17(3)": "salary u/s 16 + perquisites u/s 17 + profits in lieu u/s 18", "s.115BAC(1A)": "s.202(1)", "s.10(13A)": "Schedule III, item 11", "s.10(5)": "Schedule III",
    "234C may be overstated": "Interest u/s 425 may be overstated", "cash withdrawals (194N)": "cash withdrawals, s.393(3)", "after the assessment year": "after the year that follows the tax year",
    "CBDT Circular 11/2024": "CBDT Circular 11/2024, made under the earlier Act",
    "Form 16": "Form 130", "Form 26AS": "Form 168", "26AS": "Form 168", "Form 67": "Form 44", "Form 10-EE": "Form 40", "Form 10E": "Form 39", "Form 10CCD": "Form 36", "Form 10CCE": "Form 37", "Form 3CFA": "Form 65",
    "Form ITR-U": "Form ITR-UN", "ITR-U": "ITR-UN",
    "(44ADA)": "(s.58, earlier 44ADA)", "(44AD)": "(s.58, earlier 44AD)", "(44AE)": "(s.58, earlier 44AE)",
    "in Form 10-IEA": "in the return", "Form 10-IEA": "the return", "Form 3CA or 3CB with 3CD": "Form 26", "Form 3CEB": "Form 48", "Form 3CE": "Form 24", "Form 26A": "Form 149", "Form 29C": "Form 67", "Form 56F": "Form 33", "Form 10CCB": "Form 32",
    "Form 10DA": "Form 34", "Rules 7A, 7B and 8": "Rule 271", "Rule 7": "Rule 270", "Rule 6DD": "Rule 26", "Rule 8D": "Rule 14",
    "Rule 11UA": "Rule 57", "Rule 12(1)(a)": "Rule 164", "Rule 12AB": "Rule 163", "Rule 115A": "Rule 52", "Rule 119A": "Rule 269", "Rule 126": "Rule 8", "Rule 128(9)": "Rule 76(12)", "Rule 128": "Rule 76",
    "Rule 133": "Rule 135", "Rule 37BA(3A)": "Rule 203", "Rule 37BA": "Rule 203", "Rule 21AAA": "Rule 74"}

_ITEM = r"\d+(?:-I[A-E]{0,2}\b|[A-Z]*)(?:\(\w+\))*"
_NAMED = re.compile(
    r"(?P<vr> \((?:VR|CBDT) [\d, ]+\))"
    r"|(?P<kept>(?:s\.|u/s |[Ss]ections? )[^ ]+ of the new Act|special_section \w+)"
    rf"|(?P<phrase>{'|'.join(re.escape(p) for p in sorted(PHRASES, key=len, reverse=True))})(?!\w)"
    rf"|(?P<list>(?:\bs\.|\bu/s |\b[Ss]ections? ){_ITEM}(?:(?:, | and | or | to |, and |; ){_ITEM})*)(?![\w(])"
    rf"|\((?P<bracket>{'|'.join(re.escape(d) for d in sorted(DEDUCTIONS, key=len, reverse=True))})\)"
    r"|(?<![\w_.(])(?P<alone>(?:80[A-Z]+|5[04][A-Z]+|11[15][A-Z]+|1[49]\d[A-Z]+|23\d[A-F]|87A|89A)(?:\(\w+\))*)(?!\w|: (?:farm|NHAI|any|non-resident|resident|foreign portfolio))")


def _new(item: str) -> str:
    """The new number of a section, with its sub-section only where that was looked up."""
    known, start = SECTIONS | DEDUCTIONS, item
    while start not in known and "(" in start:
        start = start[:start.rindex("(")]
    return known.get(start, item)


def _replace(m: re.Match) -> str:
    if m["vr"]:  # numbers of the portal's checks for the earlier forms
        return ""
    if m["kept"]:
        return m[0]
    if m["phrase"]:
        return PHRASES[m["phrase"]]
    if m["bracket"]:
        return f"(s.{DEDUCTIONS[m['bracket']]}, earlier {m['bracket']})"
    if m["list"]:
        out = re.sub(_ITEM, lambda x: _new(x[0]), m["list"])
        return re.sub(r"([\w()-]+)(?:(?:, | and | or |; |, and )\1(?![\w(]))+", r"\1", out)  # several old sections can be one new one
    old = m["alone"]
    return f"s.{DEDUCTIONS[old]} (earlier {old})" if old in DEDUCTIONS else f"s.{_new(old)}"


def cite(text: str) -> str:
    """`text` with the section, rule and form numbers of the Act that governs the current year."""
    return _NAMED.sub(_replace, text) if "tax_year" in RULES["official_name"] else text


def in_words_of_the_act(x):
    """Every message in a result. Names of fields and choices have no spaces, and stay as they are."""
    if isinstance(x, dict):
        return {k: in_words_of_the_act(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [in_words_of_the_act(v) for v in x]
    return cite(x) if isinstance(x, str) and " " in x else x
