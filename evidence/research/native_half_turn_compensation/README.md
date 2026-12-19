# Signed strict half-turn loops and collision dressing

For the literal original physical map, the strict two-pairing half-turn overlap has a positive continuous-time loop-occupation limit at any fixed beta>1/2; its two-run term is explicit. Allowing all-equal dates in addition to those pairings cancels the entire signed overlap component. More generally the whole exact balanced multiset family of a fixed replica subgroup has signed-small tested intersections at every fixed cutoff B=floor(beta k), beta<1, including arbitrary bounded marks. Unbalanced partitions, lone-pair spectators, and the full signed band are not evaluated.

[Analytic proof](../../../mathematics/fixed-map/physical_native_half_turn_overlap_component.md) · [Finite replay](../../../computations/verification/replay_bgs_native_half_turn_and_seam_exact.py)

Independent internal analytic review; no external refereeing or Lean formalization is claimed. Finite exact controls cover combinatorial root counts, strict swap sign and the dressed local cancellation. The asymptotic loop occupation and the physical-clock constant are separate analytic results.

```text
54 finite exact phase, Maslov-convention and seam-grid controls
93 finite exact root, strict and dressed overlap controls
71439 exact replica coalescence and wrap controls
Toy controls only; no native Heisenberg trace computed.
```

[General balanced replica proof](../../../mathematics/fixed-map/physical_native_balanced_replica_multiset.md).
