"""Synthetic, unqualified survey lesson. Compare two waves of a binary item."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import ceil, floor, gcd

CHANGES = ("item", "unit", "sampling", "method", "population", "unknown")


@dataclass(frozen=True)
class Wave:
    """One binary item per eligible person. None denotes no reported yes count."""

    eligible: int
    answered: int
    yes: int | None

    def __post_init__(self):
        if type(self.eligible) is not int or not 1 <= self.eligible <= 1_000_000:
            raise ValueError("supply 1 to 1000000 eligible people")
        if type(self.answered) is not int or not 0 <= self.answered <= self.eligible:
            raise ValueError("answers must be a whole count within the eligible sample")
        if self.yes is not None:
            if self.answered == 0:
                raise ValueError("use na for the yes count when nobody answered")
            if type(self.yes) is not int or not 0 <= self.yes <= self.answered:
                raise ValueError("yes must be a whole count within the answers")

    @property
    def missing(self) -> int:
        return self.eligible - self.answered

    @property
    def observed(self) -> Fraction | None:
        return None if self.yes is None else Fraction(self.yes, self.answered)

    @property
    def bounds(self) -> tuple[Fraction, Fraction]:
        if self.yes is None:
            return Fraction(0), Fraction(1)
        return Fraction(self.yes, self.eligible), Fraction(self.yes + self.missing, self.eligible)


def possible_orders(a: Wave, b: Wave) -> tuple[str, ...]:
    """Return all attainable A to B relations across independent completions."""
    lo_a, hi_a = a.bounds
    lo_b, hi_b = b.bounds
    orders = []
    if lo_a < hi_b:
        orders.append("<")
    # A common fraction must fall on both grids of possible person counts.
    grid = gcd(a.eligible, b.eligible)
    if ceil(max(lo_a, lo_b) * grid) <= floor(min(hi_a, hi_b) * grid):
        orders.append("=")
    if hi_a > lo_b:
        orders.append(">")
    return tuple(orders)


def obstacles(start: int, days: int, changes: list[str]) -> list[str]:
    """Screen B against A's fixed seven days [7, 14)."""
    if type(start) is not int or abs(start) > 1_000_000:
        raise ValueError("supply an integer start day from -1000000 to 1000000")
    if type(days) is not int or not 1 <= days <= 1_000_000:
        raise ValueError("supply a duration of 1 to 1000000 whole days")
    if any(field not in CHANGES for field in changes):
        raise ValueError("unrecognized condition")
    reasons = list(dict.fromkeys(changes))
    if days != 7:
        reasons.append("duration")
    if start < 14 and start + days > 7:
        reasons.append("overlap")
    return reasons


def display(label, wave, start, days):
    if wave.observed is None:
        share = "no answers" if wave.answered == 0 else "yes count unavailable"
    else:
        share = f"{wave.observed} ({wave.yes} of {wave.answered})"
    lo, hi = wave.bounds
    print(f"{label} [{start}, {start + days}) | answered {wave.answered} of {wave.eligible}"
          f" | missing {wave.missing} | observed share = {share} | eligible bounds [{lo}, {hi}]")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    for key in ("a", "b"):
        parser.add_argument(key, nargs=3, metavar=key.upper(),
                            help="eligible, answered, yes (na if unavailable)")
    parser.add_argument("--start", type=int, default=14, help="first day of B")
    parser.add_argument("--days", type=int, default=7, help="duration of B")
    parser.add_argument("--changed", action="append", choices=CHANGES, default=[],
                        help="repeat for each mismatch, otherwise assume a match")

    def read(eligible, answered, yes):
        return Wave(int(eligible), int(answered), None if yes == "na" else int(yes))

    args = parser.parse_args(argv)
    try:
        a, b = read(*args.a), read(*args.b)
        reasons = obstacles(args.start, args.days, args.changed)
    except ValueError as exc:
        parser.error(str(exc))
    print("Synthetic, unqualified | binary item | one opportunity per eligible person")
    display("A", a, 7, 7)
    display("B", b, args.start, args.days)
    if reasons:
        print("Order withheld | " + ", ".join(reasons))
        return

    x, y = a.observed, b.observed
    relation = "unknown"
    if x is not None and y is not None:
        relation = "<" if x < y else ">" if x > y else "="
    print(f"Among answers | A vs B | {relation}")
    print("Possible with all answers | A vs B | " + " ".join(possible_orders(a, b)))


if __name__ == "__main__":
    main()
