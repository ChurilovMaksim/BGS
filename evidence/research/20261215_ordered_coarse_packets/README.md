# Coarse Weyl packet propagation and consecutive ordered traces

TRACE-747. The maintained analytic proof concerns the original deterministic
ordered unitary at the literal fixed coupling. Its packet construction,
protected pure modes, and treatment of integer wraps were independently
rederived and audited. See the [proof](../../../mathematics/fixed-map/physical_native_ordered_coarse_packets.md).

The exact Python replay and Lean guard check finite arithmetic only: harmonic
separation, translation indexing and the cleared endpoint error. They do
not formalize analytic packet propagation, the torus sublevel estimate,
or the long bare-band comparison. No full kicked Heisenberg-time or
Sine₂ statement is proved.

Local manuscript: Tectonic build PASS, 429 pages. PDF SHA-256:
`16772fbdf1c12687911f1c76e4ee40cdb99e19d707bd952324cdfe4b8c75e995`.
This local PDF is not the independent GitHub pdfLaTeX receipt.

Exact replay commands, run successfully from the repository root:

```sh
python3 computations/verification/replay_native_ordered_coarse_packets.py
python3 -OO computations/verification/replay_native_ordered_coarse_packets.py
(cd formalization && lean Bgs/NativeOrderedCoarsePacketGuard.lean)
```

The Python runs matched byte-for-byte, SHA-256
`47337e588ce3a4c9c6b8ec09148632f01f2f7be00e5484d83ae548359d371e7f`.
They checked 160 isolated modes among 2,560 evolved frequencies,
192,323 exact shift words, 370,737 kernel entries, and all 80 rational
error budgets. An independent development audit rejected four in-memory
mutants under `-OO`. The finite Lean guard compiled standalone with the
pinned Lean 4.33.1. No full Lake result is inferred.
