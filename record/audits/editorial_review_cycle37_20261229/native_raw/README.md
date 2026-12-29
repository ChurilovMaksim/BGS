# Cycle37 complete finite literal raw V_N enclosure

Exact verified baseline a0aaeef504b186244062de381b6e85271d707827
tree 39a6d4b309ea4beed531f378debdb9f1a517d855. The source manifest
binds 15 exact immutable proof/verifier files and registry snapshot.
No repository writes.

Prerequisites are the recovered cycle35 finite static comparison
(seal d2c74d3d724785361a33ec578e6fe1f20d853fa40786e7cb0bf943190542c18a)
and cycle36 true balanced inverse / exact primitive Weyl linear
cancellation (seal 9856a833949dfe34186b3c82413009f1f505c867043a06b027591c10f149d76e).
Input scripts are copied byte-for-byte; source comparison is exact.
The dated separate cycle36 decimal correction is included without
modifying that prior seal.

New actual complete raw energy bounds at literal n=30,31,32:
  30: (21.740141044801,21.740141045242)
  31: (21.740140428751,21.740175765459)
  32: (21.714780514765,24.844021283391)

The full upper is from the exact complete real paired-gap kernel,
finite derivative variation/chord majorants, exact primitive Weyl
linear cancellation, and arbitrary-displacement hybrid remainder.
The lower uses a second-order actual trace comparator on every
nontrivial bare clock layer, exactly summing all positive bounds
via polynomials. Large dimensions are not diagonalized, and
finite original trace comparisons do not give an infinite tower limit.

Reproduce:
  python raw_taylor.py
  python -O raw_taylor.py
  python independent_arb.py --bits 256
  python -O independent_arb.py --bits 384
  python verify_sources.py --repo /path/to/BGS

The independent implementations use Faulhaber telescoping versus
Newton forward differences / exact hockey-stick sums, independent
rational square roots/pi versus Arb gauge and row majorants.
All twelve-decimal bound endpoints, exact layer positive counts and
energy floors match, including all normal/optimized outputs.
The rational verifier also executes 243 direct small polynomial
cross-checks, plus raw support and Hensel arithmetic in controls.
With local baseline clone and prerequisite directories available,
run verify_controls.py normally and with -O. The exact numerical
source derivation and integration suggestion are in
source_patch_suggestion.md. Separate downstream balanced scalar
and selected nonlinear bounds are retained in outputs/downstream.json.
No new Lean or limiting proof is claimed.
