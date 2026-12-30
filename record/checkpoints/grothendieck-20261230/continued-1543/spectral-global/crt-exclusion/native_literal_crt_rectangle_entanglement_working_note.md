# Actual fixed-pin CRT tensor-rank exclusion by physical WKB rectangles (working note)

**Unregistered, not a local-law or J2 theorem.** Original odd-dimensional, zero-characteristic \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), no coupling average. This rules out direct CRT tensor (and fixed operator-Schmidt rank) norm-approximation mechanisms analogous to the changed imprimitive-symbol example in TRACE1798. It does not exclude arbitrary spectral clusters or reducing subspaces not induced by the CRT factors. No PR/main edits.

## 1. Fixed or slowly growing factor: exact Choi reduction

Let \(N=ab\) with \(a,b>1\) odd and coprime. CRT identifies \(H_N=H_a\otimes H_b\) by position residues. The Weyl copy of \(M_a\otimes I_b\) consists, up to scalar phases, of the labels in \(b(\mathbb Z/a)^2\subset(\mathbb Z/N)^2\); this follows directly from the raw Weyl formula and CRT inverses (TRACE1798 §2). Every nonzero centered label in it has size at least \(b\).

Let \(\Phi_a(X)=b^{-1}\operatorname{Tr}_b[U_N(X\otimes I_b)U_N^*]\) and \(\rho_a=J(\Phi_a)/a\), where J is the unnormalized Choi matrix. Equivalently \(\rho_a\) is the partial trace over \(\mathrm{HS}(H_b)\) of the unit Hilbert--Schmidt vector \(U_N/\sqrt N\), grouping output and input coordinates of each CRT factor. In normalized-HS Weyl bases the matrix of \(\Phi_a\) is the a²-by-a² compression of \(\mathrm{Ad}\,U_N\) to this Weyl copy. Its scalar coefficient is one, its scalar--traceless coefficients vanish, and all other coefficients are bounded by \(\epsilon_N=C N^{-\gamma}\) whenever the mixed-high estimate of TRACE1509 applies (in particular \(b\ge N^\kappa\) in that estimate's actual dimension scope). The Choi reshuffling is Frobenius-isometric in ordinary orthonormal operator bases, so

\[
 \|\rho_a-I/a^2\|_2^2=a^{-2}\|\Phi_a-\mathcal D_a\|_{\mathrm{superop,F}}^2 \le a^2\epsilon_N^2,\qquad
 \|\rho_a-I/a^2\|_1\le a^2\epsilon_N. 
\]

Here \(\mathcal D_a(X)=\operatorname{tr}_a(X)I_a\), and the last norms on density matrices are ordinary unnormalized Schatten norms. Hence whenever \(a^2\epsilon_N\to0\), the actual operator-Schmidt probabilities tend in total variation to the uniform a^-2 law. For an operator Schmidt rank at most k comparison V (not required unitary), the best normalized-HS error squared is the Schmidt tail, at least \(1-k/a^2-a^2\epsilon_N\). The Choi statement is a consequence of the registered mixed-high bounds, not asserted beyond their dimension scope. The next all-large-factor proof only needs one-step WKB, and is independent of TRACE1509.

## 2. Both CRT factors tending to infinity: physical finite rectangles of arbitrary fixed rank

Set \(d=k+1\), with k≥1 fixed, and \(s=4/a,\ t=4/b\). On the position lattice, a shift \(Ns=4b\) changes only the a coordinate, and \(Nt=4a\) changes only the b coordinate. Thus for any operator \(V=\sum_{\ell=1}^k V_{a,\ell}\otimes V_{b,\ell}\), every fixed input y and output rectangle satisfy

\[
 \det[\sqrt N V_{x+4bi+4aj,y}]_{0\le i,j<d}=0.
 \tag{1}
\]

All coordinates here are taken modulo N. There is no assumption on the matrices V_{a,l},V_{b,l}, and they may be chosen after observing U.

Use the exact raw four-branch WKB from `mathematics/fixed-map/four_branch_parametrix.md`, §§1--4. Write \(e(z)=e^{2\pi iz}\) and \(\mathcal U_N(X,Y)=\sqrt N e(-3N/8)U_{x,y}\) on \(X=x/N,Y=y/N\). On any fixed enlarged real endpoint box containing the sampled rectangles,

\[
 \mathcal U_N(X,Y)=\tfrac12\sum_{r=0}^3 A_{r,N}(X,Y)e(NS_r(X,Y))+O(N^{-1}),\quad A_{r,N}=a_{r,0}+N^{-1}a_{r,1},
 \tag{2}
\]

uniformly at sampled points; \(a_{r,0}>0\) by the real scalar leading transport. All fixed derivatives of the displayed amplitudes are uniformly bounded. The phases are the genuine real-analytic HJ phases at the literal τ, with initial \(S_r^0=-(3X^2-2X(Y+r)+3(Y+r)^2)/8\). Their corrections are 4-periodic in each endpoint separately, and

\[
 \left\|S_r-S_r^0-\frac{\tau}{2\pi}g\bigl(X,(Y+r-3X)/4\bigr)\right\|_{C^2}\le (10^{50}/2)\tau^2.
 \tag{3}
\]

These are precisely the cited source's ordinary midpoint symbol (including the mandatory q+1/2 term), sign, and explicit specified-time bound. In particular at the Fourier frequency \(v=(25/4,1/4)\) of the period-four endpoint torus, the first-order phase coefficient is \(c i^r\tau\), \(c=e(-\alpha/(2\pi))/(800\pi)\), by the source's coefficient \(B_7=1/200\). There is no other term at that frequency. Thus the v coefficient of \(\partial_{XX}(S_0-S_0^0)\) has magnitude at least 

\[
 (25\pi/128)\tau-(10^{50}/2)\tau^2> (25\pi/256)\tau.
 \tag{4}
\]

In particular \(S_{0,XX}\) is nonconstant analytic. For any nonnegative integer counts \(n_0,n_1,n_2,n_3\) with \(\sum n_r=d\), not all in r=0, the phase \(dS_0-\sum n_r S_r\) is **nonaffine**. Indeed its initial part is affine, while the v coefficient of its mixed derivative at first order has magnitude at least

\[
 (\pi/128)\tau\ \big|\sum_{r\ne0} n_r(1-i^r)\big|\ge (\pi/128)\tau\sum_{r\ne0} n_r.
\]

The remainder in that same coefficient is at most \(10^{50}\tau^2\sum_{r\ne0} n_r\), strictly smaller than the first-order lower bound at literal τ. Writing the remainder as \(\sum_{r\ne0} n_r(S_0-S_r)\) makes the bound valid for every fixed d, not just d below a τ-dependent cutoff.

Now put \(D_N(X,Y)=\det[\mathcal U_N(X+i s+j t,Y)]_{0\le i,j<d}\). Its entries are uniformly bounded and (2) expands the determinant into finitely many smooth oscillatory terms, up to o(1) entrywise (d fixed). Isolate all the terms in which every branch is r=0. Call their sum \(D_{N,0}\). The identity

\[
 NS_0(X+i s+j t,Y)=N S_0(X+i s,Y)+N S_0(X+j t,Y)-N S_0(X,Y)
 +16ij\int_0^1\!\int_0^1 S_{0,XX}(X+i s u+j t v,Y)\,du\,dv
\]

uses exactly \(Nst=16\), not an asymptotic commensurability. Factor row and column phases. Then

\[
 D_{N,0}=e(N\Psi_N(X,Y))B_N(X,Y),\quad
 \Psi_N=\sum_i S_0(X+i s,Y)+\sum_j S_0(X+j t,Y)-dS_0(X,Y),
\]

where \(B_N\to B=(a_{0,0}/2)^d\det[e(16ij S_{0,XX})]_{0\le i,j<d}\) in every fixed C^j norm on compact boxes. This uses only min(a,b)→∞, with no rate or relation between them. The determinant is a Vandermonde in powers of \(q=e(16S_{0,XX})\); it vanishes only where \(q^m=1\) for some \(1\le m<d\). By (4) and analyticity, these finite level sets (in a bounded derivative range) have area zero, hence \(\int|B|^2>0\).

Every remaining determinant term has a phase of the form \(\sum_i S_{r_i}(X+i s+\pi(i)t,Y)\) with at least one \(r_i\ne0\). Relative to \(\Psi_N\), it tends in C^2 to \(\Phi=\sum_i S_{r_i}-dS_0\), nonaffine by the preceding explicit coefficient test. Its scalar product with \(D_{N,0}\), normalized over the actual two-dimensional position grid, tends to zero. Here is the lattice justification (no equidistribution of τ or rational phases). First use a fixed smooth compact cutoff away from the boundary of the chosen real box. For the limiting nonaffine analytic phase, the set \(\nabla\Phi\in\mathbb Z^2\) has area zero, as the bounded gradient takes only finitely many possible integer vectors and for each the two analytic equations cannot both hold identically. Away from an arbitrarily small neighborhood of this set, use finitely many smooth rectangles where one component has distance at least \(\delta>0\) from the integers. This continues to hold for the moving phases, in C^2. Sum the sampled oscillatory term first in that coordinate. The consecutive phase increments are bounded away from integer aliases and have bounded total variation; discrete summation by parts gives O(1) for the unnormalized sum in that coordinate. The other coordinate costs O(N), hence normalized two-dimensional sum O(1/N). The removed grid fraction can be made arbitrarily small by choosing the neighborhood with null boundary; amplitudes are bounded. Finally remove the cutoff by the same area estimate. This proves the claimed vanishing for the genuine lattice even for all-large CRT factors with arbitrary divisibility coincidences.

Consequently by Cauchy and orthogonality to the finite rest,

\[
 \liminf_N \mathbb E_{x,y}|D_N(x/N,y/N)|^2\ge \frac1{16}\int_{[0,4]^2}|B|^2>0.
 \tag{5}
\]

The four-period endpoint box is allowable: the actual sampled matrix and its rectangle determinant are periodic with period N in each coordinate, so averaging over 4N-by-4N grid repeats the exact physical average 16 times. The cited WKB gluing holds on all these boxes and shifts. No branch label needs to survive grid seams separately. Alternatively any fixed interior cutoff in the fundamental box yields a positive lower bound.

Suppose now that operator Schmidt rank at most k matrices \(V_N\) approach \(U_N\) in normalized Hilbert--Schmidt norm. On the physical grid the scaled entries of their difference have mean square equal to that norm squared. For any fixed δ>0, all \(d^2\) entries in the actual shifted rectangle are δ-close except on a fraction at most \(d^2\delta^{-2}\|V_N-U_N\|_{2,N}^2\), by the exact permutation of grid indices at each shift. On the good set the entries of both matrices are uniformly bounded and the determinant is Lipschitz with a fixed d-dependent constant; its comparison determinant is zero by (1). On the bad set the **actual** determinant is bounded. First N→∞ and then δ↓0 show \(\mathbb E|D_N|^2\to0\), contradicting (5). More quantitatively, fixed positive lower bound (5) and this estimate give \(\liminf\inf_{\operatorname{Schmidt-rank}V\le k}\|V-U_N\|_{2,N}>0\), with a constant depending on k and τ only, uniformly over any sequence min(a,b)→∞. No unbounded comparison entries were multiplied on the bad set.

## 3. Explicit product-unitary separation on all-large CRT splits

For k=1, (5) can be bounded directly. The leading transport multiplier has absolute coefficient bounded by \(10^{20}\) from the source's fixed g derivative estimates and \(S_{0,XX}\) bound. Thus \(a_{0,0}\ge1/2\) and all leading \(a_{r,0}\le2\). Also 
\(\delta=S_{0,XX}+3/4\) has sup norm \(<1/32\) by (3) and the source's \(10^9\) derivative bound. Since \(16(-3/4)=-12\in\mathbb Z\), \(|e(16S_{0,XX})-1|\ge64|\delta|\). Therefore \(|B|\ge4|\delta|\) and (4), Parseval on the period-four endpoint torus, give
\[
 \liminf\mathbb E|D_N|^2\ge16(25\pi/256)^2\tau^2>\tau^2.
\]

For all sufficiently large N the scaled actual entries have sup norm ≤7 by (2). Hence \(|D_N|\le98\), so \(\liminf\mathbb E|D_N|\ge\tau^2/98\). For any product unitary V the scaled entries u,v have normalized grid L² norm one. The two-product determinant difference and Cauchy give \(\mathbb E|D_U-D_V|\le4\|U-V\|_{2,N}\) exactly; the comparison determinant is zero. It follows, conservatively, that
\[
 \liminf_{\min(a,b)\to\infty}\ \inf_{V_a,V_b\ \mathrm{unitary}}\|U_N-V_a\otimes V_b\|_{2,N}\ge \tau^2/1000.
\]

This is a fixed positive norm obstruction for the literal τ, not a microscopic bound on spectral displacements. In particular it cannot imply the absence of near-equal eigenphases: an entangling U can still possess repeated or clustered eigenvalues. The actual J2 and local weak law remain open.

## 4. Separate arbitrary CRT projector leakage from the clean two-observer gap

This is a direct corollary of TRACE2205, not a new expansion theorem. Suppose the complementary factor b≥N^ε for fixed ε>0. The clean observer D=Z^(N/b) acts only on b, so every X⊗I_b is fixed by AdD. Take E=U*DU (offset zero) and let P_D,P_E be the two cyclic twirl projections on normalized HS. On the centered one-copy space TRACE2205 gives \(\|(P_D+P_E)/2\|\le1-g\) with g≥c_ε>0. For \(Y=(X-\operatorname{tr}_aX I_a)\otimes I_b\), P_DY=Y, so \(\|P_EY\|^2\le(1-2g)\|Y\|^2\). Since \(P_E=(\mathrm{Ad}\,U)^*P_D\mathrm{Ad}\,U\), this implies the full CRT reduced channel has centered singular norm ≤√(1−2g). For any projector \(P=P_a\otimes I_b\) with α=rank(P_a)/a, arbitrary and adaptive,

\[
 N^{-1}\|P U(I-P)\|_{HS}^2=\tfrac12\|\mathrm{Ad}\,U P-P\|_{2,N}^2\ge g\alpha(1-\alpha).
\]

Indeed the projection of \((\mathrm{Ad}\,U-I)(P-\alpha I)\) to \((I-P_D)\) has squared norm ≥2gα(1−α). This holds in particular for the smaller CRT factor whenever b≥√N; both orientations if both factors grow polynomially. No positive-density reducing block within this CRT factor can approach exact reduction. A local block on the larger factor with complementary b genuinely small is not ruled out by this argument, and non-CRT projectors are outside scope. A constant channel gap alone does not exclude fixed operator Schmidt rank k≥2, which is why §2 is distinct.
