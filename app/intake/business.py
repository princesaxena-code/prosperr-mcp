"""Business income has to be typed, as no document holds it. The engine cannot ask for it: without it, it says that this is the wrong form."""

FIELDS = {"ITR-4": ("presumptive.professions", "presumptive.businesses", "presumptive.goods_carriages"), "ITR-3": ("businesses", "presumptive", "firms")}
NONE_GIVEN = ("No presumptive income was given", "No business or professional income")
NOT_YET = "The business income is not entered yet"


def missing(form: str, answers: dict, inputs: dict, result: dict | None) -> dict | None:
    """The question to ask if the user spoke of a business but gave no figures for it."""
    if form not in FIELDS or result is None:
        return None
    if any(i.startswith(NONE_GIVEN) for i in result["issues"]):
        ask = "What did the business or profession earn?" if form == "ITR-3" else "What were the receipts of the business or profession?"
        why = {"ITR-4": "Fill in the one that applies: a profession (44ADA), a business (44AD) or goods vehicles (44AE). The profit is worked out from the receipts",
               "ITR-3": "Fill in what applies: the profit in the books of each business, F&O and intraday trading as businesses of their own; presumptive income; what came from a firm as a partner"}[form]
        return {"id": "business_income", "ask": ask, "why": why, "fields": list(FIELDS[form])}
    if form == "ITR-3" and answers.get("fno") and not inputs.get("businesses"):
        return {"id": "business_income", "ask": "What was the profit or loss from futures, options or intraday trading?",
                "why": "You said there was some. Enter F&O as kind business, and intraday trading as speculation", "fields": ["businesses"]}
    return None


def with_question(result: dict, ask: dict | None) -> dict:
    """The result as a draft that waits for the business income."""
    if not ask:
        return result
    issues = [NOT_YET if i.startswith(NONE_GIVEN) else i for i in result["issues"]]
    return {**result, "final": False, "issues": issues, "questions": [ask, *(q for q in result["questions"] if not q["id"].startswith("approve"))]}
