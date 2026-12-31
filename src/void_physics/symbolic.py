# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""Exact algebra for patterns of two values, to check what runs only measure."""

from itertools import product

from sympy import GF, Poly, symbols
from sympy.polys.matrices import DomainMatrix

from .pillars import Pattern

LEFT, OWN, RIGHT = SEEN = symbols("left own right")


def polynomial(pattern: Pattern) -> Poly:
    """The pattern as a polynomial over GF(2), where 1 + 1 = 0."""
    if pattern.alphabet != (0, 1):
        raise ValueError("only patterns with the values 0 and 1 have this form")
    total = Poly(0, *SEEN, modulus=2)
    for seen in product((0, 1), repeat=3):
        possible = pattern.possibilities(seen)
        if len(possible) != 1:
            raise ValueError(f"{pattern.name} is not determined for {seen}")
        if possible[0]:
            term = Poly(1, *SEEN, modulus=2)
            for symbol, value in zip(SEEN, seen, strict=True):
                term *= Poly(symbol + value + 1, *SEEN, modulus=2)
            total += term
    return total


def is_linear(pattern: Pattern) -> bool:
    """Linear up to a constant, so that whole universes can be solved exactly."""
    return polynomial(pattern).total_degree() <= 1


def exact_erased_bits(pattern: Pattern, size: int, moments: int) -> int:
    """Bits of the start that no observer inside can rebuild. Linear only."""
    if size < 3:
        raise ValueError("the carrier needs at least 3 places")
    if not is_linear(pattern):
        raise ValueError(f"{pattern.name} is not linear")
    form = polynomial(pattern)
    field = GF(2)
    rows = [[field(0)] * size for _ in range(size)]
    for place in range(size):
        for offset, symbol in zip((-1, 0, 1), SEEN, strict=True):
            rows[place][(place + offset) % size] = field(
                int(form.coeff_monomial(symbol)) % 2
            )
    step = DomainMatrix(rows, (size, size), field)
    return size - (step**moments).rank()
