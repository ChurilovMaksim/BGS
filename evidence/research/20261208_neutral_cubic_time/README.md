# Finite checks for the neutral-star signed time filters

Run from the root:

    python3 computations/verification/physical_neutral_cubic_time_replay.py

The replay uses exact modular arithmetic and the Python standard library. It checks 54 cyclic averages of matrix traces, 154 divided differences, 240 mixed backward differences including zero-gap faces, and 6,462 supported three-clock Weyl paths. The checked identities are ingredients of the [maintained cubic time-filter proof](../../../mathematics/fixed-map/physical_neutral_cubic_time_localization_20261208.md), not a claim about a limiting near-pair count or a mechanically certified theorem.
