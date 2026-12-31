# SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
# SPDX-License-Identifier: Apache-2.0
# Maintainer: Sett Sarverott <sett@sarverott.com>
# Repository: https://github.com/Sarverott/void-physics

"""Pictures of a chronicle. Each function draws on one matplotlib axes."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes
from matplotlib.ticker import MaxNLocator

from .chronicle import Chronicle


def _axes(ax: Axes | None) -> Axes:
    return ax if ax is not None else plt.subplots(layout="constrained")[1]


def _last_moment(story: Chronicle) -> int:
    return story.events[-1].moment if story.events else 0


def history(story: Chronicle, ax: Axes | None = None) -> Axes:
    """Every value the universe had: places across, moments downwards."""
    ax = _axes(ax)
    layers = np.array([story.layer(m) for m in range(_last_moment(story) + 1)])
    ax.imshow(layers, cmap="binary", interpolation="nearest", aspect="auto")
    ax.set(xlabel="place", ylabel="moment")
    return ax


def force(story: Chronicle, ax: Axes | None = None) -> Axes:
    """Total quantum force at each moment."""
    ax = _axes(ax)
    moments = range(1, _last_moment(story) + 1)
    ax.plot(moments, [story.force(m) for m in moments], color="black", linewidth=1)
    ax.set(xlabel="moment", ylabel="quantum force")
    ax.set_ylim(bottom=0)
    return ax


def causes(story: Chronicle, ax: Axes | None = None) -> Axes:
    """Events and what caused them. Links across the closed edge are left out."""
    ax = _axes(ax)
    reach = story.universe.carrier.reach
    for event in story.events:
        for index in event.causes:
            cause = story.events[index]
            if abs(cause.place - event.place) <= reach:
                ax.plot(
                    (cause.place, event.place),
                    (cause.moment, event.moment),
                    color="0.7",
                    linewidth=0.8,
                    zorder=1,
                )
    ax.scatter(
        [e.place for e in story.events],
        [e.moment for e in story.events],
        c=[e.outcome for e in story.events],
        cmap="binary",
        edgecolors="black",
        zorder=2,
    )
    ax.invert_yaxis()
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set(xlabel="place", ylabel="moment")
    return ax
