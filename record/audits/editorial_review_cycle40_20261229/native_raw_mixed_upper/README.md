# Re-audited complete finite raw upper and sharper mixed-moment allocation

Same literal map, original squared tent, and full unmarked V_N. Strict upper n30 21.740141044832, n31 21.740142454080, n32 21.864331842276; prior all-layer lower unchanged. Full proof `mathematics/fixed-map/native_finite_raw_mixed_upper_through32.md`. The cycle39 upper was independently freshly rerun normal/-O in both rational and Arb 256/384 implementations. Equal-center remainder sign is rigorously one-sided; strict hostile controls demonstrate why it cannot support an absolute or lower result.

New purely finite improvements: extend middle occupied-row displacement regime using the original full-variation envelope where the newer cutoff does not apply; exact optimal scalar mixed L1/L2 allocation; signed cancellation of all eight longest uniform bare clocks in the dynamic derivative row (not the absolute remainder row). No new physical gauge, native level, formal Lean proof, or limiting statement.

Independent rational/Faulhaber vs Arb/Newton implementations agree byte-for-byte at all endpoints and all row guards, including normal and optimized runs. Exact controls: 24 quartic-phase arrays, 65,712 charged-pair tests, 16,409 same-center integer-lift tests, 2 strict equal-center lower/absolute negative controls, 22,338 scalar mixed tests and 6 exact equality tests, 26,130 residual occupancy tests, 240 residual weighted tests, 310 signed uniform-clock tests; 3 strict altered-gauge negatives. These are exact finite controls, not diagonalization of the actual enormous U.

From this directory, with a checkout containing the exact historical source baseline and sealed cycles35–39 archives, run:

```sh
sha256sum -c SHA256SUMS
python upper/mixed_rational.py | diff -u outputs/mixed-rational.json -
python -O upper/mixed_rational.py | diff -u outputs/mixed-rational_O.json -
python upper/mixed_arb.py --bits 256 | diff -u outputs/mixed-arb256.json -
python -O upper/mixed_arb.py --bits 384 | diff -u outputs/mixed-arb384_O.json -
python upper/verify_mixed.py --repo /path/to/BGS | diff -u outputs/mixed-controls.json -
python -O upper/verify_mixed.py --repo /path/to/BGS | diff -u outputs/mixed-controls_O.json -
```

Both Arb and the complete controls require python-flint==0.8.0 (controls freshly invoke predecessor Arb replays). The controls require and rehash every member of each prior manifest, check actual historical Git proof blobs and exact new proof source bytes, and directly rerun cycle39 outputs. Inputs are copied byte-for-byte from cycle37 and cycle39. No scratch paths. The integration should preserve exact antecedent proof bytes.
