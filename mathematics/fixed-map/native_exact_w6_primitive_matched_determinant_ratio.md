# Exact native W6 primitive determinant product and evaluated all-degree matched ratio kernel

**Stable claim:** BGS-TRACE-1208

Original literal U_N, N=41^n, τ=10^−80, zero characteristic, exact W6 physical Fresnel contour coefficients (not corrected B_N). We prove an exact primitive Fredholm factorization of the physical characteristic polynomial as an analytic germ and evaluate its all-degree **identical-primitive multiplicity-matched** determinant-ratio contribution at microscopic offsets. For |A|,|B|,|C|,|D|≤e^−a/N (a>0 fixed) and |A−C|+|B−D|≤M/N, its matched projection is
   R(A,B,C,D)(1+O_{a,M}(1/N)),
   R=(1−AD)(1−BC)/[(1−AB)(1−CD)].                       (1)
This is the rigorous entire diagonal matched ratio, not equality to the total physical center-averaged determinant ratio. No independent orbit phase average of the actual map is performed. Off-diagonal primitive action differences still require control. Include exact odd-N Riemann–Siegel seam bookkeeping at the universal rational kernel, and a precise reason (1) cannot simply be passed through half-degree projection.

## 1. Actual exact W6 primitive Fredholm determinants

Use exact odd-sector identity odd_trace_and_algebraic_rigidity.md (7.8),(8.5),(9.2)–(9.6), Gaussian cocycle and modulus (GC) (4.8),(5.11), and TRACE625 W6/TRACE827 (1). For genuine geometric primitive orbit γ of period d with lift x_j=(q_j,p_j), x_d=x_0+n, let
   T_{γ,N}=ζ_N^d (-1)^{n_q n_p}e(N S_d) λ^{−d/2} K_h(x_{d−1})⋯K_h(x_0),
where h=(2πN)^−1, S_d=Σ_{j=0}^{d−1}F(q_{j+1},q_j)−n_p(q_0+n_q/2) is the exact sector critical action of source (9.3); e(u)=exp(2πiu); ζ_N per-step scalar exactly as (7.8); K_h is the exact trace-class centered edge kernel of GC, all original phases retained. Each repeated primitive lap has the **same** torus edge kernel by GC deck invariance, and its exact winding-corrected phase multiplies.

Here is an explicit repetition phase verification. Let N_j=Σ_{r=0}^{j−1} L^{rd} n, N_0=0, so the k-lap winding is N_k and at edge i of lap j the integer shift is L^i N_j, with successor shift L^{i+1} N_j. Applying exact deck law (9.2) on each edge telescopes the lap's action correction to
 (L^d N_j)_p(q_0+n_q)−(N_j)_p q_0
 + [(L^d N_j)_q(L^d N_j)_p−(N_j)_q(N_j)_p]/2.
Sum j=0,…,k−1, use L^d N_j=N_{j+1}−n, and subtract the k-lap boundary term in S_kd versus k times primitive boundary term. Expanding gives exactly
   2(S_{kd}−k S_d)=Σ_{j=1}^k [n_q(N_j)_p−n_p(N_j)_q].
Since L≡I mod2, N_j≡j n mod2, every summand is even. Therefore S_{kd}−k S_d integer, and e(N S_{kd})=e(N S_d)^k for integer N. Winding sign (-1)^{(N_k)_q(N_k)_p}=(-1)^{k n_q n_p}. The scalar ζ_N^m is per-step by exact trace (7.8), and contour prefactor λ^{-m/2} also multiplies. Thus each rooted repeat is exactly Tr T_{γ,N}^k, including transverse component; cyclic reroots have the same trace of every power (and no determinant ambiguity by the log germ). In particular
   p_m=Tr U_N^m=Σ_{d|m} Σ_{γ:|γ|=d} d Tr T_{γ,N}^{m/d}.  (2)

GC rank-one/ground splitting gives a dominant scalar of Tγ of absolute size ≤Λγ^−1/2 exp(Cd/N²) (Λγ unstable multiplier, ≥5^d), and uniformly bounded normalized rank-one trace norm; transverse has trace norm ≤C λ^−d/2 .174^d and all mixed products exactly zero. GC (8.6),(9.5),(9.6) real log modulus error O(d/N²), the geometric Gaussian ground multiplier Λγ^−1/2, justify these bounds. Hence
   ||Tγ||_1 ≤ C Λγ^−1/2 exp(Cd/N²)=:C ργ,
   |Tr Tγ^k|≤C Λγ^−k/2 exp(Ckd/N²) for all k≥1.
For the power inequality use GC (5.7),(5.10),(5.11) explicitly: |γ_h−1|<.0002, ||B_h||<.174 and ||B_h||_1<.209 uniformly each step. With α the normalized ground eigenvalue of Tγ, |α|≥λ^−d/2(.9998)^d, ||B_γ||≤λ^−d/2 .174^d≤|α|(.174/.9998)^d, and ||B_γ||_1≤(0.209/.174)|α|(.174/.9998)^d. Then |Tr B_γ^k|≤1.202|α|^k(.175)^{dk} by one trace norm and k−1 operator norms; mixed products of rank-one and residual vanish exactly. The rank-one kth trace α^k and GC (9.6) |α|=Λγ^−1/2 exp(O(d/N²)) prove the displayed bound without C^k loss, including small d. Independently ||K_h(x)||≤1+10^−4 from GC (4.7) and ||K_G||=1, giving ||Tγ||≤(.415)^d. All constants uniform d,N large.

Since primitive count O(λ^d/d), absolute convergence near zero of the trace expansion and Fredholm logs follows by these exponential bounds; (2) and log det series then give exact analytic germ
       D_U(z)=∏_{γ primitive} det(I−z^{dγ} T_{γ,N}).      (3)
This is actual physical D_U, finite self-inversive polynomial after analytic continuation, not replacing it by a corrected outer determinant. No claim absolute convergence of the one-sided pseudo-orbit sums near physical radius is needed.

## 2. Exact all-degree matching and uniform microscopic evaluation

For each γ introduce a formal phase marker ξ multiplying its **entire** monodromy (all transverse eigenvalues). Positive numerator/denominator ratio as function of marker
 F_γ(ξ;A,C)=det(I−C^d ξ Tγ)/det(I−A^d ξ Tγ)
          =Σ_{k≥0} f_{γ,k}(A,C) ξ^k .
Negative ratio uses conjugate coefficients with variables B,D; denote f^*_{γ,k}(B,D)=overline{f_{γ,k}(bar B,bar D)} (analytic in B,D). Formal projection to equal marker degree per primitive γ is exact and preserves center-phase total Fourier degree. The full matched term (defined first as finite-degree/germ coefficientwise contraction of (3) ratios) is
    Z_match(A,B,C,D)=∏_γ [Σ_{k≥0} f_{γ,k}(A,C) f^*_{γ,k}(B,D)]. (4)
No physical uniform marker distribution claimed; this selects a specified diagonal subset, including all repetition multiplicities and all transverse subdeterminants. A possible global phase z changes A,C by z and B,D by z^−1, cancels exactly under each γ equality.

From log Fredholm series, f_{γ,0}=1, f_{γ,1}=(A^d−C^d)Tr Tγ exactly. For large d use variable t=ρ_γ ξ at fixed small radius r_*>0 such that |ξ| ||Tγ||≤1/2 on its circle. Log ratio series and the inequality |X^k−Y^k|≤k|X−Y| for |X|,|Y|≤1 show |log F_γ|≤C|A^d−C^d| there, from ||Tγ||_1≤Cρ_γ and geometric powers. Thus Cauchy of F_γ−1 gives
   |f_{γ,k}|≤C |A^d−C^d|(ρ_γ/r_*)^k, k≥1.
For d≥d_0 fixed sufficiently large (N large), ρ_γ/r_*≤1/2 since Λγ≥5^d. Consequently paired k≥2 terms in (4) have sum O(ρ_γ^4 |A^d−C^d||B^d−D^d|). Finitely many small d handled by ||Tγ||≤.415^d, uniform trace norm, and fixed ξ circle radius e.g. 1.5; same bound with constant enlarged (ρ_γ bounded below for fixed d by fixed smooth map derivative upper). Thus product factors equal
  1+|TrTγ|²(A^d−C^d)(B^d−D^d)
     + O(ρ_γ^4 |A^d−C^d||B^d−D^d|).

Take |A|,…,|D|≤r=e^−a/N and close differences ≤M/N. Then |A^d−C^d|,|B^d−D^d|≤C_{a,M}(d/N)e^−ad/N. The stability determinant sum bound Σ_{γ:d} d Λγ^−1≤C yields absolute convergence of (4) (ρ² sums with e^−2ad/N beats exp(Cd/N²)) and quadratic log errors plus k≥2 terms sum O(N^−2): factor ρ_γ^4≤Λγ^−2 exp(C'd/N²), sum over γ by extra 5^−d and d factors. Each product factor minus1 is uniformly O(N^−2) since ρ² decays exponentially with d, so analytic log branch valid. Therefore
 log Z_match=Σ_d (A^d−C^d)(B^d−D^d) Σ_{γ:d}|TrTγ|²+O(N^−2). (5)

Use actual full W6 same-geometric ramp of complete_critical_clock_profile §3 (all m):
   D_d^full=d+O(d θ^d +d²N^−2 e^{Cd/N²}+N^−1 d³ b_0^d).
By (2) the primitive d component is d² Σ_{γ:d}|TrTγ|², and imprimitive contribution is at most C d 5^−d/2 e^{Cd/N²}: for a proper period j≤d/2 factor Λγ^−1 in |TrTγ^{d/j}|², use Σγ:j jΛγ^−1≤C and residual 5^{−(d−j)}, sum j≤d/2. Thus
 Σ_{γ:d}|TrTγ|² = 1/d + O(θ_1^d/d + N^−2 e^{Cd/N²} +N^−1 d b_0^d)
with θ_1<1, uniformly d,N. Multiplying by difference product ≤C(d/N)² e^−2ad/N and summing, exponentially decaying errors cost O(N^−2); the modulus correction costs O(N^−4 Σ_d d²e^−ad/N)=O(N^−1). Equation (5) becomes
  log Z_match = Σ_{d≥1}[(AB)^d−(AD)^d−(BC)^d+(CD)^d]/d+O(1/N)
               = log R(A,B,C,D)+O(1/N).
All products strictly inside unit disk. Since close offsets imply R uniformly bounded (denominator distances ≥c_a/N and numerator differs from denominators by O(1/N)), absolute error also O(1/N). This proves (1). On the positive-axis ratio specialization, this is an exact asymptotic for the same-primitive matched sector to all Taylor orders in microscopic source, not a diagonal Gaussian assumption. For TRACE765 corrected principal (or full ladder) Euler product, identical proof replaces W6 monodromy by scalar aγ or q-Pochhammer factors; exact Σγ Λ^−1 or Λ^−1/(1−Λ^−1)² =1/d+O(θ^d/d) gives O(N^−2) instead. But (3)–(5) directly use literal physical determinant and eliminate any corrected-to-physical coefficient transfer.

## 3. What exact Riemann–Siegel finite projection does, and odd-N seam

For arbitrary N-dimensional unitary D_U(z)=Σ_{j=0}^N c_j z^j satisfies c_j=c_N overline(c_{N−j}). In the center-averaged product of ratios, a given numerator pair (j,k) can be represented directly, or reflect both numerator coefficients to degrees (N−k,N−j) with exterior (CD)^N factor and swapped inverse numerator variables (C',D')=(D^−1,C^−1). Reflecting one numerator produces extra center Fourier factor z^±N, so identical-primitive matching vanishes in that mixed representation (matched internal total degrees balance exactly). Actual whole coefficient unchanged by any of these representations; the selected matched subset may depend on representation, so state it explicitly.

For the **universal rational reference** R only, elementary coefficient table in C,D:
 R_{00}=1/(1−AB), R_{jj}=(1+AB)/(1−AB) for j≥1;
 R_{j,j+1}=−A/(1−AB), R_{j+1,j}=−B/(1−AB); others zero.
Odd N=2n+1: use direct representation for max(j,k)≤n+1, reflected representation for min(j,k)≥n excluding the first, singly reflected elsewhere. This assigns every nonzero adjacent coefficient unambiguously; reflected coefficient R_{N−k,N−j} has the same interior/adjacent value, except diagonal (N,N) replaced by R_{00}. The resulting finite table equals exactly
     1 + (A−C)(B−D) (1−(CD)^N)/[(1−AB)(1−CD)],
the finite CUE ratio kernel (also immediate from hook orthogonality).
A naïve disjoint below/above-n split at odd N omits both nonzero adjacent entries C^nD^{n+1}, C^{n+1}D^n in R; it gives spurious extra (AD+BC)(CD)^n/(1−AB). Braun–Haake treats even N with explicit central terms; the coefficientwise seam assignment here explains the algebra for odd dimension. This is a **reference calculation only**: (1), uniform at close offsets, does NOT by itself transfer to these degree projections of the exact physical matched kernel.

Explicit projection caveat (no invented spectrum): at fixed m>n+1 the polynomial
  (1−T)^2(1−T')² Σ_{j=0}^{m−1}(TT')^j
has zero mixed derivative at T=T'=1, but projecting both degrees to ≤n first gives mixed derivative n²+(n+1)². Indeed all full second-difference rows j≤n−2 have zero derivative; the two truncated rows j=n−1,n have derivative −(n+1),n in each variable, respectively. Thus cutoff may amplify tiny microscopic offset factors and destroy cancellation. Also Cauchy projection onto coefficient degrees varies numerator phases around full circle, where close-offset bound (1) does not apply. Need a genuine coefficient-level projected matched error estimate AND unmatched orbit cancellation to conclude finite high-clock CUE. Neither is asserted. Unprojected mixed derivative simply recovers actual same-geometric repeat ramp, as expected.

## 4. Primary literature scope and present missing theorem

Gnutzmann–Altland, Universal spectral statistics in quantum graphs, PRL 93 (2004) 194101, arXiv:nlin/0402029 pp2–4, https://arxiv.org/pdf/nlin/0402029: exact passage from energy average to independent bond-phase averages uses rational independence of lengths; color-flavor transform applies under graph geometry and gap assumptions (their α<1/2 gap scaling, moderate bond length fluctuations, absence of multiple connections). Native split/ordinary positive transition gap meets classical mixing part, not independent bond phase averaging. Global center phase preserves all products with equal total Fourier degrees, does not enforce equality of each primitive multiplicity.

Braun–Haake, J Phys A 45 (2012) 425101, arXiv:1206.4222 https://arxiv.org/pdf/1206.4222: §§2–3 exact self-inversive decomposition/center average; §4.2 equations (27),(30) make diagonal action-matched Gaussian factorial and HOdA replacement; Appendix B evaluates projectors for even N; §4.3 explicitly leaves full map off-diagonal cancellation and reports first six diagram orders. The actual theorem (3)–(5) rigorously evaluates matched primitive all-degree ratio without taking that factorial approximation as an assumption, using full exact W6 operator factors. However the same-primitive selection is not furnished by physical center average. The still missing actual high-band statement is aggregate signed unmatched primitive interference after exact half-degree reflection and with sufficient coefficient/tail control. Existing full rotation ramp supplies only opposite-sign one-orbit pair contraction, not the distinct primitive phase correlations. No priority claim, no generic BGS or actual plateau.


Independent native-spectral audit: full proof PASS (exact deck/parity repetition, trace-class splitting and imprimitive errors, Cauchy uniform microscopic log ratio, odd seam and projection amplification example). Annular separately checked repetition/parity and requested explicit no-C^k transverse bound, now patched from exact GC constants. No physical plateau claim.
