# Sharper complete one-sided finite raw upper via the occupied bare comb

The proof is `mathematics/fixed-map/native_finite_raw_occupied_upper_through32.md`. Same literal map, unmarked complete V_N and all original squared-tent clocks. Previous exact lower intervals remain valid. Improved strict upper bounds: n30 21.740141044845, n31 21.740143456586, n32 21.950785225255. No new Lean or asymptotic claim.

New mathematical ingredients: one-sided nonpositive equal-bare-center remainder; exact occupied symmetric ray count (not worst-case multiplicity at all teeth); smooth/atom split of the second sample difference with one extra summation by parts for the smooth part; separate dynamic spatial derivative and primitive Weyl static cancellation. Fully directed rational and independent Arb gauge plus Newton polynomial sum give byte-identical endpoints and row budgets in both normal and optimized runs. The previous all-layer lower is bound to the sealed cycle37 receipt.

Exact controls: 2,778 atom-smooth triangular convolution checks, 18 mass and discrete variation controls, 26,130 inclusive symmetric occupancy controls, 960 weighted row controls, three altered-literal/gauge negatives. Archive source pins and member hashes are mandatory. In a checkout with the exact historical baseline and complete sealed cycles35/36/37/38 archives, run from this directory:

```sh
sha256sum -c SHA256SUMS
python upper/upper_rational.py | diff -u outputs/upper-rational.json -
python -O upper/upper_rational.py | diff -u outputs/upper-rational_O.json -
python upper/upper_arb.py --bits 256 | diff -u outputs/upper-arb256.json -
python -O upper/upper_arb.py --bits 384 | diff -u outputs/upper-arb384_O.json -
python upper/verify_upper.py --repo /path/to/BGS | diff -u outputs/upper-controls.json -
python -O upper/verify_upper.py --repo /path/to/BGS | diff -u outputs/upper-controls_O.json -
```

Arb requires python-flint==0.8.0. The unchanged cycle37 raw polynomial code and rational/Arb inputs are copied byte-for-byte. The package rehashes all predecessor manifests and members. Current-cycle source pins refer to the exact cycle37 and cycle38 new proof files; later integration should preserve their bytes or supply an explicitly updated provenance receipt. No scratch paths.
