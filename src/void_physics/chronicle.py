# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""The outside view: an observer who writes down what the universe forgets."""

from dataclasses import dataclass

from .pillars import Value
from .universe import Order, Resolution, Universe


@dataclass(frozen=True)
class Event:
    place: int
    inputs: tuple[Value, ...]
    possibilities: tuple[Value, ...]
    outcome: Value
    causes: tuple[int, ...]
    moment: int

    @property
    def force(self) -> int:
        """Quantum force while open: possible outcomes minus the one obtained.

        Once the event closes only one outcome is left, so the force is 0.
        """
        return len(self.possibilities) - 1


class Chronicle:
    """Records events and works out their chronology from causes alone."""

    def __init__(self, universe: Universe) -> None:
        self.universe = universe
        self.start = tuple(universe.values)
        self.events: list[Event] = []
        self._at: list[list[int]] = [[] for _ in self.start]

    def _write(self, done: Resolution) -> None:
        steps = len(self._at[done.place])
        causes = tuple(
            self._at[p][steps - 1]
            for p in self.universe.carrier.around(done.place)
            if steps
        )
        moment = 1 + max((self.events[c].moment for c in causes), default=0)
        self._at[done.place].append(len(self.events))
        self.events.append(
            Event(
                done.place,
                done.inputs,
                done.possibilities,
                done.outcome,
                causes,
                moment,
            )
        )

    def run(self, moments: int, order: Order) -> "Chronicle":
        """Continue until every place has reached `moments`.

        `order` picks which ready place goes next. Places already there wait.
        """
        while True:
            waiting = [p for p in self.universe.ready() if len(self._at[p]) < moments]
            if not waiting:
                return self
            self._write(self.universe.resolve(order(waiting)))

    def layer(self, moment: int) -> tuple[Value, ...]:
        """All values at one moment. Moment 0 is the start."""
        if moment == 0:
            return self.start
        return tuple(self.events[own[moment - 1]].outcome for own in self._at)

    def force(self, moment: int) -> int:
        """Total quantum force of the events that share a moment."""
        return sum(self.events[own[moment - 1]].force for own in self._at)

    def history(self) -> frozenset[tuple]:
        """The causal graph, free of the order in which it was written down."""

        def name(index: int) -> tuple[int, int]:
            return self.events[index].place, self.events[index].moment

        return frozenset(
            (name(i), e.inputs, e.outcome, tuple(name(c) for c in e.causes))
            for i, e in enumerate(self.events)
        )
