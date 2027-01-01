# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""Ready-made patterns."""

from .pillars import Pattern, Value


def elementary(number: int) -> Pattern:
    """One of Wolfram's 256 rules: two values, reach 1, always determined."""
    if not 0 <= number <= 255:
        raise ValueError("elementary rules are numbered 0 to 255")

    def rule(seen: tuple[Value, ...]) -> tuple[Value, ...]:
        left, own, right = seen
        return ((number >> (left * 4 + own * 2 + right)) & 1,)

    return Pattern(f"elementary {number}", (0, 1), rule)


def consensus(alphabet: tuple[Value, ...] = (0, 1)) -> Pattern:
    """A place may take any value it sees. Agreement leaves one possibility."""

    def rule(seen: tuple[Value, ...]) -> tuple[Value, ...]:
        return tuple(sorted(set(seen)))

    return Pattern("consensus", alphabet, rule)
