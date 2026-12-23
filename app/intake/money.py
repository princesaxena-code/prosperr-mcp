def rupees(n: int) -> str:
    """1234567 gives ₹12,34,567."""
    s, out = str(abs(n)), ""
    s, out = s[:-3], s[-3:]
    while s:
        s, out = s[:-2], f"{s[-2:]},{out}"
    return f"{'-' if n < 0 else ''}₹{out}"
