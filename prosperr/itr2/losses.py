"""Set-off of losses, and what is carried forward: s.70, 71, 71B, 74, 74A and 80.

Income is held in pools, one for each way it is taxed. The Act lets the taxpayer choose which income a loss goes against, so
the set-off takes a `Plan`: the order in which pools are used. set_off_order.py tries the plans and keeps the lowest tax."""
from collections.abc import Iterable, Iterator
from datetime import date
from fractions import Fraction
from itertools import permutations
from typing import Literal, NamedTuple

from ..common import RULES, in_words, year_number
from .business_losses import BUSINESS_POOLS, POOLS, BusinessLosses, set_off_depreciation, set_off_specified, set_off_this_year
from .loss_models import EarlierLoss

SLAB_POOLS = POOLS  # taxed together at slab rates; ITR-2 has only other_heads, with salary in it, and short_term_slab
PROTECTED = "presumptive"  # s.58(4) of the new Act: no loss can be set against it
BARRED_IN_NEW_REGIME = {"house_property": "from_own_use_interest", "business": "business_from_deductions_barred_in_new_regime"}  # parts of earlier losses
MOST_TO_REORDER = 5  # flat-rate pools tried in every order; any more keep the order of their rates
Plan = list[tuple[str, int | None]]  # (pool or "slab", most to use there)
# Which loss gives way when two could use the same income: usually short-term losses are used after long-term ones, and a house loss
# goes wherever the plan says. `house_off_112a` keeps the house loss away from gains u/s 112A while there is other income.
Turns = Literal["usual", "short_term_first", "house_off_112a"]


class Result(NamedTuple):
    pools: dict[str, int]  # income left in each pool
    house: int  # positive house property income left
    set_off: dict[str, int]  # by kind of loss
    against: dict[str, dict[str, int]]  # for each kind of loss, the pools it was set against (Schedules CG, CYLA and BFLA)
    carried_forward: dict[str, int]
    by_year: dict[str, dict[str, int]]  # earlier years' losses still carried forward


def _is_gain(pool: str, kind: str) -> bool:
    return pool.startswith("long_term") or kind == "any" and pool.startswith("short_term")


class _SetOff:
    def __init__(self, pools: dict[str, int], plan: Plan):
        self.pools = {name: max(0, amount) for name, amount in pools.items()}
        self.plan = [list(step) for step in plan]
        self.against: dict[str, dict[str, int]] = {}
        self.kept: dict[str, int] = {}  # of each slab pool, what losses use only once the other slab pools are empty

    def _take(self, kind: str, pool: str, amount: int) -> None:
        self.pools[pool] -= amount
        taken = self.against.setdefault(kind, {})
        taken[pool] = taken.get(pool, 0) + amount

    def use(self, kind: str, loss: int, allowed) -> int:
        """Set `loss` against the pools allowed for it, in the order of the plan. Returns what is left of the loss."""
        for step in self.plan:
            name, room = step
            pools = [(pool, self.kept) for pool in SLAB_POOLS if self.kept] + [(pool, {}) for pool in SLAB_POOLS] if name == "slab" else [(name, {})]
            for pool, kept in pools:
                if loss and pool != PROTECTED and self.pools.get(pool, 0) > kept.get(pool, 0) and allowed(pool):
                    used = min(loss, self.pools[pool] - kept.get(pool, 0), loss if room is None else room)
                    if used:
                        self._take(kind, pool, used)
                    loss -= used
                    if room is not None:
                        step[1] = room = room - used
        return loss

    def use_in(self, pools: tuple[str, ...], kind: str, loss: int) -> int:
        """Within the business head, where the taxpayer has no choice to plan: the pools in their order. Returns what is left of the loss."""
        for pool, kept in [*((pool, self.kept) for pool in pools), *((pool, {}) for pool in pools)]:
            if (used := min(loss, self.pools.get(pool, 0) - kept.get(pool, 0))) > 0:
                self._take(kind, pool, used)
                loss -= used
        return loss

    def use_same_head(self, kind: str, loss: int, room: int) -> int:
        """For house and race horse losses of earlier years: only against `room`, the same income of this year."""
        used = min(loss, room, self.pools["other_heads"])
        if used:
            self._take(kind, "other_heads", used)
        return loss - used


def plans(rates: dict[str, Fraction], slab_steps: list[int], first_from_112a: Iterable[int] = ()) -> Iterator[Plan]:
    """Every order of the flat-rate pools in `rates`, with slab income placed anywhere among them, or first used only up to an
    amount in `slab_steps` (what brings it down to the next slab limit). `first_from_112a` has amounts to use first on the
    gain u/s 112A, such as what brings it down to its tax-free part."""
    pools = sorted(rates, key=lambda p: -rates[p])
    last = [(p, None) for p in pools[MOST_TO_REORDER:]]
    for order in permutations(pools[:MOST_TO_REORDER]):
        flat = [(p, None) for p in order]
        for i in range(len(flat) + 1):
            plan = [*flat[:i], ("slab", None), *flat[i:], *last]
            yield plan
            for amount in first_from_112a:
                yield [("long_term_112A", amount), *plan]
        for amount in slab_steps:
            yield [("slab", amount), *flat, ("slab", None), *last]


def in_time(earlier: EarlierLoss, kind: str) -> bool:
    age = year_number() - int(earlier.assessment_year[:4])
    return age <= RULES["losses"]["years_forward"][kind]


def _usable(earlier: list[EarlierLoss], kind: str, regime: str) -> int:
    return sum(getattr(x, kind, 0) - (getattr(x, BARRED_IN_NEW_REGIME.get(kind, ""), 0) if regime == "new" else 0)
               for x in earlier if in_time(x, kind) and (x.return_filed_on_time or kind == "house_property"))


def _kept_for_earlier_losses(earlier: list[EarlierLoss], regime: str, house: int, horses: int, sources: int, business: BusinessLosses | None) -> dict[str, int]:
    """Slab income that only certain losses of earlier years can use, or that has another advantage. All slab income is taxed alike, so this year's losses go against the rest of it first."""
    kept = {"other_heads": min(house, _usable(earlier, "house_property", regime)) + min(horses, _usable(earlier, "race_horses", regime)) + sources,
            "short_term_slab": _usable(earlier, "short_term", regime)}
    if business:
        kept |= {"business": _usable(earlier, "business", regime), "speculation": _usable(earlier, "speculation", regime),
                 "specified": sum(x.amount for x in business.specified if x.return_filed_on_time)}
    return kept if any(kept.values()) else {}


def _use_earlier(losses: list[EarlierLoss], kind: str, regime: str, against, warnings: list) -> tuple[int, dict]:
    """Oldest year first. `against(loss)` gives what is left of a loss after set-off. Returns (set off, left by year)."""
    set_off, left = 0, {}
    for earlier in sorted(losses, key=lambda x: x.assessment_year):
        amount = getattr(earlier, kind)
        if regime == "new" and (barred := getattr(earlier, BARRED_IN_NEW_REGIME.get(kind, ""), 0)):  # s.115BAC(2)(ii)(a) and (3)
            amount -= barred
            source = "house loss from own-use home loan interest" if kind == "house_property" else "business loss from deductions the new regime does not allow"
            warnings.append(f"AY {earlier.assessment_year}: {source} is lost in the new regime")
        if amount and not in_time(earlier, kind):
            warnings.append(f"AY {earlier.assessment_year}: {kind.replace('_', ' ')} loss is too old to use")
        elif amount and kind != "house_property" and not earlier.return_filed_on_time:
            warnings.append(f"AY {earlier.assessment_year}: {kind.replace('_', ' ')} loss cannot be used, as that return was filed late (s.80)")
        elif amount:
            rest = against(amount)
            set_off += amount - rest
            # The last year of a loss is the one eight (or four) assessment years on.
            age = year_number() - int(earlier.assessment_year[:4])
            if rest and age < RULES["losses"]["years_forward"][kind]:
                left[earlier.assessment_year] = rest
    return set_off, left


def _against_business(state: _SetOff, amount: int, barred: bool) -> int:
    """s.72(1): against the profit of any business. Not in a year of income u/s 44BB or 44BBD (s.44BB(4), 44BBD(3))."""
    return amount if barred else state.use_in(BUSINESS_POOLS, "earlier_business_loss", amount)


def set_off_losses(house: int, other: int, other_loss: int, race_horses: int, gains: dict[str, int], earlier: list[EarlierLoss], regime: str,
                   plan: Plan, warnings: list, filed_late: bool, turns: Turns = "usual",
                   winnings: dict[str, int] | None = None, sources_to_keep: int = 0, business: BusinessLosses | None = None, due: date | None = None) -> Result:
    """`house`, `race_horses` and `gains` can be losses. `winnings` can take the losses of s.71 only. `other` is income of the remaining heads at slab rates, and
    `other_loss` a loss under other sources. `sources_to_keep`: income under
    other sources to spare if possible: dividend, for its limited surcharge, and interest, for 80TTA or 80TTB. With `business` (ITR-3), salary is in it and not in `other`. s.70 and 74 do not say whether short-term or long-term losses go first."""
    horse_profit = max(0, race_horses)
    pools = {**gains, **(winnings or {}), "other_heads": max(0, house) + other + horse_profit}
    if business:
        pools |= business.pools()
    state = _SetOff(pools, plan)
    state.kept = _kept_for_earlier_losses(earlier, regime, max(0, house), horse_profit, sources_to_keep, business)
    used, carried, by_year = {}, {}, {}

    # Within capital gains (s.70): long-term losses first unless told otherwise, as they have fewer places to go.
    kinds = [("long_term", "long"), ("short_term", "any")]
    for kind, reach in reversed(kinds) if turns == "short_term_first" else kinds:
        loss = -sum(min(0, amount) for name, amount in gains.items() if name.startswith(kind))
        rest = state.use(f"{kind}_loss", loss, lambda pool, reach=reach: _is_gain(pool, reach))
        used[f"{kind}_loss"], carried[kind] = loss - rest, rest

    # Against other heads (s.71). VR 267: a loss from other sources goes against race horse profit first, which is slab income too.
    rest = state.use("other_sources_loss", other_loss, lambda pool: True)
    used["other_sources_loss"] = other_loss - rest
    if rest:
        warnings.append(f"Loss of Rs {rest} under other sources cannot be carried forward")
    loss = max(0, -house)
    if loss and regime == "new":
        # s.115BAC(2)(ii)(b) and (3): no set-off, and the loss is treated as used up. ITR-2 VR 264, 265.
        warnings.append(f"House property loss of Rs {loss} cannot be set off or carried forward in the new regime")
        loss = 0
    allowed = min(loss, RULES["house_property"]["loss_setoff_cap"])  # s.71(3A)
    rest = state.use("house_property_loss", allowed, lambda pool: turns != "house_off_112a" or pool != "long_term_112A")
    used["house_property_loss"] = allowed - state.use("house_property_loss", rest, lambda pool: True)
    carried["house_property"] = loss - used["house_property_loss"]
    carried["race_horses"] = max(0, -race_horses)
    if business:
        set_off_this_year(business, state, used, carried)

    # Losses of earlier years (s.71B, 74, 74A).
    state.kept = {}
    house_left = min(max(0, house), state.pools["other_heads"])
    horses_left = min(max(0, horse_profit - other_loss), state.pools["other_heads"])

    def against_house(amount: int) -> int:
        nonlocal house_left
        rest = state.use_same_head("earlier_house_property_loss", amount, house_left)
        house_left -= amount - rest
        return rest

    def against_horses(amount: int) -> int:
        nonlocal horses_left
        rest = state.use_same_head("earlier_race_horses_loss", amount, horses_left)
        horses_left -= amount - rest
        return rest
    against = [("house_property", against_house), ("race_horses", against_horses),
               ("long_term", lambda amount: state.use("earlier_long_term_loss", amount, lambda pool: _is_gain(pool, "long"))),
               ("short_term", lambda amount: state.use("earlier_short_term_loss", amount, lambda pool: _is_gain(pool, "any")))]
    if turns == "short_term_first":
        against[2:] = reversed(against[2:])
    if business:
        against.append(("speculation", lambda amount: state.use_in(("speculation",), "earlier_speculation_loss", amount)))
    for kind, use in against:
        used[f"earlier_{kind}_loss"], by_year[kind] = _use_earlier(earlier, kind, regime, use, warnings)
    if business:
        set_off_specified(business, regime, state, used, by_year, warnings)
        used["earlier_business_loss"], by_year["business"] = _use_earlier(
            earlier, "business", regime, lambda amount: _against_business(state, amount, business.income.no_earlier_losses), warnings)
        set_off_depreciation(business, regime, state, used, by_year, warnings)

    if filed_late:  # s.80 with s.139(3). Unabsorbed depreciation and a house loss are not in it
        for kind in ("short_term", "long_term", "race_horses", "business", "speculation", "specified"):
            if carried.get(kind):
                warnings.append(f"This year's {kind.replace('_', ' ')} loss of Rs {carried[kind]} cannot be carried forward, as the "
                                f"return is after {in_words(due or RULES['due_date'])} (s.80)")
                carried[kind] = 0
    return Result(state.pools, house_left, used, state.against, carried, {k: v for k, v in by_year.items() if v})
