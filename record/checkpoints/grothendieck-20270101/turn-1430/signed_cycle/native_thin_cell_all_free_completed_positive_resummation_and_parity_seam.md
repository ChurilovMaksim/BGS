# Actual thin-cell return-free free-duration completion: convergent exterior resummation, exact parity seam, and superlinear positive signed full spectator fiber

**Scope.** The same literal native map, true finite reflected W6 coefficient representation, and all independent source durations with lower length d=ceil(N^(2/3)/4), as in 80131a81. A distinct family of very finely thinned hard mesochart cells permits a sufficiently large **genuine analytic convergence disk** for the exact exterior generating function. We explicitly evaluate the completed balanced primitive excess-profile fiber, retaining all matched spectators including exact light-factor parity. The selected contribution is again superlinear positive, even AFTER full finite reflection and full matched completion. Thus those operations alone cannot be the whole missing signed compensation. This is not a full BGS result or a positive lower bound on the unmarked statistic.

## 1. Actual return-free thin aperture and large-disk nonbacktracking law

Use R=loglog N and chart width Δ=R/√N, so effective full-chart dimension D_c=N q(c)Δ²∼R² as previous c3cdd88a. In the rescaled unit u,s intervals divide into M equal consecutive cells, M=ceil(R^B) with a large fixed B>8, and keep the centered fraction α_u,α_s∈(0,1) of each, respectively. Choose p=α_u α_s sufficiently small, say p=1/16. The minimum kept-cell gap is ≍Δ/M and the return-free horizon T=O(log M)=O(log R); the exact chart packing and intrinsic cut recovery from c3cdd88a/4c3a8f05 apply verbatim, since they only require max seam Δ→0, polynomial-in-R ratio of max/min gap, and min source period≫√N≫T. This is a genuine allowed hard geometric family, not a random thinning of quantum phases. All endpoint-cell predicates remain exactly proper. Number of mutually return-free chart balls ≥N/R^C, disjoint same-time, and ≤CN.

Let F_D be the normalized flat truncated Fourier kernel √D e^(−2πi ε D xy) on unit intervals. Actual normalized exact quantum kernel (57ab4462 Eq.(3)) differs after gauge by o(1) in Hilbert–Schmidt norm, uniformly c, just as in previous small-chart proof: √D[Δ^γ+NΔ^(2+γ)+N^-1 logN]→0, and multiplying by kept-set projections does not increase errors. Let P_u,P_s denote the periodic kept-set projections. Their fast cell-level periodic indicator has mean α. For any b bounded by O(D), its integral against e^(ib x) differs from the mean by at most C |b|/M: on each full cell subtract the value at its center, use the integral-zero property and Lipschitz bound, and sum. Hence the kernels of

    F_D^*(P_u−α_u I)F_D,   F_D(P_s−α_s I)F_D^*

are uniformly O(D²/M)=o(1), so both differences are o(1) in operator AND HS norm. With G=P_u F_D P_s, its Gram C=G*G differs from α_u P_s F_D^* F_D P_s by the first of these compressed differences; nonzero eigenvalues of P_s F_D^*F_D P_s equal those of F_D P_s F_D^*, which differs from α_s F_D F_D^* by the other. The full flat Fourier Gram has op≤1 and moments Tr C_full^n=D+o(D) at every fixed n≥1 (standard interval projection deficit O(logD), already c3cdd88a). For n≥2, each fixed-power trace difference at these replacements is o(D) by telescoping, one HS difference, one HS factor O(√D), and bounded operator norms; for n=1 the traces of each compared pair coincide exactly since the full flat kernel modulus is constant. Actual F perturbation o(1) HS preserves the moment limits and norm bound (including trace norm of Gram difference ≤o(1)·O(√D)). Thus for the **actual** thin connector, uniformly c,

    ||C||≤p+o(1), Tr C^n/D→p^n, D_eff=Tr C=pD+o(D).       (1)

Its pinched vertex Gram correction \mathcal D is the direct sum of the two cell-diagonal Gram block families. Each has trace D_eff, op≤CD/M by kernel Schur bound on a cell of length O(1/M), and HS²≤op·trace=o(D). Max connector block op ρ≤C√D/M (HS bound), since both retained cell intervals have length O(1/M). All actual nonlinear gauge factors preserve these estimates; modulus kernel uniformly O(√D), no reliance on full unitary block structure.

Apply exact weighted Bass/Sylvester identity TRACE1490/1495, as in b1dada6c, with z=s². Vertex matrix is

    M(s)=I−s\mathcal A+s²\mathcal D+E(s), \mathcal A=[[0,G],[G*,0]],

and E(s) has op=o(1), trace norm O(Dρ)=o(D), uniformly on any fixed bounded s disk because ρ→0 and the precise cell-count-free remainder (5) of TRACE1490. Choose fixed radius r_* with r_*^2 p<1 and r_*^2>3, e.g. r_*^2=4. Then I−s\mathcal A uniformly invertible by (1). Interpolate logarithmic determinants, or use trace-log around (I−s\mathcal A), whose perturbation has op=o(1) and trace norm O(D):

    log det M(s)−log det(I−s\mathcal A)
                    = s² Tr \mathcal D+o(D)=2D_eff z+o(D).

Indeed (I−s\mathcal A)^−1−I has HS O(√D), whereas \mathcal D has HS o(√D); their trace pairing is o(D). The nonlinear trace-log error ≤C||pert||op||pert||1=o(D). The first trace of the pinched Gram MUST be retained although its HS norm is small. The edge determinant log is −D_eff z+o(D), exact Bass edge estimate. Therefore the exact proper loop generating H_c=exp Σ_(ℓ≥1)Z_ℓ z^ℓ/ℓ (Z1=0) satisfies

    log H_c(z)=−D_eff z−log det(I−z C)+o(D),
    D^-1 log H_c(z)→h(z)=−p z−log(1−p z),                 (2)

uniform on |z|≤r_*² (or slightly smaller fixed disk). This is a genuinely convergent series, not just continuation of an already divergent formal loop product: the edge and vertex Fredholm determinants are nonzero on the disk by the above uniform invertibility. The exact Bass germ identity then gives an analytic log on this simply connected disk, vanishing at zero; its Taylor coefficients are the original finite proper loop traces. Evenness under s→−s gives the analytic z function. Approximate by finite-rank cell compression as in TRACE1495; all estimates above use trace ideals and uniform op inverse margins, thus pass in the same manner. The fixed-power moment law (1) with op p+o(1) gives (2) by convergent log series. In particular H, E=1/H(−z) and their inverses are analytic bounded by exp(CD) on a disk radius strictly greater than 3, uniform c; real positive H on its real interval.

## 2. Exact free-duration coefficient sum: principal common-diagonal row converges to exterior generating H(u)/H(−v)

Take all k with 3≤k≤K=A R², all source d_i≥d=ceil(N^(2/3)/4), all input p_clock≤BN (use B=2); same actual excess-profile completion and absolute o(1) physical error globally as 80131a81. Use only its exact algebraic (7). Let l=k−r and s_r=s_(k−r,1^r)(Z). The coefficient arrays of the two first increment-1 rectangle terms of (7), in slack q=original p_clock−j and common numerator j, are respectively

    c1(q,j)= s_r l! r! N^-k
          binom(q−l d−1+l,l) binom(j−rd+r,r),
    c2(q,j)= s_r (l−1)! (r+1)! N^-k
          binom(q−(l−1)d−1+l−1,l−1) binom(j−(r+1)d+r+1,r+1). (3)

Binomial sequences are zero below their actual lower support, even if a polynomial extension would not be zero. The cutoff pair terms have common coefficient

    c3(q,j)= k s_r (l−1)! r! N^-k
          binom(q−l d+l−1,l−1) binom(j−rd+r,r),            (4)

and numerator rectangle h=d minus the shifted h=d−1 rectangle (shift xTT'). These exact arrays follow by expanding the two geometric denominators in (7); in particular all factorials from the hook dimension cancel. Equations (3),(4) are uniform at endpoint hooks r=0 or k−1.

For every fixed t=m/N∈[1.25,1.75], the original-j response (direct/reflected) below uses q/N in a fixed positive interval [0.2,2] and j/N∈[0,0.6], for all bounded/light-logarithmic shifts, except irrelevant terms with no triangle support. Thus all q binomial supports are eventually interior since Kd=o(N). For j near zero use the exact zero extension: a clipped positive exponent has (j/N)^n≤O(Kd/N) if j<support and n≥1; n=0 in (3),(4) has j support zero when it occurs. For q and j in the indicated ranges, the falling products in (3) give uniformly

    c1(q,j)+c2(q,j)
      = s_r [u^(k−r)v^r + u^(k−r−1)v^(r+1)]
                 + O(|s_r| k^C (d/N) (2.1)^k),             (5)

where u=q/N,v=j/N. The same holds for first or second unit finite difference in q, after multiplying by N or N², with the corresponding u derivative on RHS; first difference in j likewise at the seam (j∼N/2 interior). Proof: use binomial Pascal differences to lower the degree exactly, then replace each of the remaining n≤K factors by x+O(Kd/N), with telescoping polynomial error ≤n O(Kd/N)(2.1)^(n−1); account for factorial derivative constants ≤k^C. Uniform bounds for (4) and its q differences up to order 2, and first j difference near seam, are C|s_r|k^C(2.1)^k N^−1−h for difference order h. No derivative estimate across a tiny j support discontinuity is needed; only pointwise there.

By elementary exact hook Frobenius generating

    Σ_(i≥1,j≥0) s_(i,1^j) u^(i−1) v^j
                     =[H(u)/H(−v)−1]/(u+v),

Cauchy on two distinct radii >2.1 inside (2) gives |s_r|≤C exp(CD) ρ0^(−k) with fixed ρ0>2.1; use |u| larger than |v| on Cauchy boundaries to bound the denominator uniformly. Thus errors in (5), after all k,r, remain (d/N) exp(CD) K^C=N^−1/3+o(1); same scaled differences. Tail k>K on fixed |u|≤2, |v|≤1 admits exp(CD)(2.1/ρ0)^K times poly(K), hence exp(−cD) by choosing A large uniformly across charts. The exact exterior row sum of (5) is simply

    B_c(u,v)=H_c(u)/H_c(−v)−1−[degree≤2 terms].             (6)

Indeed multiply hook generating by u+v, giving precisely u^(k−r)v^r+u^(k−r−1)v^(r+1). Only k≥3 retained; degree 1 zero (Z1=0), degree 2 polynomial O(D) and its fixed derivatives. All comparisons are of signed rows with valid convergent series, no unproved bare-cycle analytic continuation or factorial growth estimate.

## 3. Actual d,d−1 cutoff pair has small normalized response including its strict seam

We keep the exact finite triangular reflection of 80131a81, now allow any fixed light shift x^a0 T^a1 T'^a2 with a_i≤C log N. The full response of (4) has increment h=d and its negative shifted h−1 counterpart xTT'. Use original j indexing, so direct q=m−a0−j, reflected q=m−a0−N+j+a1+a2+hδ where δ=a+b is the rectangle corner with a,b∈{0,1}; direct admitted at degree≤N, reflected strict <N. Separate rows where all corners on both compared rectangles admitted in a branch, rows where some are not (within O(d) of N/2), and the actual O(1) transition corners where admission changes between h and shifted h−1. For all fully direct pairs the rectangle derivative difference is

    h² f(q)−(h−1)² f(q−1),

multiplied by g(j) of the common (4) coefficient. Use (4)'s first-difference bound to get O((d/N)e^(CD)) per row after summing hooks, with their polynomial k factors absorbed into exp(CD). For all fully reflected pairs put V_1=N−j−a1,V_2=N−j−a2 (order irrelevant), q=m−a0−N+j+a1+a2. The complete reflected rectangle response at fixed original j is

    h² f(q) − h(V_1+V_2−2h) Δ_h f(q)
                     +(V_1−h)(V_2−h) Δ_h² f(q).           (7)

For shifted h−1 counterpart, V_i' = V_i−1, base q'=q+1, so V_i'−(h−1)=V_i−h exactly. Furthermore

    h Δ_h f(q)−(h−1)Δ_(h−1) f(q+1)
            = Δ_h f(q)+(h−1)Δ_1 f(q),
    Δ_h² f(q)−Δ_(h−1)² f(q+1)=Δ_1 f(q+2h−1)−Δ_1 f(q).

These are exact integer finite differences, hence the same per-row O((d/N)e^(CD)) bound by the first/second q differences of (4). On all O(d) partial rows compare each corner which remains admitted in that branch: its degree shifts by O(1), slack q by O(1), so weight difference is O(1)e^(CD) per row (unnormalized output mixed derivative). This yields total O(d e^(CD)).

It remains essential to account for the actual strict seam where a corner ceases to be admitted. Comparing h→ shifted h−1 increases its total input numerator degree by 2−δ. For fixed δ, as original j ranges over integers near N/2, the **combined** number of admitted direct and reflected copies goes from 2 if degree<N, to 1 if =N, to 0 if >N. Thus the sum of branch-count losses is EXACTLY 2−δ: if degree increases by2 telescope one j step (net 2), if by1 there is exactly one loss at the parity-appropriate degree N−1 or N, if by0 none. Signed over all four corners this equals 2−2·1+0=0. Each lost corner's derivative-weighted (4) coefficient differs from the common reference at integer j nearest N/2, q=m−a0−j, product of derivative weights (N/2)^2, by O((d+log N)e^(CD)): the location j differs by O(d+logN), direct/reflected slack q near m−N/2 similarly, and the coefficient has O(N^-2 e^(CD)) first differences in both q,j there; derivative product differs by O(N(d+logN)). All relevant seam supports are interior (K d=o(N)). Therefore the leading O(N e^(CD)) reference contributions cancel exactly, leaving only O((d+logN)e^(CD)) seam error. No equality corner dropped, even for an odd light shift. Divide whole response by N to get

    |K_N^cutoff(m)/N| ≤ C (d+logN)/N · exp(CD) = N^-1/3+o(1) (8)

uniform c,t and such light shifts. The exponential analytic light tail is negligible against even the full positive throughput (which is N^o per chart); choose shift cutoff C logN sufficiently large. This is genuine exact cutoff-boundary compensation, not a pointwise small-offset approximation to a hard degree projection.

## 4. Principal full continuum response and exact even/odd light seam

Apply raw finite triangular response to increment 1 arrays (3), with fixed light shift x^a0 T^a1 T'^a2. In original j indexing define H0=N−a1−a2. For all full direct rows j below H0/2, complete rectangle derivative is c(q,j) with q=m−a0−j. For all full reflected rows, apply (7) with h=1 and q=m−a0−N+j+a1+a2. Dividing by N and summing Riemann rows, (5) and its q differences deliver

    I_c(t)=∫_0^(1/2){ B_c(t−v,v)
        + [B_c−2(1−v)∂_u B_c+(1−v)^2∂_u² B_c](t−1+v,v)} dv.  (9)

The error is O((d/N+logN/N)e^(CD))+exp(−cD), uniformly all light shifts ≤C logN; ordinary Riemann sum error uses analytic derivatives bounded by exp(CD), not just pointwise convergence. Original j indexing is deliberate: q always ≥0.2N on the high band, avoiding a hidden endpoint derivative at slack zero.

The partial seam is not negligible and depends on parity. Write base upper/lower degrees at j as a=j+a1,b=j+a2. If H0=2L+1 odd, full rows through j=L−1 and j=L has direct δ≤1, reflected δ0 only. At j=L, a+b=N−1 and (N−a)(N−b)=ab+N. Thus the combined corner response is EXACTLY

    c(q,j)−(ab+N) Δ_q c(q−1,j), q=m−a0−L,

where Δ_q unit forward difference. Dividing by N yields −¼ ∂_u B_c(t−1/2,1/2), with the same errors. If H0=2L even, use full direct/reflected reference through j=L−1, then extra direct δ0 at j=L and OMITTED reflected δ2 at j=L−1 have same derivative weight a_L b_L, because the two reflected degrees swap a_L,b_L. Their exact combined remainder is

    a_L b_L [c(q,L)−c(q+1,L−1)], q=m−a0−L.

It yields ¼(∂_v−∂_u) B_c(t−1/2,1/2), using (5) for both interior finite differences. This distinction survives in the limit; averaging odd N alone cannot discard an even H0 light shift. All other partial rows were exactly included in these two cases.

The actual L_N light factor from 4c38a132 has uniformly absolutely summable coefficients, value L_N(1,1,1)=1, and its coefficient sum over a1+a2 odd equals

    ℓ_N=(1−L_N(1,−1,−1))/2,   |ℓ_N|≤C.                     (10)

N odd implies exactly these odd shifts give even H0. Sum (9) plus seam against all light coefficients, retaining the parity difference and the negligible logarithmic shifts:

    K_N^completed(m)/N = I_c(t)
         −¼ B_(c,u)(t−1/2,1/2)+¼ ℓ_N B_(c,v)(t−1/2,1/2)
         + O(N^−1/3+o(1)+e^−cD),                           (11)

uniform chart and canonical band. The actual literal/source/spectator transfer error is o(1) in the full integrated weighted canonical statistic globally; (11) is a pointwise continuum-germ comparison, and we do NOT claim the raw physical exact per-clock transfer error is uniform pointwise beyond what was proved there. All light shifts included; there is no hidden replacement L_N=1 or treatment of parity as random. This is the complete actual free-duration selected continuum response, not an absolute envelope on individual signed hooks.

## 5. Genuine superlinear positive completed excess-profile family NEW sign-compensation requirement

With thinned aperture (2), for real u,v in the response ranges,

    D^-1 log [H_c(u)/H_c(−v)] → h(u)−h(−v),
    h(z)=−p z−log(1−p z), h'(z)=p² z/(1−p z).

Uniform complex convergence on a larger disk gives derivative bounds for the exponent and its first/second derivatives of size O(D). Therefore derivatives of the ratio in (9)–(11) cost polynomial D times its actual exponential envelope, not arbitrary exp(CD) on the real compact set. Deleted degree≤2 terms are polynomial D and do not alter the following exponential rates. The first, direct integral in (9) has strictly positive exponential rate h(t)>0, uniformly for t∈[1.25,1.75]: the exponent h(t−v)−h(−v) decreases strictly on v∈[0,1/2], since derivative −h'(t−v)+h'(-v)<0, so its maximum is h(t) at v=0. The integral of the exact positive real ratio has that rate by elementary fixed-neighborhood Laplace upper/lower bounds; subtracting polynomial terms irrelevant. On the other hand the reflected exponent h(t−1+v)−h(−v) increases with v (since t>1 implies h'(t−1+v)>−h'(-v)), with maximum h(t−1/2)−h(−1/2), strictly less than h(t) by a uniformly positive fixed margin on this band. All derivative/seam terms have this smaller exponential rate or less. Uniform bounded ℓ_N including actual parity cannot compete. Thus (11) is eventually positive and has exponential rate

    D_c^-1 log [K_N^completed(m)/N] → h(t)>0,                (12)

for the continuum-germ completed output, uniformly on the high band; (11)'s N^-1/3+o error is vanishing per chart, and exp(−cD) tail was chosen using sufficiently large K cutoff.

Sum canonical weighted clocks (1/N)Σ_m w(m/N), with w positive inside band. The actual selected completed excess-profile statistic per chart has leading rate h(7/4)>0, using fixed interior intervals near the endpoint for lower bound and uniform upper bound (open endpoint weight zero is harmless). All literal-to-continuum errors over all charts are o(1) at the canonical statistic as proved 80131a81, and continuum approximation errors N* N^-1/3+o per chart aggregation are relatively negligible against the positive leading N exp(c R²)/R^C (indeed ratio tends zero by power of N). The tail errors also negligible uniformly per chart. Hence this **actual full primitive excess-profile, fully matched-spectator completed, finitely reflected** selected family contributes at least

                    c N exp(c' R²)/R^C                       (13)

for some fixed c,c'>0. This is not merely the huge positive original direct trace-pair class of b1dada6c which shrank relatively after reflection in a different coarse aperture. Here the exact all-duration fermionic formula, complete spectator completion and actual reflection are ALL performed first, including its nonuniversal parity light seam, and the resulting signed selected sum itself is superlinear positive. With the full matched plateau bounded, any bounded canonical BGS statistic must still obtain a comparably huge negative compensation from the **other excess profiles**, not only from rearranging these profiles' own disconnected numerator choices or adding their common matched spectators. One cannot infer violation of BGS from a signed partial sum. This identifies a stronger concrete native compensation problem that must be solved by a mechanism linking distinct unmatched excess profiles / different geometric source libraries, rather than only local sign rearrangement inside a single complete return-free library.
