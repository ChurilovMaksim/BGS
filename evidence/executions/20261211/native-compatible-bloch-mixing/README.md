# Compatible native Bloch moments and fixed-dimension mixing: finite checks

Evidence covers exact finite equivariant cover normalization, aperture guards, adjacent kernel and Haar moment contrasts, the native Fermi-golden-rule graph, and explicit finite Schur remainder estimates. The long-time compatible-twist limits are analytic, not inferred from these controls; there is no pinned Heisenberg limit claim.

```sh
python computations/verification/replay_native_equivariant_cocycle_trace.py
python computations/verification/replay_native_adaptive_cutoff.py
python computations/verification/replay_native_weighted_adaptive_cutoff.py
python computations/verification/replay_native_bloch_adjacent_moments.py
python computations/verification/replay_native_fgr_graph.py
python computations/verification/replay_native_fgr_quantitative.py
python computations/verification/replay_native_fgr_phase_free.py
cd formalization
lake env lean Bgs/NativeBlochMomentGuard.lean
lake env lean Bgs/NativeFGRGraphGuard.lean
```
