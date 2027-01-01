# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""The inside view: a universe with no clock and no history."""

import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from .pillars import Carrier, Pattern, Value

Order = Callable[[list[int]], int]


@dataclass(frozen=True)
class Resolution:
    """What one event did, as seen at the moment it closed."""

    place: int
    inputs: tuple[Value, ...]
    possibilities: tuple[Value, ...]
    outcome: Value


class Universe:
    """Places settle one at a time, in any order.

    Each place keeps only its value, the value before it, and a phase that
    cycles through 0, 1, 2. The phase tells a place whether a neighbour is one
    event ahead or behind. Nothing here counts time, and older values are gone.
    """

    def __init__(
        self,
        carrier: Carrier,
        pattern: Pattern,
        values: Sequence[Value],
        seed: int = 0,
    ) -> None:
        if len(values) != carrier.size:
            raise ValueError("every place needs exactly one starting value")
        if not set(values) <= set(pattern.alphabet):
            raise ValueError("a starting value is outside the alphabet")
        self.carrier = carrier
        self.pattern = pattern
        self.values = list(values)
        self._before = list(values)
        self._phase = [0] * carrier.size
        self._ready = set(range(carrier.size))
        # One source per place, so a choice cannot depend on the global order.
        self._choice = [random.Random(f"{seed}:{p}") for p in range(carrier.size)]

    def _lead(self, other: int, place: int) -> int:
        """0: level with `place`, 1: one event ahead, 2: one event behind."""
        return (self._phase[other] - self._phase[place]) % 3

    def _is_ready(self, place: int) -> bool:
        return all(self._lead(p, place) != 2 for p in self.carrier.around(place))

    def ready(self) -> list[int]:
        """Places whose neighbours are not behind, so an event can close there."""
        return sorted(self._ready)

    def resolve(self, place: int) -> Resolution:
        """Let one event run to its end at `place`."""
        if place not in self._ready:
            raise ValueError(f"place {place} must wait for a neighbour")
        around = self.carrier.around(place)
        inputs = tuple(
            self._before[p] if self._lead(p, place) == 1 else self.values[p]
            for p in around
        )
        possible = self.pattern.possibilities(inputs)
        outcome = (
            possible[0] if len(possible) == 1 else self._choice[place].choice(possible)
        )
        self._before[place] = self.values[place]
        self.values[place] = outcome
        self._phase[place] = (self._phase[place] + 1) % 3
        for p in around:
            if self._is_ready(p):
                self._ready.add(p)
            else:
                self._ready.discard(p)
        return Resolution(place, inputs, possible, outcome)


def proof_of_existence(
    carrier: Carrier | None,
    pattern: Pattern | None,
    values: Sequence[Value],
    events: Sequence[object],
) -> dict[str, bool]:
    """Sarverott's axiom as a checklist. A system exists if all four hold."""
    return {
        "values": len(values) > 0,
        "patterns": pattern is not None,
        "events": len(events) > 0,
        "carrier": carrier is not None,
    }
