# Harmonic mixed-tensor kinetics: power-growing Haar degree and relative genus below exponent 1/10

**Registry:** BGS-TRACE-1783. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new native weak-strength theorem, requiring independent review.** Retain the actual score, 41-adic cover, ordinary Weyl balanced moment, and compatible deck endpoint of `heisenberg-strong-growing-genus.md` (SHA 251890eba1ab54145518fa630fdae6728845b0ac2eb022f65af89dce5472f5f9), `heisenberg-adaptive-kinetic-block.md`, and `heisenberg-commutator-adaptive-corridor.md` (SHA 79c112c818673c1d8b20be35c5de0bde610d78e74bfcfbd4ac0a771eced95cea). This establishes a wider genuine triangular weak dimensionless-strength window. It does not assert unrestricted strength, infinite fixed physical coupling, or unaveraged pin BGS. The new mechanism is orthogonal reduction by all zero-Bell contractions and a block length specific to the **harmonic degree**, not a new randomization or an assumed representation-classification estimate.

## 1. Statement

Put N=41^n, r=r_N≥1 integral, β=β_N real nonzero, X=Nβ². Suppose
\[
 X\longrightarrow\infty,\qquad Xr^4=o(\sqrt N),\qquad
                         Xr^3(1+n)^2=o(\sqrt N).                            \tag{1}
\]
All conclusions of the previous exponential compatible-deck moment theorem hold under (1), with absolute c,C>0 independent of r,N,h,m. In particular for every m≥1 and compatible h,
\[
 \boxed{\|\mathcal M_{h,m}^{(r)}-P_{N,r}\|_{2\to2}
               \le C\exp[-c\beta^2(m-1)].}                                \tag{2}
\]
Here P_{N,r} is the ordinary Haar projection, not a rescaled trace. At m≥aN, ordinary superoperator trace norm obeys N^{2r}C_a e^{-c_aX}, and consequently tends to zero faster than any power of N if the additional condition r log N=o(X) holds. The relative matched-distinct-index entry and individual Weingarten genus recovery of `heisenberg-strong-growing-genus.md` and `adjacent-genus-individual-recovery.md` hold with unchanged estimates and additional condition (r+G)log N=o(X). In particular for r=G=floor(N^γ), X=N^u, it suffices to take
\[
              0<\gamma<u,\qquad u+4\gamma<1/2.                              \tag{3}
\]
Thus every fixed γ<1/10 permits power-growing r **and** individually resolved genus G at the actual compatible Heisenberg clocks. Example γ=1/11, u=1/10 satisfies u+4γ=51/110<1/2. This improves the previous 1/16 sufficient exponent. No optimality claim.

## 2. Exact harmonic reduction without highest-weight classification

Write H=C^N and K_d=H^{⊗ d}⊗bar H^{⊗ d}, unitarily identified with the normalized Hilbert--Schmidt degree-d fibre, and ρ_d(U)=U^{⊗d}⊗bar U^{⊗d} (the vectorized balanced adjoint). For d=0 use the trivial one-dimensional representation. As in the previous Bell argument, let Ω=N^{-1/2}∑_a e_a⊗bar e_a. For each left/right pair i,j, define the isometry
\[
 E_{ij}:\mathcal K_{d-1}\longrightarrow\mathcal K_d
\]
which inserts Ω in those slots and retains the other left and right slots in their natural order. It exactly intertwines ρ_{d-1} and ρ_d because (U⊗bar U)Ω=Ω for every unitary U. Its range projection is precisely P^0_{ij} of the previous Bell theorem. In particular E_{ij}E_{ij}^* commutes with the full unitary group representation, as does its adjoint contraction. Define
\[
 \mathcal H_d=\bigcap_{i,j}\ker E_{ij}^*
               =\bigcap_{i,j}\ker P^0_{ij},\qquad
 \mathcal L_d=\mathcal H_d^\perp=\sum_{i,j}\operatorname{ran}E_{ij}.          \tag{4}
\]
These are orthogonal reducing subspaces for ρ_d. There is no assertion that the many P^0_{ij} commute with one another. The sum of their ranges need not be orthogonal. The following construction avoids any loss from such overlap.

Let E be the row map from the orthogonal direct sum of d² copies of K_{d-1} to L_d that adds the d² insertions E_{ij}. It is surjective by definition and intertwines the direct sum representation with the restricted representation on L_d. Since finite-dimensional, EE^* is strictly positive on L_d. Its inverse square root commutes with that restricted representation by functional calculus. Thus
\[
 J_d=E^*(EE^*)^{-1/2}:\mathcal L_d\longrightarrow
                       \bigoplus_{i,j}\mathcal K_{d-1}                     \tag{5}
\]
is an isometric group intertwiner, J_d^*J_d=I_{L_d}. Its inverse-image conditioning is irrelevant: the intertwiner used below is exactly isometric. For any finite weighted sum or group integral A_d=∫ρ_d(U)dν(U) (complex measures allowed), and the identical measure at degree d−1,
\[
 J_d A_d|_{\mathcal L_d}=(\bigoplus_{i,j}A_{d-1})J_d,
 \quad \|A_d|_{\mathcal L_d}\|\le\|A_{d-1}\|.                              \tag{6}
\]
In particular this applies to A_d equal to the difference between the true compatible-deck averaged group representation and the Haar averaged group representation, since the *same actual underlying matrix law* is used in each balanced degree. There is no d² factor. Each term preserves H_d and L_d, so the complete moment difference norm is the maximum of the two restrictions. Recursive use of (6) reduces this norm to its maxima on the harmonic spaces H_s for s≤d, and the degree-zero difference (which is identically zero).

The complexified Lie differential C_A=[∑_{i=1}^d A^{[i]},·] in normalized operator notation also preserves H_d and L_d, by differentiating real unitary intertwiners at the identity and complex linear extension. Its adjoint C_{A^*} preserves them too. Thus all C_v, all bare D=ρ_d(M_N), all G_j, the actual pointwise score exponentials and deck endpoint ρ_d(W_{Jh}) preserve the harmonic fibres. The full **weighted Fourier cover** restricted to vector-valued functions taking values in H_d is reducing for T, exactly because its Fourier coefficient matrices are products and linear combinations of these fibre-preserving maps; the coefficientwise orthogonal projection onto H_d commutes with T, base P/Q, and the deck translation. This holds before any fibre-average or spectral comparison. On ordinary real base the restricted operator remains unitary. Consequently every previously proved degree-d raw renewal and transfer-block estimate is valid on this restricted space with its same degree-tracked constants, without any error from compression. We will not require a separate representation-theoretic Casimir classification or a joint diagonalization of harmonic constituents.

## 3. Native homogenized spectral gap proportional to harmonic degree

Use the actual c_v>0, c_*=∑c_v=σ_g²/2, R_N(a) and exact ρ_*<1 from `growing-degree-sharp-haar-gap.md` §§2,4. The one-body rate λ_*=2c_*(1−ρ_*) is bounded below by the previously certified positive constant. Its complete orbit bounds give at additive order p^s, s≥2, |R_N(a)|≤17p^-floor(s/2), and at all a≠0 the upper bound R_N(a)≤ρ_*. At zero R_N(0)=1. As before put S_n=floor(n/3), K_n=(Z/N)^2[p^{S_n}], b_n=17/p^floor((S_n+1)/2)=O(N^-1/6), δ_n=|K_n|/N≤N^-1/3; η_N=O(((1+n)/N)^1/4) is the same-side complete mixed-Weyl norm. The already proved operator inequalities on K_d are
\[
 \begin{split}
 c_*^{-1}\bar G_{N,d}&\ge2dI-2d(d-1)\eta_N I-2\sum_{i,j}V_{ij},\\
 V_{ij}&\le b_n I+\rho_*P^{K_n}_{ij}+(1-\rho_*)P^0_{ij},\\
 \sum_{i,j}P^{K_n}_{ij}&\le[d+d(d-1)\delta_n]I .
 \end{split}                                                               \tag{7}
\]
The final inequality is the exact shared-left Bell rank-overlap argument, with all spectators allowed and no simultaneous chart diagonalization. Each P^0_{ij} vanishes on H_d by (4); no invariance of the higher P^{K_n}_{ij} on H_d is needed for their quadratic form bounds. Inserting (7) for any unit harmonic X gives
\[
 \begin{split}
 \langle X,\bar G_{N,d}X\rangle
 &\ge 2c_*\{d-(d-1)d\eta_N-d^2b_n-\rho_*[d+d(d-1)\delta_n]\}\\
 &\ge \lambda_*d-Cd^2N^{-1/6}.                          
 \end{split}                                                               \tag{8}
\]
This is the decisive stronger growing-gap estimate, compared to the old uniform λ_*−Cr²N^-1/6 on the entire degree-r Haar complement. It uses no unknown opening/hypothesis. From (1), r=o(N^1/8), hence r N^-1/6→0 and (8) gives
\[
 \bar G_{N,d}|_{\mathcal H_d}\ge (\lambda_*/2)d I\quad(1\le d\le r)          \tag{9}
\]
for every sufficiently large tower level, uniformly d. If H_d is zero, the restriction is vacuous. Haar-invariant vectors in positive harmonic degree would have C_v X=0 for all v and hence bar G X=0; (9) excludes them. Therefore the Haar average restricted to H_d is zero, not merely small. All trivial components at original degree r occur on the recursively retained degree-zero part in (4)–(6), in the sense that their contribution to the moment difference is identically zero. No multiplicity statement is used.

## 4. Degree-dependent kinetic time, with a common feasible arithmetic block length

For each d≤r, the previously proved commutator-adaptive equation (6), restricted to the harmonic fibre, is
\[
 \|x_j-e^{-j\beta^2\bar G_{N,d}}D^j\|\le C\{d^2\beta^2+jd^3|\beta|^3
   +j\beta^4d^3 L+j\beta^2d^2[A_N(L)+B_N(L)]+\beta^2d^2L\}.                 \tag{10}
\]
Here x_j=P T^j P on the harmonic fibre, with P the base Fourier zero projection; A_N(L)=O(L^-1/5+(1+n)^2√N/L), B_N(L)=O((N/L²+(1+n)/L)^1/4) hold for every translated consecutive L≤P_n=5N/41. The commutator-adaptive source proves the contractive splitting error O(β^4 d³L²) per block from the exact collective Lie commutator and positivity, with no smallness of the product norm needed. The native renewal error is uniform for all time j with d|β| small; (10) has no total kinetic time restriction. The harmonic compression inherits these statements by the reducing property proved above.

For H_d nonzero use **its own** kinetic time
\[
                  j_d=\Big\lceil\frac{C_*}{\beta^2d}\Big\rceil,              \tag{11}
\]
where fixed C_* is sufficiently large, determined only by λ_*. This is shorter than the previous uniform 1/β² time on high harmonic levels. Under (1), β²r→0, so j_d→∞ uniformly d≤r, and j_d≤(C_*+1)/(β²d) eventually. At (11) the comparison operator in (10) has norm ≤e^{-C_* λ_*/2} by (9) and unitary D. The error is bounded uniformly across d≤r by a fixed constant times
\[
  r^2\beta^2+r^2|\beta|+\beta^2r^2L+r[A_N(L)+B_N(L)].                       \tag{12}
\]
For example the third term of (10) at j_d becomes O(β² d² L), the fourth O(d(A_N+B_N)); the first remains d²β², and the second O(d²|β|). This is the reduction of one degree factor in each long-time error, not neglect of an end-block cost. The end block still costs β²d²L, which is covered by (12).

Set
\[
 H=\sqrt N\max(r^2,r(1+n)^2),\quad U=\frac{N}{Xr^2},\quad
                             L=\lceil\sqrt{HU}\rceil .                     \tag{13}
\]
Then H/U=max(Xr^4/√N, Xr³(1+n)^2/√N)→0 by (1), H→∞, and U/N=1/(Xr²)→0. Hence H≪L≪U and eventually L≤P_n, with β²r²L=L/U→0. Also (1) gives r=o(N^1/8), so
\[
 \begin{array}{ll}
 r(1+n)^2\sqrt N/L\le H/L\to0,&
 r L^{-1/5}\le N^{-1/10}r^{3/5}=o(N^{-1/40}),\\
 r^4 N/L^2\le(H/L)^2\to0,&
 r^4(1+n)/L\le r^2(1+n)/\sqrt N\to0 .
 \end{array}                                                               \tag{14}
\]
The bottom two inequalities are the fourth powers of the mixed-pair error contributions. Together they give r(A_N+B_N)→0. Finally r²|β|=(Xr^4/N)^{1/2}→0; β²r² then also goes to zero and r|β| is small as required. Thus every term of (12) goes to zero uniformly d≤r. There is no need to let L or the constants depend on the Haar multiplicity or irreducible dimensions.

## 5. True full-cover power tiling on each harmonic level

The earlier full P/Q block proof applies on H_d with Haar projection zero. For ζ=d|β|≤b_0 its weight-space decomposition A=P T P, B=P T Q, C'=Q T P and F=Q T Q obeys ||B||+||C'||≤Cζ and ||F||≤q<1. Ordinary-base unitarity gives ||P T^j P||≤1 for all j. First-Q/first-P visit identities give the uniform off-diagonal block bounds O(ζ), Q-Q O(q^j+ζ²); the same proof is valid restricted to H_d because the harmonic projection commutes with every coefficient operator and base P/Q. In particular the full power norm is uniformly bounded in j, including end blocks. At j_d of (11), (9)–(14) imply the P-P norm ≤e^{-C_*λ_*/2}+o(1)<1/3 for large N. Mixed bounds are o(1) uniformly d≤r, and Q-Q is o(1) as j_d→∞ uniformly. Hence the full actual restricted operator obeys
\[
             \|T_d^{j_d}\|\le1/2,
 \qquad \|T_d^j\|\le C\quad(j\ge0).                                       \tag{15}
\]
This is contraction of the actual weighted transfer, not of a product of conditioned channels. Tiling powers by j_d yields
\[
 \|T_d^j\|\le C 2^{-\lfloor j/j_d\rfloor}
                   \le C'\exp(-c\beta^2 d j),                             \tag{16}
\]
with absolute positive c,C' since j_d≤(C_*+1)/(β²d). The same first weighted one-step factor e^{-|k|∞/20} used in the existing true-deck partial trace proof controls the full base-diagonal summation. For the normalized Fourier embedding ι_k and the exact deck endpoint operator D_h, the prior identity is M_{h,m}^{(d)}=∑_k ι_k^* T_d^m D_h ι_k on the harmonic fibre. The deck operator acts **first on the column** (as a unitary internal matrix and a scalar phase, preserving its base index); no commutation with T_d is used. Its first weighted transfer factor T_d D_h ι_k has norm ≤C e^{-|k|∞/20} by the dimension-independent ζ-small score multiplier bound and the bare weight ratio. Apply T_d^{m−1} to this factor, then ι_k^*, and sum over k. The total factor ∑_{k∈Z²}e^{-|k|∞/20} is a fixed finite constant. The exact vector-valued compatible fixed fibre trace identity uses this summation with the already established normalization; restricting internal fibre by the commuting harmonic projection commutes with the summation. Thus the actual harmonic degree-d conditional map obeys
\[
 \|\mathcal M_{h,m}^{(d)}|_{\mathcal H_d}\|
                       \le C''e^{-c\beta^2 d(m-1)} .                       \tag{17}
\]
This is uniform in every compatible deck h and all integers m≥1 and uses no N^{2d} internal dimension factor. Because Haar vanishes on H_d, it is the harmonic moment difference bound. Finally apply the maximum-norm recursion (6), starting with trivial degree-zero difference zero, to obtain (2) at original degree r. Although (17) is faster on high harmonic components, (2) uses the slowest d=1. The proof does not identify all harmonic multiplicities or assert they are orthogonal insertion images; their upper norm estimate comes solely from the isometric intertwiner (5).

## 6. Strong and relative genus transfer, exact scope

Uniform norm (2) is precisely the needed conclusion of the prior strong Heisenberg theorem. Its ordinary superoperator trace-norm conversion uses dimension N^{2r} (not normalized trace), hence needs r log N=o(X) for a vanishing bound. Entry errors for distinct-index matched Haar monomials are ≤C_a e^{-c_aX}, with the same exact normalized Hilbert--Schmidt entry representation; no degree-dependent multiplicity enters (2), and no new entry normalization is used here. The exact Haar leading scale N^{-r-|π|} with p0≥1, Nissim's monotone-path coefficient bound and the verified positive adjacent-genus recurrence are unchanged. The latter resolves the individual G-th nonzero coefficient via the same relative residual inequality of the earlier proof, with non-Haar contribution bounded by C_a e^{-c_aX}N^{2r−1+2G} and Haar tail ratio x_N/(1−x_N), x_N=C_W r³/N². Under (1), r=o(N^1/8) so x_N→0; under (r+G)log N=o(X) the first term tends to zero. This applies to the actual same-return conditional matrix moments only, not to an arbitrary signed cancellation or the deterministic pinned trace.

For polynomial parameters (3), r^4X/√N and r³X(1+n)^2/√N tend to zero; (r+G)log N=o(X) follows from γ<u. Such u exists for every γ<1/10. No assertion for larger exponents, no fixed physical t asymptotic, and no implication for the pinned local point process is made.

**Audit and Lean boundaries.** The new analytic points are the exact group intertwiner and polar isometry (4)–(6), invariant harmonic transfer, proportional gap (7)–(9), the degree-adjusted kinetic estimates (10)–(14), and the dimension-independent norm recursion after actual power tiling. The inherited native arithmetic, renewal, true deck summation, and Nissim graph sources are used at their precisely established hypotheses; they are not re-proved in this note. Appropriate finite replay should explicitly realize shared-slot insertion maps, verify the polar isometry/intertwining at small N,d including overlapping ranges, check group and Lie preservation of their harmonic subspaces and gap from a controlled positive weighted Weyl average, and test the rational exponent inequalities. A narrow Lean gate may formalize the exponent or elementary isometry identity, not the entire analytic transfer or invariant harmonic tensor argument. All must be independently reviewed before promotion.
