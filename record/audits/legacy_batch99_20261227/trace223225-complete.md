# TRACE223 full actual matrix certificate replay; TRACE225 unchanged finite thresholds

**Status:** all134 of134 actual Line J certificate records freshly verified, not just archived scalar decision. All sixteen required V/E sector families rebuilt with unchanged tracked source, exact original class order, original physical parameters, original truncation sizes and actual entrywise radius arrays. Fresh rest certifier uses exact midpoint power error propagation and fresh input radii, not archived norm sequences. Existing count/disc v3/v4 routines unchanged. Independent exact rational redecision of every fresh rest scalar enclosure and every tightened radius passed. Count/disc exact scope, count and sign checked against actual input hashes. Original IEEE binary64, classical non-Strassen zgemm (arbitrary summation order/FMA) premise retained; environment Python3.12.16, NumPy2.3.5, SciPy1.17.0, python-flint0.8.0, OpenBLAS0.3.30 SkylakeX with 2 threads. No theorem-level Lean for full numerical operation or independently verified BLAS implementation. No pin/fixed-map BGS conclusion.

## Census and strict bounds

122 rest certificates: all 58 V rest blocks actual spectrum strictly inside |z|<1.247, all 64 E rest blocks |z|<.45. Largest fresh F upper at registered radius 0.00003445681576973292. Fresh actual raw data 88/122 midpoint and 64/122 radius .npy hashes identical to historical; others regenerated with same unchanged builder and actual fresh enclosure, not stale radius/metadata. Trace norm all V≤2688.868411141278 (as outward padded in paper), E≤68.79390274139045 (same padding), every one of 16 regenerated trace_norm display scalars exactly equal to historical. Original source builder params/class maps verified on every family. Per-record full SHA manifest trace223_full_manifest.json (134 records, 16 families).

All six tracked dominant count contours freshly produce **exactly3** eigenvalues outside their R. All six disc contours exactly1 at r=10^-7. This includes previously separately freshly certified V_2_s4 b1 (same actual matrices, unchanged original script, included in manifest). Exact Z/3 operator rotation and disc isolation then identify the whole three-root orbit. These are the six original count and six original disc certificates of record, no missing sector. Table below actual strict recomputation:

class 2:1
- V_-2_s0 b1 count R=.8 F~5.162639135e-7; disc F~.1934379359, |μ| enclosed [1.2835950327701147,1.2835952327701152].
- V_2_s4 b1 count R=.8 F~5.162700575e-7; disc F~.1934367891, |μ| enclosed [1.2835950327701122,1.2835952327701128].
Common outward interval **[1.28359503,1.28359524]** valid (not inward upper1.28359523).

class 0:1
- V_-2_s4 b2 count R=.9 F~9.138740542e-7; disc F~.1973144500, modulus [1.262430530321955,1.2624307303219555].
- V_2_s0 b2 count R=.9 F~9.138606808e-7; disc F~.1973139761, modulus [1.2624305303219558,1.2624307303219562].
Common upper **1.2624308** valid.

class 1:3
- V_-2_s2 b0 count R=1 F~1.163708408e-6; disc F~.1975538838, modulus [1.2837141952347966,1.283714395234797].
- V_2_s6 b0 count R=1 F~1.163711796e-6; disc F~.1975532476, modulus [1.2837141952347975,1.2837143952347978].
Common upper **1.2837144** valid.

Exact count/disc redecision script checks every original source raw/build SHA, stored directed Arb F enclosure strictly <1, count3 and disc count1, radius 1e-7 and conservative decimal endpoints. Exact count_disc_final.log concludes 12/12. Inherited TRACE198 μ* lower1.9154712 gives product lower >2.4586893 and growth>1.0184224 as previously asserted. No new downstream loss.

## Rest certificate proof and source

rest_dyadic.py (new independent rest proof only, no source changes): original full raw midpoint Y and radius. For computed M_a≈Y^a with spectral error e_a and fresh f_a Frobenius, s_a spectral norm upper, product residual e_(a+b) ≤ s_a e_b+s_b e_a+e_a e_b+sqrt2 γ_(2D+2) f_a f_b +64D² 2^-1022. This is expansion M_aM_b−Y^(a+b)=M_aE_b+E_aM_b−E_aE_b plus source classical dot product bound and generous absolute subnormal allowance. Exact e_1=0. Midpoint dyadic anchor B_a=s_a+e_a; omitted N_j inferred by min over submultiplicative decompositions. For t=N_p/R^p<1, SY=sum_{j<p} N_j/R^(j+1)/(1−t); original extended full rest resolvent bound (SY+1/R)(1+Xnorm/R)+1/R. Fresh perturbation original recomputed positive analytic bounds delta1+delta2+Delta (outward pad) + actual entry-radius Frobenius. Strict Arb F<1 proves contour homotopy. Norm scans in 64-row chunks, elementary IEEE positive sum bounds, rejects nonfinite; no undocumented eigenvalue approximation. Detailed proof in the accompanying proof and regeneration documentation; check test_dyadic.py 5945 exact rational finite guards and optimized refusal.

Rest exact scalar redecision independently uses Fraction, fresh rounded anchor/frob/spectral upper enclosures, independent rational sqrt2 upper, exact error recurrence, inferred powers, fresh builder JSON and source SHA. redecide_rational_final.log: **126 strict rational redecisions**, 122 TRACE223 plus 4 TRACE208 E. No substitution of archived N_j.

## Preserve TRACE225 sharper finite thresholds

The common rest envelope alone is NOT used to redo original finite rows: global radius substitution fails those original M0 reference margins. Instead derive individually tighter strict decimal radii from fresh actual anchors (tighten_existing.py, tightened_existing.json; 122 independent actual fresh enclosures, selected by bisection with F<.95). Pure Fraction independent redecision of every selected decimal gives strict 126/126 again including E208 (redecide_tight_rational.log). 68/122 tighter radii ≤original historical, others may differ, but all combined bounds suffice. Exact tightened_225_fresh_check.py reassembles original 28 rows with these individually certified radii, actual freshly regenerated trace_norm values checked exactly equal to archive, preserved conservative top orbit modulus bounds and previously audited signed histogram/angle estimates. All **28 M0 and 28 M1 exact printed threshold inequalities** pass, no weakening. Output tightened_225_fresh_check.log. Other inherited prerequisites (TRACE198 etc) remain in their prior proof scopes. No extrapolation to full native fixed-map.

## Portable source/commands and evidence layout

Tracked source copies used unchanged from historical checkout /tmp/bgs-audit-main, original code hashes in trace223_full_manifest.json:
1. computations/verification/lineJ/code/{certG_build_sector.py,gstates_sector.py,rig_dom3b.py,rig_disc.py} and supporting computations/verification/lineI/dom_v3/code/{law.py,gstates.py} (use precise paths from original targeted receipt if differing). Copy to local builder directory. Historical absolute sys.path prefixes absent, source local modules loaded. Original builder argv + BGS_SECTOR parameter for every 16 family in manifest, from tracked lineJ/data/cert/<family>.json. Run original argv replacing only output prefix with disk-backed scratch. No other parameter changes; e.g. BGS_SECTOR=4 python certG_build_sector.py V 9 2 5 1.2 60 2.5 150 40 1:3,2:1,0:1,1:2,1:5,0:3,1:0,0:2 <scratch>/V_2_s4 128 60. All16 actual build JSON SHA and class maps included. Raw source files currently disk-backed /workspace/scratch/c12a6acdc42e/bgs-fast-spectrum; V_2_s4 original freshly reconstructed in /tmp/legacy-recheck223 symlinked disk paths. Rebuild portable if those giant arrays omitted from git.

2. Fresh rest command: BGS_BLAS_THREADS=2 python rest_dyadic.py <actual_prefix> <b> <R> <max_power> <fresh.json>, R=1.247,max_power=64 for V, R=.45,max_power=32 for E. One process at a time, no concurrent large matrix families. Example for cached primary family b2 took 3 GEMMs, p=8 and F≈9.76036555315575e-9. Count/disc original commands from each archived certificate's provenance argv (full list in manifest), replace prefix and output JSON path, for disc use only radius list '1e-7' rather than scanning known negative controls; unchanged all other settings. Original V_2_s4 b1 freshly verified pair uses prior targeted receipt original scan. Exact script hashes and per-record raw/mid/rad/build/result SHA saved.

3. Reproduction scripts in /tmp/legacy-spectrum-fast: run_sequential.py all223 / counts223, redecide_rational.py, tighten_existing.py, redecide_tight_rational.py, check_count_disc.py, tightened_225_fresh_check.py, full_manifest.py. These local runners presently use temporary source/scratch paths and previous prior-pair receipts; port directory roots to repository verifier/evidence directories without changing the scientific inputs. New scripts fail optimized mode before imports. Complete source command/provenance metadata in trace223_full_manifest.json, original outputs and fresh logs per ID, summary redecisions listed above. Full inputs can regenerate from same source; no giant .npy files need commit.

## TRACE208 separate status

All four E0/E2/E4/E6 actual rest certificates newly dyadic-certified |z|<1, p=4, F .0535066865,.0535659580,.0535384569,.0534784815. E0 prior fresh cross-check; E2/4/6 newly rebuilt; source metadata/actual SHA files in actual_trace208_E*.json. This is still partial full TRACE208: V0 dom and V2/4/6 rest not freshly replayed; no promotion. V208 candidate adaptive verifier and runner prepared, pending memory clearance and independent review. No large 6762 run started during TRACE173 heavy intervals. Entire historical Line H/J statements remain scoped and do not solve original BGS.

## Portable reproduction and independent second mathematical review

[Portable full regeneration package](../../evidence/executions/20261227/legacy_batch99/spectrum-progress/portable223/README.md) validates all 16 families and 134 records; its verify-only smoke on the actual regenerated inputs was successful. The [second independent review](../../evidence/executions/20261227/legacy_batch99/spectrum-progress/audit.md) confirms the roundoff propagation and phase scope. Both signed phase discs were independently rechecked against the inherited Line F disc with directed Arb; the conservative range and all 56 exact table margins remain intact.

Additional portable-wrapper smoke: one actual E_-2_s0 family (D=960) was regenerated from unchanged pinned source with all 8 rest contours, followed by full validation of all 134 records and all 56 table inequalities. The already successful independent full numerical run remains the evidence for the other raw families. See [regenerate-smoke.log](../../evidence/executions/20261227/legacy_batch99/spectrum-progress/portable223/regenerate-smoke.log).
