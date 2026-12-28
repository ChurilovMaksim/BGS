# Strict alternating-block positivity, adjacent-edge transport and sharp Renyi bounds for the actual inverse secular derivatives

**Registry:** BGS-TRACE-2071. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Proposed BGS-TRACE-2071.** This is an unconditional structural theorem on a deterministic simple circular spectrum: unlike arbitrary weights, squared reciprocal secular derivative weights always obey adjacent constraints. It is not a microscopic spectral-statistics theorem or a conclusion about the limit of the actual map's entropy.

Let N>=3, t_1<...<t_N<t_1+2 pi be cyclically ordered angles, z_j=exp(i t_j), P(z)=product_j(z-z_j), a_j=1/|P'(z_j)|>0, p_j=a_j^2/sum_i a_i^2. Indices below are cyclic; a block never traverses a node twice. The construction applies to the actual z_j of U_N=exp(i N 10^{-80} A_N) M_N, zero characteristic, on N=41^n, n>=1, by the project's native simplicity FM-008. It requires no randomization and no prime-power assumption besides that native applicability. It does not assert simplicity at other odd dimensions not covered by a cited theorem.

## 1. Neighbor triangle and purity: elementary independent proof

For three consecutive lifts x=t_{j-1}<y=t_j<z=t_{j+1}<x+2 pi put u=y-x, v=z-y, C(s)=2sin(s/2)>0 on (0,2pi), and h(t)=product_{l outside the triple}|2sin((t-t_l)/2)|^{-1}. No exterior zero lies on [x,z], so (log h)''=sum_l csc^2((t-t_l)/2)/4>=0; h is positive convex (constant 1 for the empty product). Wraparound triples use their representatives in this real interval. Clearing local factors gives a_y=h(y)/(C(u)C(v)), a_x=h(x)/(C(u)C(u+v)), a_z=h(z)/(C(v)C(u+v)). Linear interpolation for h(y) between x,z bounds a_y by [v C(u+v)/((u+v)C(v))] a_x + [u C(u+v)/((u+v)C(u))]a_z. Both multipliers are strictly less than 1: C(s)/s strictly decreases on (0,2pi), since s/2 cos(s/2)-sin(s/2)<0 by differentiation. Hence a_j<a_{j-1}+a_{j+1} for EVERY j, with no minimum-gap assumption. It follows max(p_{j-1},p_{j+1})>p_j/4, p_{j-1}+p_{j+1}>p_j/2, and p_j<2/3 (N>=3).

Choose a maximum A=a_j and its distinct neighbors B,C. They form side lengths of a nondegenerate triangle (A largest, all positive, A<B+C). The polynomial identity

  (A²+B²+C²)²−2(A⁴+B⁴+C⁴)=(A+B+C)(−A+B+C)(A−B+C)(A+B−C)>0

proves purity <1/2 for the normalized triple. Adding any remaining squared amplitude s increases the left surplus S²−2T by s(2S−s)>=0, where S=sum of squared amplitudes already included, T=sum fourth powers, and s<=A²<=S. Thus sum_j p_j²<1/2 for N>=3. For N=2, a_1=a_2, p_1=p_2=1/2 and purity=1/2; N=1 is excluded. Shannon entropy is >=log 2 by convexity of minus log (strict for N>=3). N=3 needs no external h and is included.

## 2. Positive alternating sum for every odd contiguous block

In fact if a cyclic block consists of 2l+1 consecutive nodes, then

  a_i−a_{i+1}+a_{i+2}−...−a_{i+2l-1}+a_{i+2l}>0.                 (A)

Length one is immediate. Lift the block to a real arc [t_i,t_{i+2l}] of width <2pi; this also works for a full block of odd N, with the unused gap as cut. Let h(t) be the product of inverse chord distances to all nodes exterior to this block. h is a positive mixture of real exponentials on the block: for each exterior node choose the representative y with t_{i+2l}−2pi<y<t_i. Then for t in the arc Euler's real beta integral, in the substitution v=e^{2pi s}, gives the explicit positive formula

    1/[2sin((t−y)/2)] = integral_R e^{(t−y)s}/(1+e^{2pi s}) ds.

Multiplication represents h as a nonnegative multivariate integral, with t dependence e^{s_total t}. For an empty exterior, simply use s_total=0. Each term at each node has finite integral, so a finite alternating linear combination can be integrated. It suffices to prove (A) with the outside factors replaced by e^{s t} for every real s.

Choose t_0 with the arc strictly inside (t_0−pi,t_0+pi) and put X_j=tan((t_j−t_0)/2), in increasing order for these 2l+1 nodes. Then C(|t_j−t_k|)=2|X_j−X_k|/sqrt((1+X_j²)(1+X_k²)). The resulting alternating sum is a positive constant times the ordinary order-2l divided difference at the X_j of

    F(X)=(1+X²)^{(2l−1)/2} exp(2s arctan X).

Indeed the denominator product prod_{k!=j}(X_j−X_k) has exactly the required alternating sign, positive at both ends. The common constant is 2^{-2l} exp(s t_0) prod_k sqrt(1+X_k²). Put n=2l and b=2s. One has the identity

    F^{(n)}(X)=prod_{r=1}^l(b²+(2r−1)²) · (1+X²)^{−(n+1)/2} exp(b arctan X)>0.      (B)

To check (B), start from (1+X²)F'=((n−1)X+b)F. Differentiate n times with the product rule; the F^{(n−1)} terms cancel, leaving (1+X²)(F^{(n)})'=(−(n+1)X+b)F^{(n)}. Its constant is F^{(n)}(0), a monic polynomial of degree n in b by differentiating exp(b arctan X) and arctan'(0)=1. At b=±i(2r−1), 1<=r<=l, the original F is a polynomial of degree at most n−1 because F=(1+iX)^{(n−1)/2+b/(2i)}(1−iX)^{(n−1)/2−b/(2i)} near zero, both powers nonnegative integers. Those n distinct roots determine the monic constant. The ordinary divided difference is F^{(n)}(xi)/n!>0 by the real interpolation mean-value theorem; integrating proves (A). Classical beta integral and divided differences are analytical tools, not claims of new provenance.

For odd N>=3 define the edge b_i connecting i to i+1 by half the alternating sum of the N cyclic node amplitudes starting at i+1 (the final term at i also has positive sign). Hence each b_i>0 by (A), and cancellation gives exactly a_i=b_{i−1}+b_i. This representation is unique since the difference of two edge representations would alternate on an odd cycle. On even N the signed full total is zero: write 1/P'(z_j) as a common phase times (−1)^j a_j exp(−i(N−2)t_j/2), using 2i exp(i(t_j+t_k)/2) sin((t_j−t_k)/2). Since k=(N−2)/2 is an integer 0<=k<=N−2, the Lagrange coefficient identity sum_j z_j^k/P'(z_j)=0 gives the balance. A positive edge representation also exists for even N>=4: set b_0=h and recursively b_i=a_i−b_{i−1}. The balance gives periodicity at i=N. Each odd i imposes a strict upper bound on h; each even i imposes a strict lower bound. The difference of any such upper and lower bounds is an odd consecutive alternating sum (over the complementary cyclic arc if necessary, using zero total). By (A) all differences are positive; choose any intervening h. This is a representation of AMPLITUDES a, not the normalized squared weights p, by neighboring edges.

**No-adjacent-set concentration, globally.** Once b_i>0 is chosen on the cycle, the normalized amplitude vector a/sum a is exactly the law of a uniformly chosen endpoint of an edge sampled proportionally to b_i. In particular every independent set I of cyclic vertices (no two adjacent) satisfies sum_{i in I} a_i <= sum_{j not in I} a_j. Also a_i²=(b_{i−1}+b_i)²<=2(b_{i−1}²+b_i²). The edges incident to I are distinct when counted across vertices of I; each has its other endpoint outside I, whose a_j² includes that edge's b² term. Thus sum_{i in I} a_i² <= 2 sum_{j not in I} a_j², equivalently p(I)<=2/3 (strict for N>=3 by the positive cross terms outside I). This holds for every independent set, however large. Uniform sharpness follows by taking I to consist of the central node in the three-node cluster below; the amplitude bound 1/2 is sharp by a two-node cluster. It also implies two comparable neighboring-source labels, but not a lower bound on their physical gap. For N=2 one may take both b_i=a_1/2 for the duplicate-oriented cyclic edges; equivalently the independent sets have at most one node, so both bounds hold directly.

## 3. Sharp Renyi concentration hierarchy

For every real q>1 and N>=3, bounds sharp as suprema at each fixed N are

    sum_j p_j^q <= 2^{1−q}                             for 1<q<=2,
    sum_j p_j^q <= (2/3)^q+2(1/6)^q                   for q>=2.                     (C)

At q=2 the statements coincide. In particular the sharp maximum-atom supremum is 2/3; for 0<q<=2 the sharp Renyi entropy lower bound is log 2, including Shannon at q=1; for higher orders take minus log of the upper bound divided by q−1. For 0<q<2 this follows from monotonicity of Renyi entropy and the purity result, or Holder interpolation. For q>=2 here is the stronger sharp proof.

Scale the maximum amplitude to 1. If its normalized mass is <=1/2 then sum p^q<=2^{1−q}; that endpoint is included in the following maximum. Otherwise let v be the sum of all other squared scaled amplitudes. Then 1/2<v<1 by the adjacent triangle. Put R=(1+sqrt(2v−1))/2, so v=R²+(1−R)² and R in [1/2,1]. Each neighbor x satisfies x²+(1−x)²<=v since it and the other neighbor sum to at least 1. Hence x<=R. Every non-neighbor has square <=v−1/2<=R², since the two neighbors use at least 1/2 altogether. Thus the vector of the other squares, total v, is majorized by (R²,(1−R)²,0,...): R²>=v/2 and no coordinate is larger. Convexity of u^q bounds the full normalized q-sum by the q-sum of the triple (1,R²,(1−R)²)/(1+v).

These triples have first power sum 1 and second power sum 1/2 by the degenerate triangle identity. Their elementary symmetric polynomials e_1=1, e_2=1/4 are fixed. Their third is e_3=t²/[8(1−t)^3] with t=R(1−R) in [0,1/4], increasing in t. For 1/2<R<1 the three normalized probabilities x_1,x_2,x_3 are positive, distinct roots of L(X)=X³−X²+X/4−e_3. Along this family,

  d(sum_i x_i^q)/d e_3 = q sum_i x_i^{q−1}/L'(x_i) = q [x_1,x_2,x_3] X^{q−1}.

This second divided difference is positive for q>2 (zero for q=2), by convexity. By continuity the maximum is at R=1/2, giving (2/3,1/6,1/6); the endpoint R=1 gives (1/2,1/2,0), so the bound for maximum mass <=1/2 above is included. This proves (C).

Sharpness for N>=3 fixed: place three consecutive nodes at e^{−i eps},1,e^{i eps} and keep all other nodes fixed separated from 1 and each other. Their exterior h tends to one common positive constant; inverse derivatives are proportional asymptotically to (1/2,1,1/2) eps^{-2}, while those at all other fixed nodes stay bounded. The p-vector converges up to label order to (1/6,2/3,1/6,0,...). For a sharp Shannon and 0<q<2 example place just two nodes eps apart, leaving all others fixed separated: those two amplitudes are asymptotic to the same constant/eps, and p tends to (1/2,1/2,0,...). For N=2 this latter vector is exact for all configurations and the N>=3 q>2 supremum does not apply. The supremum purity 1/2 is approached by both constructions.

## 4. Native scope and a sharp failure of a stronger implication

These inequalities apply to the unmarked p used in TRACE-2068, before the independent reciprocal Gamma/Exponential factors of TRACE-2069/2070. Those factors do not preserve (A) or (C) in general. For bounded source entropy H(p)<=C, some p_j>=exp(−C) (because H>=−log max p); an immediate neighbor has p>=(exp(−C))/4. This locates two actual nearby ordered eigenphases but does not estimate their angular spacing beyond adjacency. In the native macroscopically equidistributed tower maximal circular gaps tend to zero; hence these two labels merge at angular macroscopic scale along a converging subsequence, not necessarily at unfolded scale 1/N. The new unconditional H>=log 2 does not force H to diverge.

Indeed even asymptotic circular equidistribution and a simple spectrum impose no divergent entropy: start from an equidistributed sequence of finite simple sets, move one node beside its immediate neighbor and choose its positive separation at level N so small that the entropy differs from log 2 by <1/N, possible by the fixed-N two-node limit and continuity (with 0 log 0=0). This changes one point out of N. This is a NONNATIVE comparator, not a counterexample for the literal U. No Planck bound, value of V_N, microscopic law or independent claim of publication priority is asserted.
