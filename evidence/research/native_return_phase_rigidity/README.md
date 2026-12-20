# Native rare-return phase rigidity: scoped evidence

Claim: BGS-TRACE-979. The proof uses the actual centered generator, original zero boundary phase, (N=41^n) with (n\ge2), and the bare period (T=5N/41). Independent internal checks replayed the full Cartan orbit closure at (N=1681) and (68921), all eight linear/antilinear and direct/adjoint cases, and the cyclotomic fiber at exponent 12. This is not external refereeing.

The standard-library replay verifies 32 exact Gaussian-integer coefficients, two short trace witnesses, the complete norm and discriminant census, the six anchored cubic triples, 52 surviving unit branches, and directed integer intervals for (n=2,\ldots,13). The fourth-order real Taylor remainder converts those intervals to signs at the literal coupling for (n=2,\ldots,12); it does not certify the sign at (n=13).

Commands (identical output):
```sh
python computations/verification/replay_native_full_T_symmetry.py
python -OO computations/verification/replay_native_full_T_symmetry.py
```

- Checker SHA-256: `af4ea0b64a10528f6d12cd809d32cb798f6bc9c491cc386e51334554d92a305a`.
- Standard output SHA-256: `271f963716b30aeb845b7a87bbd5de5a686ed4ba13f5f24f5578535f0bf096f7`.

The replay is finite arithmetic; the proof separately supplies Cartan lifting, cyclotomic coefficient separation, and the precise use of Lindemann–Weierstrass. It proves neither a bound on the magnitude of the original Heisenberg-band residual nor a fixed-strength limit.
