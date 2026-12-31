# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

import unittest
from itertools import product

from void_physics.experiments import erased_bits
from void_physics.patterns import consensus, elementary
from void_physics.symbolic import LEFT, OWN, RIGHT, exact_erased_bits, polynomial


class Symbolic(unittest.TestCase):
    def test_known_forms(self):
        self.assertEqual(polynomial(elementary(90)).as_expr(), LEFT + RIGHT)
        self.assertEqual(polynomial(elementary(150)).as_expr(), LEFT + OWN + RIGHT)

    def test_every_rule_equals_its_polynomial(self):
        for number in range(256):
            pattern = elementary(number)
            form = polynomial(pattern)
            for seen in product((0, 1), repeat=3):
                self.assertEqual(
                    int(form.eval(seen)) % 2, pattern.possibilities(seen)[0]
                )

    def test_exact_erasure_agrees_with_counting_every_start(self):
        for number in (15, 60, 90, 105, 150, 170):
            for size in (3, 6, 7, 8):
                with self.subTest(rule=number, size=size):
                    exact = exact_erased_bits(elementary(number), size, 3)
                    self.assertAlmostEqual(
                        erased_bits(elementary(number), size, 3), exact
                    )

    def test_refuses_what_it_cannot_solve(self):
        with self.assertRaises(ValueError):
            polynomial(consensus())
        with self.assertRaises(ValueError):
            exact_erased_bits(elementary(110), 8, 1)


if __name__ == "__main__":
    unittest.main()
