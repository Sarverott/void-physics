# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""Questions put to the model. Each returns numbers, never a verdict."""

import random
from itertools import product
from math import log2
from statistics import median

from .chronicle import Chronicle
from .patterns import consensus, elementary
from .pillars import Carrier, Pattern
from .universe import Order, Universe


def orders(seed: int = 0) -> dict[str, Order]:
    """Three very different ways to pick the next event."""
    return {
        "first ready": lambda ready: ready[0],
        "last ready": lambda ready: ready[-1],
        "random": random.Random(seed).choice,
    }


def _start(size: int, seed: int) -> list[int]:
    source = random.Random(seed)
    return [source.randint(0, 1) for _ in range(size)]


def order_independence(
    pattern: Pattern, size: int = 40, moments: int = 40, seed: int = 1
) -> int:
    """How many different histories come out of three orders? 1 means no clock."""
    histories = {
        Chronicle(Universe(Carrier(size), pattern, _start(size, seed), seed))
        .run(moments, order)
        .history()
        for order in orders(seed).values()
    }
    return len(histories)


def front_speed(
    pattern: Pattern, moments: int = 40, seeds: int = 10
) -> tuple[float, float]:
    """Change one value and see how far left and right the difference gets.

    Returns places per moment, the largest seen over several random starts.
    """
    size = 2 * moments + 3
    middle = size // 2
    left = right = 0
    for seed in range(seeds):
        values = _start(size, seed)
        changed = values.copy()
        changed[middle] ^= 1
        first, second = (
            Chronicle(Universe(Carrier(size), pattern, v, seed)).run(
                moments, orders()["first ready"]
            )
            for v in (values, changed)
        )
        last = zip(first.layer(moments), second.layer(moments), strict=True)
        apart = [place - middle for place, (a, b) in enumerate(last) if a != b]
        if apart:
            left = max(left, -min(apart))
            right = max(right, max(apart))
    return left / moments, right / moments


def erased_bits(pattern: Pattern, size: int = 8, moments: int = 8) -> float:
    """How much of the past cannot be rebuilt from the present.

    Runs every possible start and counts the distinct states that remain.
    """
    ends = {
        Chronicle(Universe(Carrier(size), pattern, start))
        .run(moments, orders()["first ready"])
        .layer(moments)
        for start in product(pattern.alphabet, repeat=size)
    }
    return size * log2(len(pattern.alphabet)) - log2(len(ends))


def moments_to_rest(size: int, seeds: int = 15, limit: int = 20_000) -> float:
    """Median moment at which consensus is reached and force stays at 0."""
    found = []
    for seed in range(seeds):
        story = Chronicle(
            Universe(Carrier(size), consensus(), _start(size, seed), seed)
        )
        moment = 0
        while len(set(story.layer(moment))) > 1:
            moment += 1
            if moment > limit:
                raise RuntimeError(f"no consensus after {limit} moments")
            story.run(moment, orders()["first ready"])
        found.append(moment)
    return median(found)


def force_over_time(size: int = 32, seed: int = 3, moments: int = 200) -> list[int]:
    """Total quantum force at each moment of one consensus universe."""
    universe = Universe(Carrier(size), consensus(), _start(size, seed), seed)
    story = Chronicle(universe).run(moments, orders()["first ready"])
    return [story.force(moment) for moment in range(1, moments + 1)]


def report() -> str:
    lines = ["1. Does the order of computing change history? (histories from 3 orders)"]
    for pattern in (elementary(110), elementary(30), consensus()):
        lines.append(f"   {pattern.name:15} {order_independence(pattern)}")

    lines.append("2. How fast can a change travel? (places per moment, limit is 1)")
    for number in (30, 90, 110, 170):
        left, right = front_speed(elementary(number))
        lines.append(f"   elementary {number:<4} left {left:.2f}  right {right:.2f}")

    lines.append("3. Is the past erased? (bits lost out of 8 after 8 moments)")
    for number in (30, 90, 110, 150, 170):
        lines.append(f"   elementary {number:<4} {erased_bits(elementary(number)):.2f}")

    lines.append("4. Does quantum force run out? (consensus, median moment of rest)")
    for size in (8, 16, 32):
        lines.append(f"   {size:2} places       {moments_to_rest(size):g}")
    force = force_over_time()
    lines.append(f"   one run of 32, every 20th moment: {force[::20]}")
    return "\n".join(lines)
