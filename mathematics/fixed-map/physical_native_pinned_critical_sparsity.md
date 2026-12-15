# Critical-scale position anti-sparsity at the pinned kick

**BGS-TRACE-758.** 15 December 2026. A position-space statement at the critical square-root scale for the unchanged map. **No microscopic spacing or form-factor conclusion asserted.** All limits below are through odd N with the actual \(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), zero character.

## K1. Statement

The proof is also a criterion for other unitary sequences: the conclusions of K1 and K10 use only the fixed-even-power position parametrix in K2 with a finite number of sheets, nonvanishing mixed derivatives, and their analytic non-product condition. K2 verifies these assumptions for the literal pinned family. The eigenbasis statement in K9 additionally uses its uniform position quantum ergodicity from TRACE-750.

Let \(\psi_N\) be unit vectors with
\[
  \|(U_N-\lambda_N)\psi_N\|_2=o(1),\quad |\lambda_N|=1,\qquad
  \sum_i|\psi_N(i)|^2\delta_{i/N}\ \Longrightarrow\ \nu,\qquad
  \nu\le C\,dx.
\]
Write \(K=\sqrt N\), not necessarily integral. For **every** fixed \(D<\infty\),
\[
 \sup_{|A|\le DK}\sum_{i\in A}|\psi_N(i)|^2\longrightarrow0.          \tag{K1}
\]
The sets need not be intervals, regular, separated, or nested. Equivalently for every fixed \(c>0\), the mass on \(|\psi_N(i)|^2\ge c/K\) tends to zero (use a small c to recover (K1)). K10 below substantially weakens the weak position hypothesis. In particular (K1) holds in the density-one sense for any orthonormal eigenbasis and uniformly in **mean** over such bases, also allowing arbitrary rotations within shrinking spectral clusters: see K9 below. We do not assert a uniform conclusion for every individual eigenvector. The result rules out positive mass on one sparse residue class at modulus comparable to \(\sqrt N\), as well as on arbitrary sets of that size.

## K2. Fixed powers and a non-product mixed Hessian

The only semiclassical input needed here is the fixed-power sheet representation in mathematics/spectral_research/proofs/research_round7_2026_10_21/r7_return_all_fixed_powers_phase_separation.md §§2–4,8 (the fixed-time input of TRACE-481). For each **fixed** j the position entries of \(U^j\) are a finite sum of matrices, up to \(o(1)\) operator norm by (8.2), of the form
\[
  B_{x,y}=K^{-1}a(x/N,y/N)e(N\Phi(x/N,y/N)),\qquad e(u)=e^{2\pi i u}. \tag{K2}
\]
A constant scalar of modulus one is immaterial. The amplitudes and real phases are smooth on a neighborhood of the closed square; the phases are real analytic on the plane. The mixed derivative \(H=\Phi_{12}\) is nonvanishing there, bounded away from zero on each fixed compact set. In particular a sum of such matrices has entries \(O_j(1/K)\). We will use the stronger fact that for every **even** \(j\ge2\) no one of these H is a product \(f(s)g(t)\) on any rectangle. The assertion holds equally after interchanging the variables or conjugating the phase.

Here is a verification for the physical family. In momentum-reflected coordinates \((t,r)\), let \(Q(t,r)\) be the output position of the j-fold classical lift and \(P(t,r)\) its reflected momentum, and write \(S^j=\left(\begin{smallmatrix}a_0&b_0\\c_0&a_0\end{smallmatrix}\right)\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\). By (3.8) \(Q_r>0\). Solve \(Q(t,r)=s\) for the initial reflected momentum \(r=r(s,t)\), and let \(p(s,t)\) be the resulting final reflected momentum. The action identities on each sheet give \(H(s,t)=r_s(s,t+\ell)\) for an input deck translate \(\ell\), since ordinary initial momentum is the negative of the derivative in the second action variable and also the negative of the reflected initial momentum. The signs in what follows would not affect factorization. The determinant-one identity gives \(p_t=-r_s\). Deck covariance gives
\[
  r(s+b_0,t)=r(s,t)+1,\qquad p(s,t+b_0)=p(s,t)-1
\]
(the second shift uses input lattice vector \((b_0,-a_0)\), with output \((0,-1)\)). Thus each \(b_0\)-period integral of \(r_s\) in **either** variable equals one. If H were a product on any rectangle, the analytic cross-ratio identity
\[
 H(s,t)H(s',t')-H(s,t')H(s',t)=0
\]
would extend everywhere, giving a global product; the two constant period integrals then force H constant.

To exclude constancy compute at the fixed points \((q,p)=(0,0),(1/2,0)\), using unreflected map \(F=\Phi_{-\tau}\circ L\) in the source, \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\). From the exact shifted symbol
\[
 g=\cos7\theta+r_0(\theta)/10+r_0(\theta)\sin\theta/100
    +r_0(\theta+\pi)\cos(2\pi p-\alpha)/100-1/10,\qquad
 r_0(\theta)=(1-\cos7\theta)(1+\cos\theta),\quad\theta=2\pi q,
\]
both are critical, the only nonzero Hessian entry is \(g_{qq}\), and it has opposite signs: \(g_{\theta\theta}=-49+98/10+2\cos\alpha/100\) at zero, \(49+2/10+98\cos\alpha/100\) at \(\pi\). Both positions are fixed modulo the lattice under L. The negative-time flow derivative there is a lower shear with lower left \(\tau g_{qq}/(2\pi)\). Therefore DF has the same upper right \(-4\) and distinct traces \(6-4\tau g_{qq}/(2\pi)>2\). For a real determinant-one matrix with trace \(2\cosh\chi>2\), the upper right of its jth power is its upper right times \(\sinh(j\chi)/\sinh\chi\), strictly increasing as a multiplier for \(j\ge2\) (pair opposite exponentials). Reflection negates the upper right. Consequently \(Q_r\) and its inverse \(r_s\) are nonconstant, as claimed. This is precisely where a bare, arithmetically resonant Fourier or metaplectic matrix can fail the argument.

## K3. Any nonnegligible subset has a fixed-time return

If A is any set with \(\mu_N(A)=\|P_A\psi_N\|^2\ge\delta>0\), put \(f=P_A\psi_N\). Here and below \(P_A\) is the position projection. Then \(\langle\psi_N,f\rangle=\mu_N(A)\), and for each fixed L
\[
 \left\|L^{-1}\sum_{a=0}^{L-1}\lambda_N^{-2a}U^{2a}f\right\|
       \ge\mu_N(A)-o_L(1).
\]
Its squared norm is at most \(1/L+\max_{1\le a<L}|\langle f,U^{2a}f\rangle|\). Choosing L large depending only on \(\delta\) shows that some fixed even positive power gives a scalar bounded away from zero, passing to a subsequence as needed. In particular any sets of \(o(K)\) sites have vanishing mass by (K2) and the trivial bound \(\|P_A B P_A\|\le C_j |A|/K\). More generally positive mass cannot be carried by a sequence with \(|A|/K\to0\).

Assume (K1) fails. After removing sites of weight \(<c_0/K\) for a sufficiently small fixed \(c_0>0\), a set \(A=A_N\) of size \(\le DK\) still has positive mass bounded below. Thus every subset of A with at least \(\epsilon K\) sites carries mass at least \(c_0\epsilon\). In addition every weak limit of the empirical measures \(K^{-1}\sum_{x\in X}\delta_{x/N}\) of subsets \(X\subset A\) has density \(\le C/c_0\). Here the unit interval can be cut at zero; a possible boundary at the cut has zero limiting mass. Use the fixed-time return above **on this trimmed set**, and (K2) to fix a single sheet and constant \(\delta_1>0\) with
\[
          |\langle P_A\psi_N,B P_A\psi_N\rangle|\ge\delta_1.           \tag{K3}
\]
No singular vector with an assumed spatial distribution has been substituted.

## K4. Reciprocal boxes and uniform integrability at the dual scale

Use ordinary lattice distances after cutting at zero. Let \(1\le g\le C_1K\) be an integer and \(M\ge1\) fixed. Suppose \(X\subset A\) has at most M sites in any interval of length g (in lattice units). For a fixed-power sheet (K2), and intervals \(I,J\) of length at most \(N/g\) in lattice units,
\[
            \|P_{X\cap I} B P_{X\cap J}\|\le C_{B,C_1} M/g.           \tag{K4}
\]
We give the sampling details. The cases of bounded g are immediate from (K2) and \(|A|\le DK\) or the ordinary fixed-power bound below. On the two intervals in physical units, each length \(\le 1/g\), subtract \(\Phi(s,t_0)+\Phi(s_0,t)-\Phi(s_0,t_0)\) from the phase, using centers \(s_0,t_0\). This only multiplies the sampled matrix on its two sides by unit-modulus diagonal matrices. The resulting phase has first derivatives \(O(1/g)\) on the support of smooth cutoffs to the intervals enlarged by \(O(g/N)\), since \(g^2\le C_1^2N\). Choose smooth cutoffs equal to one there with fixed enlarged supports on the scale \(1/g\), inside the smooth chart for large g. Use the continuous integral kernel
\[
          \sqrt N\,a(s,t)e(N\Phi_{\rm sub}(s,t))
\]
with these cutoffs. The operators with this kernel and its derivatives \((g/N)^{j+k}\partial_s^j\partial_t^k\), for \(j,k\in\{0,1\}\), have \(L^2\)-operator norms \(O_{B,C_1}(1)\). Indeed their amplitudes and any fixed number of scaled derivatives \(g^{-1}\partial_s,g^{-1}\partial_t\) are bounded: differentiating the phase factors in the amplitudes uses \(g\,\partial\Phi_{\rm sub}=O(1)\), and \(g^2/N=O(1)\). The kernel of each product with its adjoint is bounded by
\[
  C (N/g)\,[1+N|s-s'|/g]^{-2}
\]
by integrating twice in t on scale \(1/g\), using \(|\Phi_t(s,t)-\Phi_t(s',t)|\gtrsim|s-s'|\) from the nonvanishing mixed derivative. Schur's test proves the norm bound.

To sample, for \(h=g/N\) express each value of a smooth one-variable function at the site z as its average on \([z,z+h]\) plus an integral of its derivative against a kernel bounded by one there (the fundamental theorem of calculus). In each variable separately this expresses the evaluation using the function and \(h\) times its derivative with both averaging weights bounded by \(1/h\). Any unit \(\ell^2\) combination of these weights has \(L^2\) norm \(\le(CM/h)^{1/2}\) by bounded overlap; endpoints are immaterial. The two applications and the continuous norm bound cost \(CM/h\), and (K2) is \(1/N\) times the continuous kernel. This proves (K4). In particular no regular-spacing or arithmetic assumption on X is made.

As a result, for **every** \(\epsilon>0\), one can remove at most \(\epsilon K\) sites from such an X so that in the remaining set each cell of a fixed partition into intervals of length \(N/g\) (last one possibly shorter) has at most \(C_\epsilon K/g\) sites. Otherwise a subsequence with a diverging threshold \(C_\epsilon\) would give at least \(\epsilon K\) sites in \(o(g)\) cells, hence a positive-mass subset. Its compression of each fixed even power has norm \(o(1)\) by block Schur using (K4) for each pair of those cells and the fixed finite sheet sum plus the **single** operator error in (8.2). This contradicts K3. Constants here can depend on fixed M and \(C_1\). This uniform integrability, not mere weak convergence at fixed macroscopic resolution, will justify smoothing discrete sums at a moving scale.

## K5. A scale with sparse inputs and many clustered outputs

Keep the sheet and \(\delta_1\) of (K3). Let M be a large fixed integer to be chosen below. For each point of A record the least lattice radius containing at least \(M+1\) points of A about it. This exists for large N since \(|A|\gtrsim K\) by (K3). Sort A by these radii, breaking ties arbitrarily. Split the sorted list into L consecutive groups of sizes differing by at most one, with L a sufficiently large **fixed** constant independent of M. The block diagonal of B for these groups has norm at most
\(\|a\|_\infty (D/L+1/K)\) by the entry bound. Discarding it in (K3) leaves a scalar with modulus at least \(\delta_1/2\). At least one off-diagonal group pair therefore satisfies
\[
  |\langle P_Y f,B P_X f\rangle|\ge\delta_2=\delta_1/(2L^2),          \tag{K5}
\]
where the sparse group X has larger or equal recorded radii than Y. If the opposite order occurs, take the adjoint, and fix that choice along a subsequence. The amplitude, phase and Hessian properties remain valid. Both groups have at least \(c K\) sites for \(c>0\) independent of M: use (K5) and the entry bound. Set g equal to the smallest recorded radius in X. Each interval of length \(<g\) contains at most M sites of X, so the length-g bound in K4 holds with \(2M+2\). Also \(g=O_M(K)\) by \(|X|\ge cK\). The set Y is covered by at most \(DK/(M+1)\) intervals of length \(4g\): choose greedily disjoint closed radius-g balls centered at points of Y until maximal. Each contains at least \(M+1\) sites of A, and the doubled balls cover all Y. Assign each point of Y to just one such doubled ball.

In particular this argument selects the scale without assuming that a positive fraction of the nearest-neighbor gaps is comparable to any one number. The large M must be chosen only after constants in the next two paragraphs are fixed; those constants will be independent of M.

## K6. Large correlations at diverging lattice separations

For \(y\in Y\) write
\[
 r_y(x)=K^{-1/2}a(y/N,x/N)e(N\Phi(y/N,x/N))\,{\bf1}_{x\in X}
\]
for the rows of \(\sqrt K\, B P_X\) (using the orientation of (K5)). Their norms are at most \(C_2=\sqrt D\|a\|_\infty\), enlarged to one if needed. By (K5) the sum of \(|r_y f|^2\) on Y is at least \(K\delta_2^2\). Thus at least \(c_2K\) of these rows are high, meaning \(|r_y f|\ge c_3>0\), for positive constants independent of M. For any cluster with k high rows at least \(c_4 k^2\) ordered pairs of them have
\[
   \left|\sum_x r_y(x)\overline{r_{y'}(x)}\right|\ge c_5,             \tag{K6}
\]
where \(c_4,c_5>0\) are independent of M. Indeed multiply each row by a phase aligning its value on f. Their sum has norm at least \(k c_3\) since \(\|f\|\le1\). Expand its squared norm, using the bound \(C_2^2\) for each pair and e.g. \(c_5=c_3^2/2\).

We claim that for every fixed distance cutoff D' and all sufficiently large N, a row y has at most \(C_3\) partners satisfying (K6) and \(|y'-y|\le D'\). The constant \(C_3\) is **independent of D' and M**. To see this, pass to any subsequence where \(K^{-1}\sum_{x\in X}\delta_{x/N}\) converges to \(v(t)\,dt\); its density is bounded by \(C/c_0\). For each fixed integer d, the row inner product with \(y'=y+d\) converges, uniformly in \(s=y/N\), to
\[
 I_d(s)=\int_0^1 v(t)|a(s,t)|^2 e(-d\Phi_1(s,t))\,dt .
\]
This follows from Taylor expansion at fixed d and weak convergence on the compact family of test functions parametrized by s. The map \(t\mapsto\Phi_1(s,t)\) is monotone with derivative uniformly bounded away from zero. Changing variables and folding to the unit circle gives a density with uniformly bounded \(L^2\) norm, independently of v and M, since the range is bounded. Parseval gives \(\sum_{d\in\mathbb Z}|I_d(s)|^2\le C_4\) uniformly in s. For the finite set \(|d|\le D'\) and large N this bounds the number in the claim by \(C_3=1+4C_4/c_5^2\). The subsequence argument proves the same eventual bound without a selected limiting v.

Now take a fixed \(k_0>2C_3/c_4\) and M so large that clusters with fewer than \(k_0\) high rows together contain at most \(c_2K/2\) such rows, using K5's covering count. All preceding bounds hold with these choices. For each fixed D' and large N each remaining cluster has at least \(c_4 k^2/2\) ordered good pairs separated by \(>D'\). Thus we can select at least \(c_6K\) **distinct** first coordinates y and for each a partner \(y'\) in the same cluster satisfying (K6) with
\[
           D_N\le |d_y|=|y'-y|\le 4g,\qquad D_N\longrightarrow\infty, \tag{K7}
\]
taking a slowly increasing cutoff by diagonal selection. In particular \(g\to\infty\). Partner coordinates need not be distinct. The disjoint assignment of Y sites to clusters ensures the first coordinates are distinct, and the normalized counting measures of these selected y, after division by their number and scaling positions by N, have only absolutely continuous weak limits by K3.

## K7. Smoothing at the actual reciprocal scale

For each selected pair in (K7) write
\[
  h_y(t)=a(s,t)\overline{a(s',t)}
          e\!\left(N(\Phi(s,t)-\Phi(s',t))\right),\qquad
 s=y/N,\quad s'=y'/N .
\]
Uniformly on a fixed neighborhood of \([0,1]\), \(|h_y|\le C_5\) and \(|h'_y|\le C_5 g\), by smoothness and \(|y-y'|\le4g\). Formula (K6) is the lower bound \(c_5\) for the modulus of \(K^{-1}\sum_{x\in X}h_y(x/N)\). Use K4 to discard at most \(\epsilon K\) sites of X with \(\epsilon C_5<c_5/4\). Spread each remaining point mass \(1/K\) uniformly on an interval centered there of length \(\kappa/g\) in physical units, for \(0<\kappa<1\) fixed so that \(D C_5\kappa<c_5/4\). The resulting density \(v_N\) has bounded \(L^2\) norm independent of N: a point belongs to spreading intervals from at most two reciprocal partition cells (up to endpoints), each carrying at most \(C_\epsilon K/g\) sites. Thus \(\|v_N\|_\infty\le 3 C_\epsilon/\kappa\), with total mass at most D. Extend the smooth chart slightly across the endpoints to accommodate the spreading. The derivative estimate bounds the **entire** smoothing error by \(D C_5\kappa\), with no factor for counting boxes or selected rows. Hence for all the selected first coordinates y,
\[
                  \left|\int v_N(t)h_y(t)\,dt\right|\ge c_5/2.         \tag{K8}
\]

## K8. Non-product mixed derivative forces asymptotic row orthogonality

Take a subsequence along which the empirical law of the selected s converges to an absolutely continuous measure. For two independent s values from that limit, the functions \(H(s,t)=\Phi_{12}(s,t)\) and \(H(\tilde s,t)\) are not proportional as functions of t almost surely. Indeed by K2 there exist two fixed t values such that their two-point cross determinant is a nonzero analytic function of \((s,\tilde s)\). Its zero set has Lebesgue area zero (by the one-variable analytic identity principle and Fubini, or here by taking the ratio of the two evaluations, nonconstant and analytic with nonvanishing denominator).

For any pairs of sequences tending to two such nonexceptional values, the \(L^2\) inner products of \(h_y,h_{\tilde y}\) on a fixed compact extension of the unit interval tend to zero. To check this, divide the phase difference by \(D_{\max}=\max(|d_y|,|d_{\tilde y}|)\to\infty\). Along a further subsequence the two signed ratios converge to \(u,v\) with \(\max(|u|,|v|)=1\). Taylor's theorem and \(g=O_M(K)=o(N)\) give convergence in \(C^2\) of the scaled phases to
\[
                  -u\Phi_1(s,t)+v\Phi_1(\tilde s,t).
\]
Its derivative is not identically zero by nonproportionality of the two H profiles. Delete small neighborhoods of its finitely many zeros and integrate by parts on the complement, where the scaled derivatives are bounded away from zero and amplitude derivatives bounded. Sending the excluded length to zero proves the claim. The argument includes arbitrary nonzero or zero limiting ratio of the smaller spacing to the larger.

Consequently the mean of the absolute Gram entries of these \(h_y\) tends to zero. Explicitly, on each compact region where the two-point cross determinant has modulus at least \(\xi>0\), the previous sequential argument is uniform by compactness, including the two spacing ratios. The limiting proportion in the remaining closed region of determinant modulus at most \(\xi\) tends to zero as \(\xi\downarrow0\), by weak convergence of the product empirical law and its absolute continuity. Gram entries are uniformly bounded. On the other hand (K8) lets us choose phases aligning the integrals of these functions against the **same** \(v_N\). Their phased average has \(L^2\) norm bounded below by \(c_5/(2\sup_N\|v_N\|_2)\) by Cauchy, whereas its squared norm is at most the mean absolute Gram entry just shown to vanish. This contradiction proves (K1).

## K9. Eigenbasis consequence and limits of scope

For any orthonormal eigenbasis or arbitrary rotations inside spectral clusters of maximal width \(o(1)\), TRACE-750 gives \(\|B_N-J_N\|_{\ell^2\to\ell^2}=o(1)\) where \(B_N(x,j)=|\psi_j(x)|^2\) and \(J_N(x,j)=1/N\). In particular for every fixed continuous test f the mean squared deviation of the corresponding position integrals from their uniform spatial mean tends to zero. The same holds for any choice of these bases along the sequence. If a positive fraction of the basis had critical-scale mass bounded away from zero, a diagonal selection over a countable dense family of tests would give vectors violating K1 with the Lebesgue weak limit; each such vector is an \(o(1)\) quasimode. Hence
\[
 \frac1N\sum_{j=1}^N \sup_{|A|\le D\sqrt N}
                      \sum_{i\in A}|\psi_j(i)|^2=o(1)
\]
for each fixed D, also for the indicated cluster bases. This gives no explicit rate, no bound on a possibly exceptional eigenstate with a singular weak limit, and no universal bound on \(\sum_j|\psi_j(x)|^4\) at a prescribed site. It does not by itself estimate the unmarked signed Heisenberg band.

## K10. Singular submass and deterministic counting refinement

In fact let \(\psi_N\) satisfy only the quasimode condition, with **no** regularity assumption on its limiting position measure, and \(A_N\) be arbitrary sets of at most \(D K\) sites. Pass to any subsequence on which
\[
  \mu_N=\sum_x|\psi_N(x)|^2\delta_{x/N}\Longrightarrow\nu,\qquad
  \mu_N|_{A_N}\Longrightarrow\sigma,\qquad
  K^{-1}\sum_{x\in A_N}\delta_{x/N}\Longrightarrow\kappa .
\]
Then \(\sigma\) is singular relative to Lebesgue measure and \(0\le\sigma\le\nu_{\rm sing}\). Moreover \(\sigma\ll\kappa\). In particular (K1) holds whenever \(\nu\) is absolutely continuous, with no density bound, or whenever all limiting unweighted counting measures of the prescribed sets \(A_N\) are absolutely continuous, **regardless of the limiting state**.

Here is a direct proof. First, K3's preliminary fixed-power argument for \(o(K)\) sets did not require a regular weak limit. It implies \(\sigma\ll\kappa\): if a compact \(\kappa\)-null set carried positive \(\sigma\) mass, choose shrinking open neighborhoods with boundaries null for both limits and \(\kappa\) masses tending to zero. A slow diagonal choice would yield \(o(K)\) sites carrying positive mass, impossible. Regularity of finite measures proves the assertion.

If \(\sigma_{\rm ac}\) had positive mass, choose a fixed B so large that sets of Lebesgue length \(\le D/B\) carry less than half that mass under \(\sigma_{\rm ac}\). For each fixed L partition the circle into L equal intervals with endpoints avoiding atoms of both \(\sigma,\kappa\). Remove all cells I with \(\kappa(I)> B/L\). Their combined length is \(\le D/B\); the retained cells therefore carry a fixed positive mass of \(\sigma\). For all sufficiently large N for this L, the retained sites in \(A_N\) carry a fixed positive mass of the **original** \(\psi_N\) and each retained cell has at most \(2BK/L\) of those sites. Make a diagonal choice of \(L=L_N\to\infty\) sufficiently slowly. Every limiting normalized counting measure of these retained sites and of their subsets is bounded above by \(2B\,dx\), by covering any interval by whole cells with at most two partial endpoint cells. This remains true after the lower amplitude trim of K3. K3–K8 now give exactly the same contradiction as before: their upper density input only concerned these unweighted empirical measures, and fixed-time returns apply to projections of the original quasimodes, not to an assumed new quasimode on any subset. Thus \(\sigma_{\rm ac}=0\). Since \(\sigma\le \nu\) it follows that \(\sigma\le\nu_{\rm sing}\).

For example, the conclusion is uniform over all residue classes for all moduli \(q_N\) between \(c\sqrt N\) and \(C\sqrt N\), for fixed \(0<c<C\), and all quasimode sequences. Indeed these site sets have sizes \(O(\sqrt N)\), and on any interval of length u their counts are at most \(uN/q_N+2\), so their limiting normalized counting measures have bounded density. The same applies to every set with spacing at least \(c\sqrt N\) in lattice units. This is not a uniform assertion for *arbitrary* \(O(\sqrt N)\) sets and states with singular limiting measures.
