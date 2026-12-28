# TRACE573: fresh rigorous actual physical reversal-root and transition certificate
Exact public baseline `1ab7dc58672b162f5dac3007fdaaac5d2d57c7e9`, tree-equivalent local `dd11daba5ef18e8edf02fc1511ee0a8420c15643`, tree `070e412503c2336a9f0f8a89d3c5034d73688075`. Source theorem `mathematics/fixed-map/physical_native_reversal_coincidence_and_complete_gabor_pairs_20261211.md` §§1–5. Literal coupling (t=10^{-80}/(2\pi)), physical ordinary-midpoint symbol and the *fixed* momentum reflection R; no substituted quantum model, no arbitrary reversor, no generic distinct-primitive interference, and no whole native BGS claim. The analytic positive Gabor link envelope, coarea covering and fixed-defect expansivity remain separately stated source premises. No new Lean certification or repository writes.

## Independent finite geometry and flow computation

- `arb_reversal.py`: independently proposes all 784 rational centers with high precision Newton from the exact 14×14 angular grid on each of four momentum sheets. No archived seeds or libm acceptance criterion. Each coordinate rational in turns at denominator 10^78. All proofs use directed Arb320 or Arb384.
- Direct ordinary product-rule angular gradient/Hessian in q,Q chart; each proposal lies within .001 turns of its source box center and inside the analytic global sine box. Freeze a rational inverse derivative B and verify the interval Krawczyk map: in a box of radius 10^-70 turns around the seed, (K=-B f(c)+(I-B Df(X))(X-c)) lies strictly inside the same radius in each coordinate, with (f=\nabla H) and derivative in turns (2\pi\operatorname{Hess} H). Row sum contraction <6e-70; every directed seed angular-gradient norm <2e-76. Banach implies a unique first-order root inside the tiny box. The frozen inverse is invertible because ||I−B Df||<1 implies B Df invertible. No floating inverse is trusted without the interval contraction test.
- Independent physically transformed inverse-image gradient evaluation at every relevant box, enclosing the actual perturbed physical G_t root conservatively in turns radius 10^-55 (below, direct literal-flow computation further tightens root seed distance). All 768 off-grid seeds have strict directed image-gradient lower >0.00526289. The numerical lowest diagnosed box is (10,0,sheet2). All 16 remaining points are exactly (Y=\{0,1/2\}\times(1/8)\mathbb Z/\mathbb Z\). Exact modular check L,R,J invariance, L²=I, four fixed and six 2-cycles. All rational seed coordinates agree exactly between 320/384 bits; independent receipt check verifies every sheet/box and every strict common floor. Normal/-O JSONs byte-identical.
- `literal_flow.py`: additional actual **true physical** (D_t=\Phi_g^{-t}J\Phi_g^{-t}J) enclosure at all 784 rational points, no proxy. Use exact directed Arb900 and Arb1024; evaluate both real physical flows in succession by second-order Taylor with a rigorous full real third-time derivative remainder. Every literal (G_t(c_*)) component <3e-76, and every literal-minus-first-order gradient component <1e-77. The 3,136 component interval enclosures (literal and difference, two each per seed) overlap across the two precisions. Four additional independent exact rational off-root points have nonzero angular gradient and literal-minus-first-order difference <1e-74, independently checking the orientation/sign convention; their 16 interval overlaps give 3,152 total. Normal/-O outputs agree exactly. Actual perturbed root distance from rational seed <2e-78 turns, via the global row-dominance estimate below. This is stronger than just assuming the coarse historical C¹ perturbation.
- Source digest 10 exact project proof/code/log files pinned before/after to the baseline tree; baseline registry SHA bound. Original author standard-library interval verifier independently rerun fresh, same 784/768/16 and four/six census. Independent new receipts compare both precisions, reject missing row, wrong sheet and corrupted margin; deliberately wrong seed/sheet/image and impossibly small Krawczyk radius reject. Literal flow missing Taylor remainder and forged gradient receipt reject. All acceptance tests use explicit comparisons even under Python -O.

## Rigorous global geometry and literal flow error

Let (x=2\pi q,y=2\pi Q,Q=3q+4p) on the four-sheet cover. In source notation (H=g\circ J-g) and
[
H=V(y)-V(x)+B(y)\cos(2\pi P-\alpha)-B(x)\cos(2\pi p-\alpha)
]
with (p=(Q-3q+u)/4,P=(q-3Q-3u)/4) in turns, (u=0,1,2,3). Direct trig product rule for (r=(1-\cos7x)(1+\cos x)) yields global bounds (||r||≤4,||r'||≤16,||r''||≤114,||r'''||≤856). For the non-leading V derivative, 1.80 and 12.90 are exact rational upper bounds. The two mixed cosines together contribute ≤.20 to angular-gradient components, ≤1.405 to diagonal Hessian remainders and ≤.095 to off-diagonals, using angular slopes (1/4,-3/4),(-3/4,1/4). Thus angular gradient perturbation from cos7y−cos7x ≤2, Hessian diagonal perturbation ≤14.305, off-diagonal ≤.095, full row bound <65.

**Global C¹ error for actual D_t.** In physical coordinates the field (X=(g_p,-g_q)) satisfies sup, induced infinity Jacobian, and bilinear infinity Hessian bounds M0=400,M1=3000,M2=200000. Independently using P=2π<44/7, V1≤7+(16*.11+4*.01), V2≤49+(114*.11+2*16*.01+4*.01), V3≤343+(856*.11+3*114*.01+3*16*.01+4*.01) and B_j≤(4,16,114,856)_j/100 gives
[
P\max(B_0,V_1+B_1)<400,
\quad P^2\max(B_1+B_0,V_2+B_2+B_1)<3000,
\quad P^3\max(B_2+2B_1+B_0,V_3+B_3+2B_2+B_1)<200000 .
]
J and J^{-1} have infinity norm ≤7; conjugated signed fields use enlarged M0=4000,M1=2e5,M2=1e8. For one signed flow and tiny real t, (||D\Phi_X^t||≤e^{M_1|t|}<2), (||\Phi_X^t-z-tX(z)||≤M_0M_1t^2/2), and
[
||D\Phi_X^t-I-tDX||\le (M_0M_2+M_1^2)t^2.
]
The latter follows by integrating (DX(\Phi_s)D\Phi_s-DX) and using displacement ≤M0|s|, (|D\Phi_s-I|≤2M_1|s|). For the two-flow composition, value remainder ≤2M0M1t². Writing (A=DX(z),B=DY(z)), the shifted first derivative approximation has error ≤(2M0M2+M1²)t²; in the product (DF_X(F_Y)DF_Y), the cross term costs ≤2M1²t² and the second-flow derivative remainder multiplied by ||DF_X|| costs ≤2(M0M2+M1²)t². Thus the combined derivative error ≤(4M0M2+5M1²)t². The conservative 10(M0M1+M0M2+M1²)<1e14 bound covers both. Angular transform norm <44, inverse norm <1, and division by (4(2\pi)^2t) costs ≤1/(144t), giving ||G_t−∇H||C¹<1e16 t<1e−55. The sign is fixed because (D_t=\Phi_g^{-t}\Phi_{g\circ J}^{t}) and angular Hamiltonian area is (dx\wedge dy/[4(2\pi)^2]), so first-order normalized rotated displacement is exactly ∇H.

Outside all sine boxes, one leading gradient component has magnitude >7/3>2+1e−55. On opposite faces of each box (|sin7x|,|sin7y|≤1/3), signs oppose; Poincaré–Miranda gives at least one G_t zero. In each angular box leading diagonal Hessian absolute value ≥49√8/3, and row diagonal-minus-off-diagonal >49√8/3−14.305−.095−2e−55 >30. Signs are fixed, so the averaged derivative along any line segment has the same row margin, hence (|G_t(z)-G_t(w)|_\infty≥30|z-w|_\infty). One actual zero in each full fourfold-cover box, none elsewhere. At Y (q=0 or1/2 and p∈1/8Z/Z) physical g and g∘J gradients vanish, F=L; Y exactly gives the 16 remaining zeros.

**Actual directed physical two-flow enclosure:** for the original field (not enlarged conjugated bounds), differentiating the real flow three times gives (|z'''\|≤M_2M_0^2+M_1^2M_0). Thus each (Phi_g^{-t}(z)) is enclosed by
[
z-tX(z)+t^2DX(z)X(z)/2+[-r,r]^2,
\quad r=(M_2M_0^2+M_1^2M_0)t^3/6<10^{-230}.
]
The literal-flow script encloses the *entire* first interval via this Taylor bound, applies J exactly, then encloses the second real flow over that interval with the same global remainder. At 900/1024 bits subtraction of the near-identity physical lift and division by t are directed. Both true G_t components at each exact rational seed have absolute upper <3e−76. Since angular difference to the corresponding actual G_t root ≤3e−76/30, turns difference <3e−76/180<2e−78. This full real flow enclosure does not assume the second-order truncation equals the exact map.

**Transition exclusion.** (L^{-1}(q,p)=(3q+4p,2q+3p)); in x,y charts at fixed lifts this has linear part ((x,y)\mapsto(y,-x+6y)), row norm seven. The directed image test uses physical q,p and the correct ordinary-midpoint phases on the image (not an assumed original sheet). It encloses physical perturbed roots within a radius 10^-55 turns around the rational proposal (a vast superset of confirmed actual root distance). In each of all 768 off-Y boxes the certified lower >0.00526289. Moreover, if both actual residuals ||G_t(c)||,||G_t(c')||≤1e−4 in angular norm and d∞(c',RFR c)≤10^-12t, then each lies in the same kind of full root box. Relative to its seed, angular c displacement ≤(1e−4+2e−76+1e−55)/30. The angular map RFR is ≤44·400·t-close to L^-1, and the prescribed physical mismatch converts by norm<44. With Hessian row bound65, image gradient change ≤65·7(1e−4+2e−76+1e−55)/30+1e−70. This plus c' residual and C¹ margin is strictly below .00526289. Therefore c cannot lie in an excluded box. At a surviving box, exact Y zero and row margin imply physical distance ≤1e−4/180<1e−6. This is a separate strengthened local angular residual guard; it does not change the specified physical pairing tolerance of the original path theorem.

## Stronger absolute selected-sector exponent (source analytic premises retained)
The source fixed-defect code counts bad masks (l≤.031m), 256 bad cells and 16 good-run labels: ≤16 Σ_{l≤δm} binom(m,l)4096^l ≤16 exp(m[H(δ)+δlog4096]), δ=.031. The latter follows since δ^l(1−δ)^(m−l)≥exp(−mH(δ)) for l≤δm, then sum the binomial probabilities and bound 4096^l≤4096^(δm). Directed Arb both precisions gives H(.031)+.031log4096<.396053 and exact independent rational exponential series proves log(29/18)>.4769. Full directed pressure margin 2(log(29/18)−H(.031)−.031log4096)>.161744. Even conservative rational log lower gives >.16169. With the source exact coarea/positive Gaussian envelope inputs (3.60,5.80, rare defects tail), normal contribution is C times exp(m[2 entropy−2log(5.80/3.60)]); rare tail C0^m exp(−c_tau N u m) remains negligible in fixed Heisenberg bands. Finite constants and polynomial factors absorbed for sufficiently large N,m. Therefore the SAME selected unrestricted physically near-reversed Gabor pairs satisfy eventual absolute upper **exp(−0.16 m)**, strengthening exp(−m/12). The rest of the Gabor pair interference and BGS remain open.

## Reproduction
Use Python 3, mpmath and python-flint 0.8.0. Let R be exact source repo checkout; put the package in a working directory:
```sh
python verify_sources.py --repo "$R"
python arb_reversal.py >outputs/full.normal.json
python -O arb_reversal.py >outputs/full.optimized.json
cmp outputs/full.normal.json outputs/full.optimized.json
python arb_reversal.py --precision 384 >outputs/full.high.json
python compare_receipts.py
python -O compare_receipts.py
python literal_flow.py >outputs/literal.normal.json
python -O literal_flow.py >outputs/literal.optimized.json
python literal_flow.py --bits 1024 >outputs/literal.high.json
python compare_literal.py
python -O compare_literal.py
```
Original author source rerun is a separate diagnostic. All source hashes checked against exact baseline and worktree before/after. New code contains no numerical trust in Newton convergence without interval check, no assumed root support, and no reconstruction of unavailable raw historical witnesses. No repository write during audit.
