# TRACE363: fresh exact Pell h209 powers and stronger finite literal-map margins
Public baseline `fec945c087e7a8505f6aad92badfc5dc80da214b`, local tree-equivalent `ec1662faed2e8675aead6ee6a2dc59a54cf7bd49`, tree `24b0f77362f48cc4ec9636e5667d9abfe3a07fe9`. Audit of the finite claim in `mathematics/fixed-map/archive_continuation/pell/README.md`, original analytic proof `BGS_F.tex` §§1–5, and sharp margin reply `computations/verification/replay_h209_margins.py`. The finite dimension is the **literal** `N=h_209`, coupling `tau=10^-80`, clock 209; this is not a chosen coupling sequence or dense computation in physical dimension N. No band-two full statistic, infinite subsequence, weak Sine₂, or native Heisenberg-window conclusion. No new analytic Lean proof.

## Exact fresh input and two full power runs
- Source manifest pins 26 actual theorem/code/log files to the exact baseline tree and the baseline registry SHA256. The staged coefficient generator is byte-identical.
- Fresh generator independently reproduced all three archived digit, error-budget, and dimension metadata files exactly. Independent integer backwards-Horner reconstruction from the displayed physical trigonometric symbol (not the generator's forward convolution scheme) verified 32 nonzero Gaussian Fourier terms, self-adjointness, exact l1 norm 1.186, polynomial support 8,993 terms, precisely the 693 retained coefficients and discarded mass under the original threshold. Pell recurrence verifies exact odd integer N and matrix closure `S^209-I=2N B`, det(B)=-1. Error budget, exact Weyl phase bound, rational containing box, and independent reverse target-to-source enumeration: all 1,140,038 edges in dimensions 2399,2396,2398,2396 verified without omissions or duplicates.
- The independent exact C++ implementation `guarded_power.cpp` uses sparse rows sorted by column, exact signed 128-bit Gaussian products in scale Q², ties-away-from-zero rounding at Q=2^61, prune both components <=6. All 40 actual matrix products (54,161,434,006 dot terms) were freshly computed in three workers; every historical guarded product term count and every four diagonal file matched byte-for-byte, including 202 nonzero diagonal entries in block00 and empty other blocks.
- At each matrix product, explicitly check each operand-A row and operand-B column squared l2 norm <=4 Q² as well as range and unique column indices. Cauchy–Schwarz bounds the sum of absolute complex products on every partial dot by 4 Q²=2^124 <2^127. Thus each signed component, individual products and sums are exactly in range; rounding with an added Q/2 and each component <=2Q also safe. This is a mathematical checked integer guard, not floating BLAS or a reliance on compiler trapping. The guard code itself checks the unsigned accumulation before adding and is independent of compiler assertions. Invalid indices, duplicate rows, missing tokens, and excessive row/column l2 norm fail closed.
- Independent Python arbitrary-precision synthetic controls: 560 exact comparisons with both compiled integer implementations, including exact round/prune diagonals and all actual residual row/column numerators; 12 malformed/overflow negatives reject. Both normal and -O exact audit outputs byte-identical. Bad source digest, corrupted edge, corrupted diagonal, altered product term count, and residual exponent-schedule tamper all reject.
- Second fresh entire 40-product power replay (`guarded_power_residual.cpp`) with exact component modulus residual instrumentation is also byte-identical and confirms every historical term count. Two full replays total 108,322,868,012 exact dot terms.

## Original strict finite inequalities retained
Independent exact rational redecision of the actual fresh diagonal files yields center
`(42155281424489+2359315878140 i)/2^61`,
error <1.367279943513e-7, and all original sharp inequalities:
`|p_{209,N}|/N>1.8173e-5`, triangular gap >8.83e-6,
limiting CUE Abel excess >3.29e-10, signed interference >3.30e-10.
The original analytic half-lattice transport, unitary representation operator norm, error conversion, and finite-observable inequalities remain the separately stated source proof assumptions.

## Strengthened finite bound from exact ACTUAL rounding residuals
Let H0 be the compressed rational frozen-phase transfer, H be the corresponding exact continuous-phase transfer. As in source, `||H0-H||<=rho`, `||H0||<=1+eps`, `||H||<=alpha=1+eps+rho`, where eps is the independently verified approximation budget and rho the source conservative Schur phase bound. Each actual product evaluates exact integer pre-rounded real/imaginary entries at scale Q². For output kept at scale Q (or zero when pruned), compute the actual complex entry residual numerator
`|R-Q r_keep|+|I-Q i_keep|` (each term exact, sum <=13Q). Record the maximum row and column sums r,c. Schur gives operator error <=sqrt(rc)/Q²; use upwards integer isqrt, optionally minimum with independent uniform 10d/Q. All residual component arithmetic is signed128 safe since intermediate differences <=6Q²; maxima/sums unsigned128 with at most 2999 entries each <=13Q.

For approximate computed power C_a and exact H^a put e_a>=||C_a-H^a||, with e_1=rho. For each of the actual 10 binary product labels (a,b), the rigorous induction is
`e_{a+b}<=round_{a,b}+e_a alpha^b+e_b alpha^a+e_a e_b`.
Use outward exact rational powers and 10^-90 rounding; separately validate the exponent schedule, all product count/row/column receipts, leaf and final norm bounds. The normalized physical pre-transfer telescope contributes at most k eps alpha^(k-1), without dimension penalty; trace error of the four compressed powers contributes at most sum d_s e_{k,s}. This retains the original phase correction and polynomial approximation and is not an empirically estimated perturbation.

All directed exact redecision outputs agree normal/-O. Strict improved bounds:
- pre-transfer error <1.158925049475e-7;
- post-transfer total trace error <1.306863595411e-9;
- combined error <1.171993685429e-7;
- **|p209,h209|/h209 > 1.819334e-5** (exact rational strict square comparison);
- triangular gap >8.84666999e-6;
- limiting CUE Abel excess >3.30747620355e-10;
- normalized signed interference >3.30997620355e-10.
Only the finite literal h209 witness is strengthened. The same-return asymptotic obstruction, full band-two subtraction, and open native BGS target are not altered.

## Reproduction
Use Python 3 and a GNU-compatible C++ compiler with __int128; compiler version and binary SHA recorded. No NumPy, Arb or floating-point numerical matrix routine is required. In a fresh copy of the source/scripts with empty outputs and source/data directories, let R be the exact source repo checkout:
```sh
mkdir -p outputs build source/data
python source/coefficients.py
python verify_sources.py --repo "$R"
g++ -O3 -std=c++17 -Wall -Wextra -Werror guarded_power.cpp -o build/guarded_power
g++ -O3 -std=c++17 -Wall -Wextra -Werror guarded_power_residual.cpp -o build/guarded_power_residual
./run_powers.sh
python independent_verify.py --repo "$R" >outputs/full.normal.json
python -O independent_verify.py --repo "$R" >outputs/full.optimized.json
cmp outputs/full.normal.json outputs/full.optimized.json
./run_residual.sh
python residual_redecision.py
python -O residual_redecision.py
python compare_historical_counts.py --repo "$R"
python test_integer_power.py
python -O test_integer_power.py
```
Both run scripts refuse stale existing diagonals. The source verifier accepts either exact public baseline or its tree-equivalent pinned local commit, and verifies all selected source hashes against both baseline and current checkout, and the registry baseline SHA. Large 37 MB raw matrices are **not embedded**; regenerate their identical bytes using the pinned generator (all seven generated hashes bound in source manifest and outputs/regenerated-matrices.sha256). Binaries are rebuilt; previous binary hashes are informational, not cross-compiler identity. For reading source-only without regenerated input matrices use `verify_sources.py --repo-only`. Actual full power runs took ~2 minutes each on 3 workers in this environment. No repository write during this audit.
