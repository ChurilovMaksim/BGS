# TRACE331: complete j14 fresh actual core recertification (cycle 30)
Exact public baseline `0f5b10d5b647842560ced6008cf5e4923a091b0c`, tree `866f9d3f44197fe9b3420bfff05e5a4e03e03f62`. This is the finite g0=4 core-functional H1 shell-law bound stated in `mathematics/fixed-map/lineN5N18_gas_conditional.md` and `evidence/executions/20261101/lineNgas/N20/REPORT_N20_v2.md`. NO conclusion about H4 true-functional, j>14, or the native fixed-pin BGS limit, and NO historical raw-array recovery. The original matrix roundoff model is CA-fp: IEEE binary64 round-to-nearest, classical (non-Strassen) dot-product/GEMV accumulation, libm exp/cos/sin <=1 ulp, and independently certified prior coordinate, projector, pole and NH constants. Matrix products were not independently computed in Arb; scalar final bounds and exponents are.

## Evidence chain
The original reported shell constants are
`C(j)=sum_bad (|r_A|_up |r_B|_up)^2 / 2^{j(1-beta)}`, `beta=2 log(1/rho)/log(3+2 sqrt(2))`, `rho=0.2726,0.28`. Four model representatives are excluded, then the exact zero-run criterion zr<4 selects the eligible rows. No per-site factor of two in this quadratic shell quantity; the report's distinct supplemental cubic bad-mass is 2*sum(|r_A||r_B|)^3. All 20,434 class keys are audited; 17,251 eligible pairs for shell j=2…14. Exact cycle27 census and digit checks covered j≤12, exact cycle29 integer census and digits covered j13/14. Cycle27 freshly replayed all 5,109 j≤12 class pairs (including ineligible), cycle29 freshly replayed all 4,304 j13 eligible, and this continuation freshly executes all eligible j14. Neither historical saved scalar bounds nor replayed floating centers substitute for fresh certified radii.

- `source-scope-hashes.json` binds 44 exact project source/log files to the public baseline. Actual prior inputs include ten verified SHA256s, with reproduced (not original historical) a_ops and adapted_norm NPZ witnesses. Copied N12 source differs only by established path relocation. The three prior journals and two package-manifest hashes are pinned; previous proof packages remain part of the evidence.
- `run_gemv.py` exactly as cycle29: shared-memory fork, three workers, one BLAS thread each. The 477 block length-55 GEMV inner products are equivalent to original einsum in the standard model allowing arbitrary summation order; same local radius, KAP, RADT, NH/CONDH, known analytic rounding/tail assumptions, no changed theorem or proxy. Original source assertions must remain enabled.
- `check_lengths.py` independently recomputes exact quadratic-ring seed L values and actual window lengths per journal row (all eligible metadata required). The cycle29 digit audit separately verified exact ring reduction, 2.3e-16 relative digit bound, NH cell membership, small-angle branch and analytic tails at Arb256.
- `redecide_shells.py` uses exact binary-rational center/radius input, outward integer square root, exact positive per-shell sums, directed Arb256 exponent factors and strict caps. The invariant exact core pole bridge (ER<2.561e-14, EL<1.094e-13, overlap>.9999999999998, core pole gap <6.096e-15, ||psi||<7) is inherited and applied independently as cycle27/29; historical vector bridge is separately conditional, never represented as historical raw recovery.
- `arb_independent.py` independently aggregates with all scalar modulus, radius, product, projection/normalization, sum and exponent operations directed Arb256, rather than integer-isqrt/Fraction outward decimal arithmetic. It refuses to certify *any* complete result unless every eligible row is present once. It also recomputes supplemental cubic mass separately, retaining the per-site factor.
- The actual historical S2 scalar branch uses outward nextafter per stored positive bound and exact sum, without replacing the historical premise. No incomplete row set may be labeled fresh full proof.

## Reproduction
Use Python 3, numpy, mpmath, python-flint 0.8.0. Let R be the exact source checkout and P be /tmp/legacy-recheck326. Restore prior actual inputs using cycle27 README and the exact reconstruction recipe `evidence/executions/20261227/legacy_batch98/trace326/portable/REPRODUCE.md`. The two absolute prior paths /tmp/legacy-recheck326 and /tmp/legacy-recheck307 are intentional; different paths require explicit path-only comparison. Do not ignore differing SHA256s.
Verify cycle27/29 packages and their source manifests (prior paths below). Then run:
```sh
python verify_sources.py --repo "$R" --prior "$P"
python enum_exact.py --repo "$R"
python digit_exact.py --repo "$R" --prior "$P"
python run_gemv.py --repo "$R" --prior "$P" --shell 14 --workers 3 --out outputs/gemv-j14.jsonl
./final_redecision.sh "$R" "$J12" "$J13A" "$J13B"
```
The journal paths J12, J13A, J13B designate cycle27 `outputs/actual-core.jsonl`, cycle29 `outputs/actual-j13.jsonl` and `outputs/gemv-j13.jsonl`. Final script runs both normal and optimized forms, demands identical JSONs, and insists on negative rejection for wrong window length, wrong metadata, missing eligible actual row. The recipe uses `PYTHONPATH` for python-flint if not installed systemwide. Runtime for j14 is many minutes; do not treat as fast CI.

## Completed result (Dec 28, 14:07:16 UTC)
**PASS:** all 8,487/8,487 eligible shell-j14 actual A/B matrix-chain pairs (16,974 windows), completed in 743.4 s, exit 0. Exact independent window-length binding: 722,789 positions, lengths 42–43, normal/-O identical. Combined with the exact source-bound prior fresh journals, all 17,251/17,251 eligible j≤14 pairs are freshly computed (17,900 actual journal rows including prior ineligible). No historical scalar used as a substitute for any eligible fresh row.

Both independent scalar algorithms (exact Fraction with directed integer-isqrt + Arb exponent, and independent Arb256 direct dyadic decoding and scalar accumulation) certify every original strict cap for both rho conventions, in both fresh core quotient and exact invariant core pole modes. Normal/-O JSONs byte-identical; 104 cross-algorithm upper-bound comparisons agree to <1e−48 in absolute value (sum of those absolute deviations has upper bound 1.087e−68). Exact original scalar/einsum sample on j14, top 32 archived weights, against full GEMV journal: 64 exact complex-disc overlaps, same rounding model.

| quantity | fresh upper (strict) | invariant core pole upper (strict) |
|---|---:|---:|
| j14 C, rho=.2726 | 1.290496885e−5 | 1.290502846e−5 |
| j14 C, rho=.28 | 9.609147234e−6 | 9.609191617e−6 |
| max j≤14, rho=.2726 | 4.350724184e−4 (j5) | 4.350724282e−4 (j5) |
| max 8≤j≤14, rho=.2726 | 5.876449967e−5 (j10) | 5.876452846e−5 (j10) |
| max j≤14, rho=.28 | 3.915809103e−4 (j5) | 3.915809191e−4 (j5) |
| max 8≤j≤14, rho=.28 | 4.760307005e−5 (j10) | 4.760309337e−5 (j10) |
| supplemental full finite bad 2*sum cubic mass | 2.031589525e−6 | 2.031589567e−6 |

Important distinction: the separately labeled coarse old-conditional residual bridge in the original old approximate-vector coordinates yields j14 C(.2726)<8.816649427e−5 and C(.28)<6.564950561e−5. These particular bridge upper bounds alone do **not** certify the stronger 5.9e−5 old-vector bound. This is not a counterexample to the original historical certificate or the newly rigorous fresh/invariant exact core bound; it is a scope and looseness limitation, not historical raw input recovery. Original historical scalar redecision remains separately below stated caps. Do not equate any finite core result with H4, arbitrary j, or native asymptotic BGS.

Six negatives (bad source hash, bad prior receipt, incorrect digit length, corrupt fresh metadata, excluded required row, perturbed independent aggregate) reject exit1. The early incomplete checkpoint also rejected full Arb aggregation; final exact prefix hash/binding verified before deleting duplicate raw checkpoint. Both prior SHA256 manifests verify; repeated post-run source and prior digest checks match. No proof-breaking issue detected. No repository write.
