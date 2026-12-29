# TRACE992: independent full directed compressed long-cut matrix and forward-only tail
Public baseline `338d975d10d1cc4db1eef25feea21375fea876f5`, tree-equivalent local `e988d6885af71e3d82a40825bf3fbf7c61a4c355`, tree `8379944997b9d16f9054417380b181e522171a30`. Source theorem `mathematics/fixed-map/native_finite_long_cut_certificates.md`; literal N=41 map, tau=10^-80, h=40, B=8, cut lag4, q=21, anchors51 and72. Selected **finite** connected long cut only; not full unmarked V_N, CUE discrepancy, growing-N Heisenberg law or general sign theorem. No repo write, no new analytic Lean proof.

## Independent directed actual central matrix calculation
- No archived matrix entries, rational fixed-point recurrence, NumPy BLAS, or historical scalar table imported. Exact modular chirp completion from physical bare source coefficients ((-3,2,-3)/8) mod41, then actual directed 41x41 bare powers (8405 entry tests including fifth scalar power). Each scalar gauge cancels in paired conjugate replica. This verifies consistency with the exact analytic Gaussian completion (intervals containing zero alone are not equality proofs).
- Independent direct/crossed origin-fiber basis: (d,d,0,0) for d mod41 and (d,0,0,d) for d≠0; dimension81, order different from historical interlacing. Derive affine phase under common row/column translates s,t, since quadratic shared shifts cancel in each paired leg. Two nonzero residues: phase constant under both shifts iff both exact affine coefficients vanish mod41; projection then gives ζ^e/41, otherwise exact zero. One zero residue: identity leg imposes t−s=d and second coordinate consistency, remaining common shift character must vanish; same ζ^e/41 factor. Both zero identity. Integer histogram controls on 13,225 deterministic sampled residue/label pairs explicitly sum translation charges and confirm exact cancellation. All 25 actual 81×81 uniform-origin blocks newly constructed with directed roots of unity and exact modular tests.
- Formal inverse f(z)=(I+C_1 z+...+C_4 z^4)^−1 by direct directed acb multiplication; G(z)=(1−z^5)f(z). All 40 coefficient matrices. Independently evaluate every true chronological lower-block Toeplitz inverse coefficient residual by grouping actual periods in the original recurrence. The exact formal inverse identity and source period-five structure prove its equality (directed zero residual checks verify arithmetic), not an unjustified assertion of exact equality from small numerical residuals.
- Connected whole/isolated weights are (h−n)−5 max(B−n,0). Short cut exact subtraction uses the SAME complete G and isolated G_B as source; all 40 cross-block positions / 5300 ungrouped chains. **Opposite parenthesization** from historical fixed-point replay: group the right arm C_lag times B_jv by left extent and total residue, then multiply each left residue group. Thus independent arithmetic association, not reused original rounded matrices. Source nonuniform fibers −20 trace correction and exact offdiagonal invariant-line identities retained; exact full table derived by five tr products for each pair. Both 256-bit and 512-bit acb recomputation of all 25 entries overlap. Normal/-O256 bytes identical. Table real directed intervals include the source exact offdiagonals −4 and −804.
- Bare rational transverse contraction (actual full 25 table) at 512 bits:
  8.987799601633851570245835369026344528793800562509435331666734255497126414736751118176... ±5.44e−136.
  The original printed interval [8.987799598186,8.987799605081] is independently restored with room. The literal difference is dominated by the explicit analytic transfer bound below, not by interval-matrix precision.

## Independent clipped cubic and actual forward-only unbounded aperture
For clipped sample j, alpha=8πj/41, evaluate Ψ(j/L)=∫_1^2 [(1−χ(u))u^-3] sin(alpha u)du + ∫_2^∞ u^-3 sin(alpha u)du. On each interval cell, 1−χ(1+v)=η(v)/(η(v)+η(1−v)) is monotone, so exact directed endpoint hull encloses it; hull u, multiply interval sin(alpha u), and multiply cell length. No interpolation error assumption, no point-sample cancellation, no cutoff singularity division (endpoints 0,1 evaluated exactly). Tail by two integrations by parts:
[
\int_2^\infty u^{-3}\sin(\alpha u)du={\sin(2\alpha)\over8}+{\alpha\cos(2\alpha)\over4}-{\alpha^2\over2}(\pi/2-\operatorname{Si}(2\alpha)).
]
Directed Si entire alternating series, terms k=0..79, omitted remainder ≤12^161/(161·161!) for all 0<2alpha<12; subsequent alternating magnitudes decrease. Complete cell counts explicitly checked, no floating quadrature. Coarse 32768 and refined 1048576 cells per sample, eight samples (8,388,608 directed interval cells in refined computation), streaming memory. Refined endpoint intervals retained separately from printed ball display.

For forward-only all m≥41, independently evaluate actual infinite tail corrections rather than solely the historical .6 coefficient inequality. Let (mu=d(1-\chi)) positive probability on [1,2], (omega=2\pi/L). For any s>0, (Psi_v(s/L)=\operatorname{Re}[e^{i\omega sv}\int_0^\infty(v+iy)^{-3}e^{-\omega sy}dy]) by contour rotation (analytic integrand, decaying upper quadrant, sine is imaginary part of original Fourier integral). Summing the mod-five differences under this integral gives
[
S_{a,d}=\sum_{j\ge0}(\Psi((a+5j)/L)-\Psi((a+d+5j)/L))
=\operatorname{Re}\int_1^2\int_0^\infty
{w^a(1-w^d)\over(v+iy)^3(1-w^5)}dy\,d\mu(v),\quad
w=e^{i\omega v-\omega y}.
]
Uniform denominator (|1-w^5|>.15): θ=5ωv∈[40π/41,80π/41], cos≤0 until 3π/2, afterward sin magnitude≥sin(2π/41)>.15. Geometric partial sums are uniformly bounded, and e^(−ωay) integrable; dominated convergence justifies summation. Tail y≥6 bounded by (2e^{-6\omega a}/(.15\omega a)). On each finite two-dimensional box use directly directed acb interval integrand, exact Stieltjes mass from difference of endpoint η ratios, and y cell length, then add symmetric analytic tail. No derivative-density approximation. Coarse 128×512 and refined 1024×2048 cells (2,097,152 refined vertical cells, ten corrections per cell).

For anchor b, removing m≤40 removes negative s=m−b, thus forward base a_p equals full-line residue c_(p−b) plus the positive-tail residue starting at smallest a≥b−40 with a≡b−p mod5. Contrasted residue a_p−a_(p−1) is full-line difference plus S_(a,1) if a is not the final element of the five consecutive starts, otherwise −S_(b−40,4). The exact full-line Poisson c=(0,2b0,b0,−b0,−2b0), b0=2π³/(5L²), retained from source. This yields a complete actual forward contrasted five-vector at each anchor and exact zero sum by cyclic differences. Thus exact additive offdiagonal subtraction applies even to the asymmetric forward base. Direct full 25-table bilinear contraction and source adjusted diagonal contraction separately enclose the same value.

## Rigorous actual literal transfer radius (independent conservative generic)
FM001 bound ||A_N||≤2 gives ||U−M||≤82τ and ||W−W0||≤328τ=δ. The source generic estimate is valid: let each raw/unreduced base absolute mass≤M and first absolute physical clock moment≤J. Terminal norm x=4M² and perturb coefficient dx=4(2MJ+21M²), by telescoping each unitary power (also negative powers). Whole chronological projection product difference ≤h(h−1)δ and rank difference ≤2h rankD, so whole trace bound 2h rankD (dx+x h(h−1))δ; isolated sums analogous. For short term Tr X C G E G_B C*, synthesis HS norm √(h rankD), perturb ≤(h−1)δ√(h rankD), ||G||,||G_B||≤2 by accretivity, inverse perturb ≤2h(h−1)δ, ||E||≤r, ||E−E0||≤r(r+1)δ/2 by lag sum. Telescoping costs exactly the implemented generic bound:
[
h\,\mathrm{rank}D[4r\,dx+x(8r(h-1)+8rh(h-1)+2r(r+1))]\delta.
]
We use the **generic rigorously valid** radius **1.02096785664e−67** for rational, **1.2260921156352e−65** clipped, **3.651223661568e−40** full/forward, with outward arithmetic. The historical smaller rational transfer margin 2.721e−69 is **not independently re-established by this generic derivation**; no contradiction claimed, since a sharper route might be available. All original interval/sign theorems survive under this more conservative radius, so no weakening of their conclusion. New sharper interval uses only verified generic radius.

Absolute physical/unreduced clock masses/moments independently checked: rational weight sum=240 before normalization, M=1,J≤93. Clipped ≤21 terms each |Ψ|≤1/2, anchor+10≤82, so M≤11,J≤902. Whole profile: on (0,1], direct four η derivative bounds 1,8,300,20000 by sup y^k e^-y=(k/e)^k and strict rational e>2.718; denominator η(v)+η(1−v)≥e^-2>1/8, quotient product recurrence gives χ derivative caps24,960,62500,6e6. Leibniz for f=(1−χ)u^-3 on [1,2] and exact tail derivative on [2,∞) gives ||f^(4)||_1<1e9; cutoff smooth/flat endpoints. Four IPB gives |Ψ(s/L)|≤1e9·11^4 |s|^-4 for nonzero integer s, and Ψ(0)=0. Sum positive tail series by integral comparisons (ζ3≤1.5, ζ4≤4/3): M<6e13, J<5e15 using anchor≤72. Restricting to forward aperture cannot increase either absolute bound. No replacement by reduced residue mass or unsupported sign-sensitive moment estimates.

## Completed strict finite literal intervals
All intervals below already include conservative proved raw-clock literal perturbation; exact endpoints in outputs/redecision.normal.json:
- Rational transverse: [8.98779960163385157024583536902634452879380056250943533166673425549, 8.98779960163385157024583536902634452879380056250943533166673425550].
- Refined clipped residues: c1∈[.263137048627357,.263139138825403], c2∈[.130713110204719,.130715142762238].
- Clipped cubic transverse [1120.118138935955,1120.204841753309], clipped full-q [−2240.755537583131,−2240.650924943723], raw selected finite cut.
- All-integer cubic transverse [901.810479362045,901.810479362046], full-q [−1803.928463795883,−1803.928463795882], separate optional aperture.
- **Forward-only with no upper clip**, actual directed Stieltjes/vertical-ray evaluation [−1939.295681919343,−1848.364338006263] full-q, a substantial strict strengthening of prior coarse <−160 sign. This is still only selected N41 finite cut.
Two exact-source directed table precisions, normal/-O identical at base precision; independent coarse/refined quadrature grids and direct full-table/adjusted-diagonal contractions overlap. Exact source manifest pins 12 files and actual baseline registry. Corrupt chirp, missing crossing, wrong inverse recurrence, incomplete cubic cell, incomplete forward cell, corrupted cubic/forward/table receipt and source digest all reject. No old scalar interval authority substitutes for actual fresh matrices or tail integrals.

## Reproduction
Use Python 3 and python-flint 0.8.0. Let R be exact source checkout; in clean working copy with outputs directory:
```sh
python verify_sources.py --repo "$R"
python arb_longcut.py >outputs/table.normal.json
python -O arb_longcut.py >outputs/table.optimized.json
cmp outputs/table.normal.json outputs/table.optimized.json
python arb_longcut.py --bits 512 >outputs/table.high.json
python arb_cubic.py >outputs/cubic.normal.json
python -O arb_cubic.py >outputs/cubic.optimized.json
python arb_cubic.py --bits 256 --n 1048576 >outputs/cubic.high.json
python arb_forward.py >outputs/forward.normal.json
python -O arb_forward.py >outputs/forward.optimized.json
python arb_forward.py --nv 1024 --ny 2048 --bits 224 >outputs/forward.high.json
python strict_redecision.py >outputs/redecision.normal.json
python -O strict_redecision.py >outputs/redecision.optimized.json
```
Matrices regenerated from exact modular source formulas in seconds/minutes; no large serialized matrices needed. All original analytic scope and assumptions retained.
