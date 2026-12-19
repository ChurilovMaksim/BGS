# A native lower bound for the unmarked no-meeting Abel subtotal

The exact circle Poisson minimum, finite-port Fejer truncation and the native physical-duration tail give the unmarked no-meeting subtotal a lower bound Q_* minus log two minus epsilon with exact retained half-turn normalization and a broad uncut positive-definite clock profile. The lower improves the generic bound but does not establish positivity, a fixed macroscopic lower cutoff or the canonical form factor.

[Analytic proof](../../../mathematics/fixed-map/physical_native_uncut_positive_no_meet_lower.md) · [Finite replay](../../../computations/verification/replay_bgs_native_uncut_positive_no_meet_lower_exact.py)

Independent internal analytic review; no external refereeing or Lean formalization is claimed. Finite controls check algebra and combinatorics, not the physical analytic estimates.

```text
45 exact circle minorants attain the regular polygon value
0.34572727435 < Q* < 0.34572727436
-0.34741990621 < Q* - log(2) < -0.34741990619
```
