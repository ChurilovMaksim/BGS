# Actual finite microscopic counts and selected nonlinear returns

The [analytic proof](../../../mathematics/fixed-map/native_finite_microscopic_count_and_selected_near_through32.md) proves a linear actual ordered-label count for radius 0.1/N and a separate positive selected nonlinear signed subtotal for radius 10^6/N, only at N=41^30, 41^31, and 41^32. The [arithmetic replay](../../../computations/verification/replay_native_finite_microscopic_through32.py) checks directed constants for the actual transport data and both clock layers. It does not certify the operator proof by finite sampling or infer a tiny-window nonlinear sign.

## Reproduction

    python -B computations/verification/replay_native_finite_microscopic_through32.py | cmp - evidence/research/native_finite_microscopic_through32/expected.json
    python -B -OO computations/verification/replay_native_finite_microscopic_through32.py | cmp - evidence/research/native_finite_microscopic_through32/expected.json

Independent review checked the true label transport, two distinct radii, actual crossed spectral trace, uncut signed selection, trace-ideal transfer, and exact original tent. There is no assertion at any other level or for the canonical limiting statistic.

The [independent 2000/N technical appendix](../../../mathematics/fixed-map/native_finite_microscopic_positive_A2000_appendix.md) evaluates a different fixed pointwise cutoff. Reproduce its directed constant separately:

    python -B computations/verification/replay_native_finite_microscopic_A2000_appendix.py | cmp - evidence/research/native_finite_microscopic_through32/A2000_expected.json
    python -B -OO computations/verification/replay_native_finite_microscopic_A2000_appendix.py | cmp - evidence/research/native_finite_microscopic_through32/A2000_expected.json
