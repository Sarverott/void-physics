<!--
SPDX-FileCopyrightText: 2022-2026 Sett Sarverott
SPDX-License-Identifier: CC-BY-SA-4.0
Maintainer: Sett Sarverott <sett@sarverott.com>
Repository: https://github.com/Sarverott/void-physics
-->

# Void Physics: the working core

This page keeps only what the Python model can express or test. The sources are
in `resources/`, mainly the 2022 note
`resources/docs/changelogs/related-notes/teoria-istnienia-dowodu-występowania__forma-z-2022.md`.

Every statement carries one label:

- **Axiom**: assumed, not tested.
- **Built in**: true because the model is made that way.
- **Measured**: came out of running it, and could have come out differently.
- **Open**: not modelled yet.

## The four pillars

**Axiom.** A system exists if it has all four (*Aksjomat Sarverott'a*).

| Pillar | Polish | 2022 sets | In code |
| --- | --- | --- | --- |
| Values | wartości | bV, eV | `Pattern.alphabet` (bV), `Universe.values` (eV) |
| Patterns | wzory | bF, eF | `Pattern.rule` (bF); eF is open |
| Events | wydarzenia | bE, eE | `Universe.resolve` (bE), `Event` (eE) |
| Carrier | nośnik | C | `Carrier`, a closed ring of places |

`proof_of_existence` checks them as a list. It says whether the parts are
present. It does not prove that anything is real.

## Time

**Built in.** The universe has no clock. A place may settle when no neighbour is
behind it, and it knows that from a phase that cycles through 0, 1, 2. (This is
a known technique for asynchronous cellular automata.)

**Built in.** A moment is worked out from causes: one more than the latest cause.
Events in the same moment do not affect each other. Computing them in any order
gives the same history, which the tests check against a version with a clock.

So time as the sorting of events is consistent: a world can have before and
after without time being one of its parts.

## Two views: erased past and final record

The older texts say both that the past is erased and that every moment is stored.
Both can hold if they belong to different observers:

- **Inside**, `Universe` keeps each place's current value and the one before it.
- **Outside**, `Chronicle` writes everything down. When the run is over, that is
  the *absolut zapisu końcowego*: finite, static, and with nothing happening in it.

A finished record fails the axiom, because it has no events. The 2022 hypothesis
says the same: in it, the proof of a computing system does not occur.

## Quantum force

**Axiom.** Force is the number of possible outcomes minus the number obtained.
An open event with N possibilities has force N - 1. A closed one has 0.

**Built in.** If every event has one possible outcome, force is always 0. A fully
determined universe therefore has no quantum force, so the theory has to choose
between strict determinism and force as the fuel of time.

This is a definition inside the model. It is not the force of quantum mechanics,
and the model has no amplitudes or interference.

## What the model measured

Run `uv run void-physics` to repeat these, or open `notebooks/01-first-universe.ipynb`.

1. **A speed limit is not the speed of everything.** Nothing passes one place per
   moment, which is built in by the carrier's reach. The speed below it depends on
   the pattern: in the sample, a change under rule 110 moved left at 0.70 and
   right at 0.38.
2. **Erasure depends on the pattern and on the carrier.** On 8 places, rule 110
   lost 2.51 of 8 bits after 8 moments and rule 90 lost all 8, while rules 150 and
   170 lost none. But rule 150 does lose bits on 3, 6, 9 or 12 places: exact algebra
   (`exact_erased_bits`) gives 2 bits in one moment whenever the size, from 3 to 24,
   is a multiple of 3, and none otherwise. "The past cannot be recovered" is not
   true of every universe with events.
3. **Force runs out, but not steadily.** Under the consensus pattern it reached 0
   in every run and stayed there: rest, with nothing left to settle. On the way
   it rises as well as falls.

## Open

- **Time as -1D.** The notes describe it as contraction and link it to imaginary
  numbers in wave functions. It needs a definition of dimension that can give a
  negative number for a history.
- **Shrinking matter.** Needs objects with a size. It must also explain why
  distant supernovae appear slowed down, not only why light is redder.
- **Gravity as tension or computing cost.** Needs a carrier whose shape can change.
- **Matter as knots, photons as passing errors.** Needs patterns with lasting and
  moving structures. Rule 110 has both and is a good place to look.
- **Turing completeness.** Rule 110 is proven universal on an endless carrier.
  This carrier is finite, so the model is not.
- **A universe inside a universe.** The 2022 note defines it: values of B are the
  carrier of A.

## Set aside

- **The cosmic background as an echo of Sagittarius A\*.** It conflicts with
  observation: the background is nearly the same in every direction, and distant
  galaxy clusters leave their shadow on it.
