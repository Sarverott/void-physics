# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""The parts of a universe that are given before anything happens.

In the 2022 notation: `Carrier` is C, `Pattern.alphabet` is bV and
`Pattern.rule` is bF.
"""

from collections.abc import Callable
from dataclasses import dataclass

Value = int


@dataclass(frozen=True)
class Carrier:
    """One closed ring of places. A place touches others up to `reach` away."""

    size: int
    reach: int = 1

    def __post_init__(self) -> None:
        if self.reach < 1:
            raise ValueError("reach must be at least 1")
        if self.size <= 2 * self.reach:
            raise ValueError("carrier is too small for its reach")

    def around(self, place: int) -> tuple[int, ...]:
        """The places seen from `place`, left to right, itself included."""
        return tuple(
            (place + offset) % self.size
            for offset in range(-self.reach, self.reach + 1)
        )


@dataclass(frozen=True)
class Pattern:
    """A relation between values: what may follow from the values that are seen.

    `rule` returns every possible outcome. One outcome means the event is
    determined, several mean it still has to be settled.
    """

    name: str
    alphabet: tuple[Value, ...]
    rule: Callable[[tuple[Value, ...]], tuple[Value, ...]]

    def possibilities(self, seen: tuple[Value, ...]) -> tuple[Value, ...]:
        found = self.rule(seen)
        if not found:
            raise ValueError(f"{self.name}: no possible outcome for {seen}")
        if not set(found) <= set(self.alphabet):
            raise ValueError(f"{self.name}: {found} leaves the alphabet")
        return found
