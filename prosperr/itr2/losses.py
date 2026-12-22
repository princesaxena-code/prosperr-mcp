"""Set-off of losses, and what is carried forward."""
from ..common import RULES


def house_loss(house: int, other_income: int, regime: str, warnings: list) -> tuple[int, int]:
    """(set off this year, carried forward) for a loss under house property. Up to Rs 2 lakh goes against other heads
    (s.71(3A)) and the rest is carried forward for eight years (s.71B)."""
    loss = max(0, -house)
    if loss and regime == "new":
        # s.115BAC(2)(ii)(b) and (3): no set-off, and the loss is treated as used up. ITR-2 VR 264, 265.
        warnings.append(f"House property loss of Rs {loss} cannot be set off or carried forward in the new regime")
        return 0, 0
    set_off = min(loss, RULES["house_property"]["loss_setoff_cap"], other_income)
    return set_off, loss - set_off
