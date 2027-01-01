# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

import unittest

from void_physics import Carrier, Chronicle, Pattern, Universe, proof_of_existence
from void_physics.experiments import (
    erased_bits,
    force_over_time,
    front_speed,
    order_independence,
    orders,
)
from void_physics.patterns import consensus, elementary

FIRST = orders()["first ready"]


def by_hand(number, values, moments):
    """The same rule with an ordinary global clock, as an independent check."""
    size = len(values)
    for _ in range(moments):
        values = [
            (number >> (values[p - 1] * 4 + values[p] * 2 + values[(p + 1) % size])) & 1
            for p in range(size)
        ]
    return tuple(values)


class Pillars(unittest.TestCase):
    def test_carrier_is_closed(self):
        self.assertEqual(Carrier(5).around(0), (4, 0, 1))
        self.assertEqual(Carrier(7, 2).around(6), (4, 5, 6, 0, 1))

    def test_carrier_must_be_larger_than_its_reach(self):
        with self.assertRaises(ValueError):
            Carrier(4, 2)

    def test_values_cannot_leave_the_alphabet(self):
        with self.assertRaises(ValueError):
            Universe(Carrier(3), elementary(110), [0, 1, 2])
        broken = Pattern("broken", (0, 1), lambda seen: (7,))
        with self.assertRaises(ValueError):
            Universe(Carrier(3), broken, [0, 0, 0]).resolve(0)


class Time(unittest.TestCase):
    def test_matches_a_universe_with_a_global_clock(self):
        start = [0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0]
        for number in (30, 90, 110, 150, 170):
            for name, order in orders(5).items():
                universe = Universe(Carrier(len(start)), elementary(number), start)
                story = Chronicle(universe).run(25, order)
                for moment in (1, 2, 25):
                    with self.subTest(rule=number, order=name, moment=moment):
                        self.assertEqual(
                            story.layer(moment), by_hand(number, start, moment)
                        )

    def test_order_does_not_change_history_even_with_choices(self):
        self.assertEqual(order_independence(consensus()), 1)
        self.assertEqual(order_independence(elementary(110)), 1)

    def test_orders_really_differ(self):
        written = set()
        for order in orders(5).values():
            universe = Universe(Carrier(9), elementary(110), [0, 1, 0] * 3)
            story = Chronicle(universe).run(6, order)
            written.add(tuple(event.place for event in story.events))
        self.assertEqual(len(written), 3)

    def test_a_place_waits_for_neighbours_that_are_behind(self):
        universe = Universe(Carrier(5), elementary(110), [0, 1, 0, 1, 1])
        universe.resolve(2)
        self.assertNotIn(2, universe.ready())
        with self.assertRaises(ValueError):
            universe.resolve(2)

    def test_causes_come_before_effects(self):
        universe = Universe(Carrier(9), consensus(), [0, 1, 0] * 3)
        story = Chronicle(universe).run(10, orders(2)["random"])
        for event in story.events:
            for cause in event.causes:
                self.assertLess(story.events[cause].moment, event.moment)


class Findings(unittest.TestCase):
    def test_nothing_outruns_the_reach_of_the_carrier(self):
        for number in (30, 90, 110):
            self.assertLessEqual(max(front_speed(elementary(number), 15, 3)), 1)

    def test_erasure_depends_on_the_pattern(self):
        self.assertEqual(erased_bits(elementary(170)), 0)
        self.assertEqual(erased_bits(elementary(150)), 0)
        self.assertGreater(erased_bits(elementary(110)), 0)

    def test_determined_events_have_no_force(self):
        universe = Universe(Carrier(5), elementary(110), [0, 1, 0, 1, 1])
        story = Chronicle(universe).run(5, FIRST)
        self.assertEqual({event.force for event in story.events}, {0})

    def test_force_stays_at_zero_after_consensus(self):
        force = force_over_time(size=8, moments=400)
        self.assertGreater(force[0], 0)
        self.assertFalse(any(force[force.index(0) :]))


class Proof(unittest.TestCase):
    def test_running_universe_exists_and_finished_record_does_not(self):
        universe = Universe(Carrier(5), elementary(110), [0, 1, 0, 1, 1])
        story = Chronicle(universe).run(3, FIRST)
        live = proof_of_existence(
            universe.carrier, universe.pattern, universe.values, story.events
        )
        self.assertTrue(all(live.values()))
        record = [event.outcome for event in story.events]
        finished = proof_of_existence(universe.carrier, universe.pattern, record, [])
        self.assertFalse(finished["events"])


if __name__ == "__main__":
    unittest.main()
