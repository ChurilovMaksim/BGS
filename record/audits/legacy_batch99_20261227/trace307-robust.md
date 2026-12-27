# TRACE307 independent robust stored-core recovery without byte-identical historical arrays

## Verdict

A successful robust bridge proves the originally stated numerical cap subject to explicit historical scalar witness receipts (not the original missing raw matrices). A separate invariant Galerkin-core and equivalent-coordinate result is fully fresh under the same standing exact operator and CA-fp hypotheses.

- New equivalent approximate coordinate core, all 1560 original jobs incl exactly 1350 coded pair interactions: upper **5.144360242190855e−7**, below original 5.14476e−7.
- Invariant Galerkin rank-one projector at its actual core eigenvalue: upper **5.144360243251696e−7**.
- Old stored-coordinate quotient, or ANY witness with both unit-direction projection residuals ≤1e−9, overlap >.153, and archived normalization s_old: upper **5.144585653938547e−7**, margin >1.74346e−11.
- Original small residual receipts (N16 conv_vec_replay.out) support those broad conditions via a conservative independent error calculation under original CA-fp model and historical midpoint-input certification. Their archived scalar values cannot be independently reproduced using the unavailable old arrays. Thus label original result "fresh robust stability upper certificate using historical scalar witness receipts, no complete fresh raw old replay"; if requiring every old premise freshly regenerated, retain that scope PARTIAL. No downstream contradiction. The exact projected and new witness bounds do not require the historical residual receipts.

## 1. Distinguish the exact core from coordinates and full true H4

Exact Galerkin A_d=sum_n w_4(n)e(nd)M_n from the same N6 Arb definition, D=495. For each original finite window, P(s)=ordered product A_d/s. Stored r(s,phi,psi)=psi P(s) phi/(psi phi) is unchanged by nonzero scalar rescaling of each witness but depends on their directions and s; no blanket mathematical independence. Pi_A is the rank-one isolated spectral projector at exact core s_A. Invariant core r_A=Tr(Pi_A P(s_A)); not the full L_d/mu with its full Pi and outside tails (H4).

New s_new=1.3572399242659734−1.3516424762972734i and old s_old=1.357239924265973−1.3516424762972736i (old exact binary64 recoverable from original archived JSON with checked SHA). |s_new−s_old|/|s_old|<3e−16, n≤54 all jobs. Exact scaling P(s_old)=(s_new/s_old)^n P(s_new) is explicitly tracked.

The independent N21 complete audit at the separately archived full fresh N21 audit (../legacy_batch98/trace03110335-complete.md) proves exact old/new *core operator* equality by construction, not equality of approximate vectors. 512 circle samples bound fresh resolvent RA<27.111173 about s_new; shifting contour center by <5e−16 via resolvent identity yields RA_old<28, encloses same isolated pole. Analytic reduced inverse on complement at s_old is bounded by 28 using same circle/Cauchy integral, ignoring isolated pole. Consequently for normalized columns v and rows w:

    ||v−Pi_A v|| ≤28||(A0−s_old)v||,
    ||w−wPi_A|| ≤28||w(A0−s_old)||.

Fresh exact Arb residual-derived projection caps ER_new<2.561e−14 and EL_new<1.094e−13 for unnormalized Phi_new and psi_new, overlap lower >.99999999999983317. Exact small-array Arb norm check: ||Phi_new||≈1>.999 and ||psi_new||≈6.523737190875068∈(1,7). Normalized projection errors ≤3e−14 right,1.2e−13 left. Fresh N21 per-window subproduct and propagated-vector bounds GA, F_end and B0 are independently recertified for fresh coordinates, no old NH table transfer.

## 2. Uniform stability proof

Assume old unit column v_o and unit dual row w_o with projection errors ≤E_o=1e−9 each and |w_o v_o|>.153. For any unit v with error e=||v−Pi_Av||<1, its distance to Pi_Av/||Pi_Av|| is ≤2e by triangle and reverse triangle. Same for rows. Since rank-one right and left lines are unique, phase-align old and normalized fresh vectors independently. Their own quotient is phase-invariant. Thus with v_f=Phi_new/||Phi_new||, w_f=psi_new/||psi_new||:

    ||v_o−v_f||≤a=2(E_o+3e−14),
    ||w_o−w_f||≤b=2(E_o+1.2e−13).

For P=P(s_new), F=F_end/.999≥||P v_f||, B=B0≥||w_f P||, G=GA≥||P||. Numerator difference ≤b F+a B+ab G; overlap difference ≤a+b. For r_f=w_f Pv_f/(w_fv_f), r_old^new=w_oPv_o/(w_ov_o):

    |r_old^new−r_f|≤[b F+a B+ab G+|r_f|(a+b)]/.153.

Use fresh certified complex disk r_f∈disk(c,R), |r_f|≤|c|+R. For old s scaling add

    |r_old(s_old)−r_old^new| ≤ [(1+|s_new−s_old|/|s_old|)^n−1] |r_old^new|.

These are explicit robust bounds for all old witnesses of this class using only fresh certified vector-chain information. No old numerical Lyapunov T, old NH or byte-identical matrices required, nor exact original midpoint agreement.

## 3. Historical receipts and slack

Original integration receipt evidence/executions/20261101/lineNgas/receipt.json records SHA for N16 conv_vec_replay.out, N15 conv.py, N12 a_ops.py, f_adapted.py, N15 c3_mid.out and N12 adapted_norm JSON. Script verifies each digest. Original N16 header reports er=1.668029555854272e−11, el=1.0340476597813399e−11, den=.15328637108341978. The old conv.py emits er/el=RA*res(A0,normalized Phi/psi,s), with res including 1.01 times computed norm of float residual and positive terms. den=abs(psiN@PhiN)−er. These are historical scalar numerical results tied to the archived input path, not now independently reproducible old vector measurements. We don't blindly assume their tight error bounds; instead conservative arithmetic margins suffice.

Under the original CA-fp complex summation model (Higham cgam(k)=sqrt2 gamma_(k+2) in rig.py; use 2 gamma as conservative, u=2^-53), original old midpoint construction and archived receipt residual er/el<2e−11 with RA>27 imply computed normalized residual norm <1e−12 including generous slack. Independent fresh exact-input bridge (all 1,442,925 entries, 61 weights) and streamed per-matrix scalar norm computation give underlying weighted Frobenius sum Σ|w_n|||M_n||_F <57.224<60. Streaming reads one 495×495 array at a time, no large matrix products or new chains. Inflating every binary64 vector norm by 1e−8 exceeds conservative gamma_(8*495²) for standard dot/sqrt, then use certified fresh entry/weight midpoint errors. Exact bound verified.

Old c3_mid.out RADT=4.9550328848579776e−17 (intrinsic normalized input radius allowance), |s_old|<2 -> old weighted intrinsic input allowance <1e−16. With the historical midpoint-generation model, old weighted rounded Frobenius sum<60.1; old A0=Amat(0) assembly error <=2gamma_63*60.1+16u*60.1+2e−15 <9.5e−13<1e−11, accommodating 61 complex products/summation, tiny input rounding. Complex matvec error <=2gamma_497*60.1*(1+1e−11)+1e−13 <6.74e−12<1e−11 incl subtraction. Normalization scalar differs by <1e−11 relative for standard length495; its magnitude is harmless since the quotient uses directions, with component division error O(u). Allow an additional 1e−12 for component normalization, norm and subtraction conversions. Then exact normalized residual cap (1+1e−11)*2.3e−11 times RA_old<28 gives <6.440000000065e−10<1e−9, verified independently. Old computed overlap >.15328, dot/norm errors <1e−9 very conservative, so exact normalized overlap>.153.

These conclusions use historical computed scalar outputs as evidence. Their archived SHA does not independently prove that those computed values describe old missing arrays. Without accepting those historical scalar receipts, the Rayleigh scalar and spectral isolation alone do not imply that old arbitrary approximate directions are sufficiently close; a completely independent fresh verification of old vector-error scalars is unavailable. Hence the old-coordinate bound is a robust independently calculated cap under historical scalar premises, with huge residual slack and no old chained data required. Do not claim raw old verification or missing inputs recovered. Equivalent fresh core member and exact core projector, in contrast, are certified by N21 and independent scalar assembly.

## 4. Exact disk postprocessing

Match all 1560 original rows (kind,name,h,s,G,e), both A/B lengths exact; 1350 coded pairs, 200 short excluded, 10 singles. N21 full fresh journal retains pure core midpoint mid and conv.rad (pure core complex rounding disk), not larger H4 conversion radius. All established CA-fp and exact-zero repairs in complete audit apply. The exact-block input and full fresh chain re-evaluation thus supplies direct disks. All radii outward one binary64 ulp. Invariant-core correction uses exact ER/EL and projected den via Lemma C, and s_A conversion via |s_A−s_new|<6.096e−15. Old radius from §2.

Instead of doubling complex-disk uncertainties by replacing them with Cartesian squares, use exact product/cube error bound:
    p=c_A c_B, e_p=|c_A|e_B+|c_B|e_A+e_A e_B,
    W_0=p³, e_W=3|p|²e_p+3|p|e_p²+e_p³.
For pair and corresponding singles:
    |W_j−W_i1 W_i2|≤|W_0j−W_0i1 W_0i2|+e_Wj+|W_0i1|e_Wi2+|W_0i2|e_Wi1+e_Wi1 e_Wi2.

All scalar operations Arb160 outward, exact row census. Upper limits:
    fresh quotient               <5.144360242190855e−7
    fresh projector at s_new     <5.144360243014407e−7
    exact projected at s_A       <5.144360243251696e−7
    old robust class E_o=1e−9    <5.144585653938547e−7
All below the old 5.14476e−7. For class E_o=2e−11 upper <5.144364761215609e−7, but broad class chosen to avoid tight historical residual error assumptions. E_o=1e−8 would fail cap, so this is genuine limited stability, not arbitrary witness equivalence.

H4 full true cap~5.0313e−6 does NOT directly prove TRACE307. Fresh recovery here is possible because the independent H4 journal retains pure core disk and propagation guards; the exact core copy is distinct from full L and projector.

## Artifacts
/tmp/legacy-307-recovery-replay.py and /tmp/legacy-307-recovery-replay.log. Run OPENBLAS_NUM_THREADS=1 PYTHONPATH=/tmp/legacy-recheck173/deps python /tmp/legacy-307-recovery-replay.py, with full fresh N21 package and tracked old receipt paths. No branch edits or Lean compilation. Canonical optimization guard precedes imports. A full independent old residual reproduction still requires the old vectors or separate certification; robust replacement and threshold proof now available.
