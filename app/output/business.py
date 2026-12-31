"""How the profit of each business in ITR-3 goes from the books to the taxable figure."""

ADDED = (("depreciation_in_books", "Depreciation in the books, added back"),)
TAKEN_OFF = (("own_farm_produce_used", "Own farm produce used"), ("special_accounts_33AB_33ABA", "Deposits u/s 33AB and 33ABA"), ("capital_35AD", "Capital spending u/s 35AD"),
             ("depreciation", "Depreciation under the Act"), ("farm_income", "Part that is farm income"))
GROUPS = (("not_allowed", "Not allowed", 1), ("added_income", "Added income", 1), ("also_allowed", "Also allowed", -1))


def profit_rows(b: dict) -> list[tuple[str, int]]:
    """(words, amount) of one business. They add up to its profit."""
    rows = [("Profit in the books", b["profit_in_books"]), ("Income taxed under other heads or exempt", b["taxed_elsewhere_or_exempt"])]
    rows += [(words, b[k]) for k, words in ADDED]
    rows += [(f"{words}: {name.replace('_', ' ')}", sign * amount) for k, words, sign in GROUPS for name, amount in b[k].items()]
    rows += [(words, -b[k]) for k, words in TAKEN_OFF]
    if (rest := b["profit"] - sum(a for _, a in rows)):
        rows.append(("Part of the loss that is farm income", rest))
    return [(words, amount) for words, amount in rows if amount]
