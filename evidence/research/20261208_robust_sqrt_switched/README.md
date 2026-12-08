# Robust switched exterior: signed theorem and exact practice checks

The [maintained proof](../../../mathematics/fixed-map/physical_robust_sqrt_switched_20261208.md) finds an explicit actual positive signed class of stretched-exponential size and shows that its genuine exterior complement has the opposite leading signed mass. The result is asymptotic at the original fixed coupling and does not evaluate the net pair law.

Run the exact standard-library verification from the repository root:

    python3 computations/verification/physical_robust_sqrt_switched_replay.py

Coverage: 74,504 cut graphs; 10,238 overlapping shifted dictionary bounds; 105,040 overlap comparisons; 7,750 separated window packs; 600 rational window-density tests; 78 Gaussian-field cut contractions (59 nonreal). The tests exercise the finite combinatorial and matrix claims, not the model's analytic estimates or a full pair-law proof. No new Lean certification is claimed.
