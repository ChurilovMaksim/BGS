# Actual all-free-duration balanced fermionic library: exact matched completion with only three diagonal rectangle responses

**Scope.** Literal fixed kick and original finite triangular representation; same return-free mesochart balanced pseudo-orbit library as 57ab4462, but with **all** independent source durations d_i≥d=d_*(N), total clock p≤BN as required by the output observable. Thus no near-equal-duration selection, and all input clocks down to kd allowed. Complete every chosen primitive excess profile by all matched spectators as in 4c38a132. This proves an exact finite algebraic compensation identity for every hook, replacing four independent duration resolvents by a common-diagonal pair times only THREE rectangle numerators. It is not a claim that the resulting finite signed response vanishes.

## 1. Physical library and exact free-duration generating sum

Choose d=ceil(N^(2/3)/4), k≤K=A(loglog N)^2. The same true return-free geometry, source-goodness with threshold √N, exact k! label quotient, all proper endpoint-cell constraints, and intrinsic uniqueness of target excess profile are valid for every d_i≥d. Indeed their uniform inequalities only use minimum duration≫√N and maximum total clock≤BN (no lower bound on p/N needed). Proper target cycle primitivity/distinctness and physical winding/clock calibration remain exactly those of 57ab4462. The latter theorem supplies a single common duration-independent positive density R_N=1+O(N^-3/2), the actual quantum connector K_h, and true finite-shadow/atom comparison exponentially small after all schedule entropy. The complete primitive excess-profile spectator replacement by F Z_match=F R L_N is from 4c38a132 §§1–2 and applies to all this library. Although physical output only needs p≤BN, the formal all-duration sum may run every d_i≥d, since all p, numerator shifts in L_N, and triangular reflection clock increments are nonnegative; all superfluous high p terms cannot contribute.

For this unrestricted duration library the raw (before matched spectator completion) continuum germ has per-hook matrix formula, (dispersion normalization F_c=√N K_h, loop power sums Z_l actual proper connectors)

    F_k = N^-k k! Σ_(r=0)^(k−1) s_r/d_r² Σ_(d_i≥d) x^(Σd_i)
                  Tr[M_r(T;d_i) M_r(T';d_i)^T],            (1)
    d_r=binom(k−1,r),  s_r=s_(k−r,1^r)(Z).

This is the actual first-occurrence germ after integrating all source coordinates and omitting Π R_N. The omission is now valid with absolute o(1) total error even after spectator completion. To check the only new potential issue (duration shell with small s): in any shell a+b+u+v=N with light degree shifts u+v≤C log N, a,b≤p, so p≥(N−C logN)/2. Since kd=o(N), s=p−kd≍N on every possibly exceptional input. For each fixed p the free compositions satisfy the exact (6) count of 4c38a132, if c_i∈{0,1,2} nonconstant. If c_i all equal then Q=a+b=0,p,2p. The c_i=0 case is impossible. The other cases have shell at a SINGLE p for each fixed light shift, namely p=N−u−v or p=(N−u−v)/2 if integral. Across all p≤BN, their total composition count at this one p≤C^k N^(k−1)/(k−1)! (vs order N^k/k! in the entire envelope). Thus the exceptional response factor N still costs at most C^k k relative to ordinary absolute entropy. For nonconstant c_i (6) costs O(k). The exponential light tail is negligible at any required inverse power. The slow charts' full unsigned coefficient envelope summed over all durations, p and masks is N^o per chart (factorial cancellation exactly as 57ab4462), and chart count ≤CN. Hence omitting Π R_N still costs only N^(−1/2+o), absolutely globally. If one uses the improved C_0 K logN atom depth noted by the horizontal peer, it is N^(−1+o), but not needed. This corrects the crucial all-free duration distinction: unlike the narrow input-band library, constant c_i=1 or2 CAN reach a shell here, and must be counted by their exact single input p instead of declared absent.

The full F_k has no exchange-dependent spectator selections once exponentially-small own-target factor removal performed, by the exact excess-profile theorem. The following computation is entirely coefficientwise in the formal x,T,T' ring. Products may be truncated at p≤BN whenever needed.

## 2. Exact graph duration sum and its unexpected R cancellation

Write l=k−r and

    A=x^d/(1−x),             B=(xTT')^d/(1−xTT'),
    C=(xT)^d/(1−xT),         D=(xT')^d/(1−xT').               (2)

These are precisely sums of each independent duration label of membership (0,0),(1,1),(1,0),(0,1). Since the graph formula 4c38a132 §5 has ONLY diagonal, adjacent-inclusion and one-swap mask terms, its full duration sum is

    S_(k,r):=Σ_(d_i≥d) x^(Σd_i) Tr[M_r(T)M_r(T')^T]
      = (d_r/k) A^(l−2) B^(r−1) × G,                        (3)
    G=l A²B+(r+1)AB²−k AB(C+D)+r A CD+(l−1)B CD.

Proof by counting each graph term directly: rank-r diagonals contribute binom(k,r)(l/k)^2 A^l B^r. Rank-(r+1) diagonals contribute binom(k,r+1)((r+1)/k)^2 A^(l−1)B^(r+1). The inclusion cross masks each contribute −binom(k,r)(l/k) A^(l−1)B^r C or D. Rank-r ordered distinct one-swap masks give binom(k,r)r l/k² A^(l−1)B^(r−1)CD; rank-(r+1) swaps give binom(k,r+1)(r+1)(l−1)/k² A^(l−2)B^r CD. Factor binom(k,r)l/k²=d_r/k to get (3). Nonexistent swap terms have zero coefficient; endpoint cases r=0 or l=1 are legitimate, with the displayed Laurent factor understood as this equivalent polynomial identity (or in fraction field). No actual variable durations replaced by equal durations, no large-N limit.

The central cancellation appears because the universal matched spectator kernel R in TRACE1210 is **exactly AB/(CD)**, for EVERY cutoff d, and

    G=(l A+(r+1)B)(AB−CD) − k[AB(C+D)−CD(A+B)].             (4)

There are two elementary exact identities:

    R(AB−CD) = A²B² x^(1−2d) (TT')^(−d) (1−T)(1−T'),      (5)
    R[AB(C+D)−CD(A+B)] = A²B² (1/C+1/D−1/A−1/B)
       = A²B² x^(−d) {−(1−T^(−d))(1−T'^(−d))
                            + x(1−T^(1−d))(1−T'^(1−d))}. (6)

Indeed (5) follows from the difference (1−xT)(1−xT')−(1−x)(1−xTT')=x(1−T)(1−T'), while (6) is the inverse resolvent identity with the geometric duration cutoff; each step is exact formal rational algebra.

Substituting (4)–(6) into (3), and multiplying by the actual scalar coefficient in (1), yields the boxed exact formula for the contribution of a single hook, COMPLETED by universal matched spectators R:

    F_(k,r) R = [k! s_r/(k d_r N^k)]
      × x^(kd)(TT')^(rd)/[(1−x)^l(1−xTT')^(r+1)]
      × { x(1−T)(1−T') [l/(1−x)+(r+1)(TT')^d/(1−xTT')]
                        + k[(1−T^d)(1−T'^d)
                          − xTT'(1−T^(d−1))(1−T'^(d−1))] }. (7)

All exponents in (7) are nonnegative and total numerator degrees individually ≤clock, including r=0 and r=k−1. Every term has only common-diagonal duration denominators `(1−x)` and `(1−xTT')`, and just three rectangle factors with increments 1,d,d−1 (the increment 1 has two rational summands). There is **no** remaining independent `(1−xT)` or `(1−xT')` denominator: their potentially huge uncoupled clock contributions cancel in the exact signed subset-lattice graph under full matched completion. This is a new cancellation of all three physical mask classes and all independent durations at once. The true L_N analytic light factor multiplies (7) unchanged; it does not restore any independent duration pole. No physical independence of loop sectors or unrelated twist randomization was used.

At d=1 the rectangle d−1 vanishes identically; for d≫√N it must be retained. As a continuum diagnostic, after dividing the edge weights A,B,C,D by N and putting x=e^−s/N,T=e^−t/N,T'=e^−t'/N with d/N→0, their limits are 1/s,1/(s+t+t'),1/(s+t),1/(s+t'). The leading identity AB(C+D)=CD(A+B) then gives R(AB−CD)=t t' A²B², the same common-diagonal cancellation in the microscopic rational limit. The exact d,d−1 terms (7) are stronger than replacing a cutoff by that limit at a sharp triangle.

## 3. Exact finite triangular row response (including odd exceptional shell)

For a general common-diagonal rectangle of increment h≥0 let

    V(x,T,T')=Σ_(p,j≥0) f(p−j) g(j) x^p (TT')^j
                     (1−T^h)(1−T'^h),                     (8)

where f,g are zero off their specified nonnegative integer supports (shifted supports of (7) fit this exactly via binomial coefficient sequences), or use any finite truncation. For h=0 the rectangle is identically zero. Define K_N^V(m) as mixed Euler derivative at T=T'=1 after the **actual raw** finite triangular map H_N, not the matched kernel again (R already multiplied into (7)). Then

    K_N^V(m)=Σ_(j∈Z) f(m−j) Σ_(a,b∈{0,1}) (−1)^(a+b)
             (j+ha)(j+hb) ×
             { g(j),                     2j+h(a+b)≤N;
               g(N−j−h(a+b)),            2j+h(a+b)>N }.      (9)

For reflected terms any negative original j automatically vanishes by support of g; the output common j corresponding to an admitted reflected monomial is nonnegative since original 2j_old+h(a+b)<N. Formula includes the exact equality seam only in the direct branch. To verify (9), a reflected original rectangle corner at j_old maps to output exponents N−j_old−hb,N−j_old−ha; define j=N−j_old−h(a+b), so output exponents j+ha,j+hb. Output clock m=p_old+N−2j_old−h(a+b)=p_old+j−j_old. Hence **the slack clock p−j is invariant**, and the condition 2j_old+hδ<N becomes 2j+hδ>N. The two branches partition all output numerator degrees precisely as TRACE1210; no missed odd seam or extra factor. Direct branch immediate. This supplies an exact one-dimensional finite polynomial/duration-sum response, even for h=d growing and non-smooth output weights.

After multiplying by a light shift x^p0 T^u T'^v, the same calculation with j→j offsets yields the reflected (j=N−j_old−h(a+b)−u−v), output numerator exponents j+u+ha, j+v+hb (since both numerator exponents swapped by reflection), and m=p_old+p0+j−j_old. Thus f(m−p0−j) and g(j) or g(N−j−hδ−u−v) replace the corresponding factors; derivative weights (j+u+ha)(j+v+hb), cutoff 2j+u+v+hδ≤N. This recovers the exact true L_N response by summing its exponentially decaying coefficients, including all odd parity shifts. In particular it does not mistakenly apply the universal R response a second time.

The new form (7) plus (9) is a genuinely complete free-duration signed physical fiber reduction with only one common numerator coordinate, exact all integer cutoffs and full own-primitive matched spectators. It can be summed against all actual loop coefficients and arbitrary canonical clocks without uncontrolled oscillatory multi-duration integrations. The remaining signed sum over k,r and chart geometry may have nonzero contributions: simple finite synthetic controls with d=1 show individual hook responses nonzero; k=2 opposite transposition hooks cancel, but generic k≥3 do not cancel individually. The exact formula is not a proof all balanced libraries, much less the full generic unmatched complement, vanish. Its value is that any further signed global summation must address only these common-diagonal responses, rather than exponentially many independent degree masks or shadow phases.
