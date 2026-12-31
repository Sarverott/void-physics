# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

import unittest

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from void_physics import Carrier, Chronicle, Universe, plots
from void_physics.experiments import orders
from void_physics.patterns import consensus


class Plots(unittest.TestCase):
    def setUp(self):
        universe = Universe(Carrier(5), consensus(), [0, 1, 0, 1, 1])
        self.story = Chronicle(universe).run(4, orders()["first ready"])
        self.addCleanup(plt.close, "all")

    def test_history_shows_the_start_and_every_moment(self):
        image = plots.history(self.story).get_images()[0].get_array()
        self.assertEqual(image.shape, (5, 5))
        self.assertEqual(tuple(image[4]), self.story.layer(4))

    def test_force_shows_the_recorded_numbers(self):
        line = plots.force(self.story).get_lines()[0]
        self.assertEqual(
            list(line.get_ydata()), [self.story.force(m) for m in range(1, 5)]
        )

    def test_causes_shows_every_event(self):
        dots = plots.causes(self.story).collections[0]
        self.assertEqual(len(dots.get_offsets()), len(self.story.events))


if __name__ == "__main__":
    unittest.main()
