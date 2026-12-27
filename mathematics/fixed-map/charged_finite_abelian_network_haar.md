# Charged finite-abelian network cancellation from two complementary independent bases

**Companion to BGS-TRACE-1897.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Prospective companion to the actual equal-sum high-order phase law. This supplies a broader network version, not a hypothesis of independent phases. It applies to arbitrary finite abelian groups and actual positive root amplitudes whenever the stated transform input and positive normalization are available.

Let \(G\) be finite abelian, \(|G|=D\). Fix \(r\ge1,s\ge2r+1\), an integer \(r\times s\) matrix \(C\), weights \(w_i:G\to[0,\infty)\) with total masses \(Z_i>0\), and phases \(\theta_i:G\to\mathbb R/\mathbb Z\). For \(a\in\mathbb Z^s\), define the unnormalized root transform
\[
 F_{i,a_i}(\lambda)=\sum_{x\in G} w_i(x)e(a_i\theta_i(x))\overline{\lambda(x)},\quad
 L_i^2=\sum_{x\in G}w_i(x)^2,\quad e(t)=e^{2\pi i t}.
\]
Sample the product positive law conditioned on \(C x=0\) in \(G^r\). Write \(M_0=\sum_{Cx=0}\prod_i w_i(x_i)\), assumed nonzero. Suppose \(a\ne0\) and select a nonempty charged subset \(J\subseteq\{i:a_i\ne0\}\). Suppose there are disjoint sets \(B_1,B_2\) of \(r\) columns each, avoiding all of \(J\), such that the two maps \(C_{B_\nu}:G^r\to G^r\) are automorphisms. Unimodular column minors suffice for every finite abelian group. Set \(K_j=\sup_\lambda|F_{j,a_j}(\lambda)|\) for \(j\in J\). Then
\[
 \left|\mathbb E\left[e\Big(\sum_i a_i\theta_i(x_i)\Big)\mid Cx=0\right]\right|
 \le \frac{\prod_{i\in B_1\cup B_2}L_i\;\prod_{j\in J}K_j
             \prod_{i\notin B_1\cup B_2\cup J}Z_i}{M_0}.
 \tag{1}
\]
The bound does not require the matrix \(C\) itself to be unimodular, nor any distributional independence after conditioning.

**Proof.** Fourier inversion for the exact group equation represents the charged numerator as the integral over the normalized uniform dual group \(\widehat G^r\) of
\[
 \prod_{i=1}^{s} F_{i,a_i}\big((C^T\gamma)_i\big)
\]
(up to the harmless common conjugation convention of the characters). For each basis, the dual map \(\gamma\mapsto ((C^T\gamma)_i)_{i\in B_\nu}\) is an automorphism by duality. Hence the squared \(L^2\)-norm of the product of those \(r\) factors is precisely \(\prod_{i\in B_\nu}L_i^2\) by normalized Plancherel, independently of the charges. The remaining factors are bounded by \(K_j\) on \(J\) and the trivial total masses otherwise. Apply Cauchy–Schwarz once to the two products. Divide by the true positive \(M_0\). This proves (1).

## Positive exact normalization for a genuinely broader class of networks

Suppose \(s=2e\) and columns come in pairs \(c_l,-c_l\) with equal positive weights \(w\) on both occurrences. Then, regardless of their phases,
\[
 M_0=\int_{\widehat G^r}\prod_{l=1}^e
       \big|F_{0}((c^T\gamma)_l)\big|^2\,d\gamma
       \ge D^{-r} Z^{s}.
 \tag{2}
\]
Indeed the integrand is nonnegative, and the trivial dual point alone contributes this amount. This lower bound does not approximate the conditional measure and is exact at every finite dimension. Equal-sum shore constraints admit a different Jensen lower bound and are also covered by (1).

A useful concrete class is any connected finite multigraph with at least two vertices and no bridges. Select one orientation of each edge, and use the reduced vertex-edge incidence matrix \(C\) with both \(c_l\) and \(-c_l\) for each pair of root variables. The constraints are exact equality of incoming/outgoing root-coordinate sums at every vertex (one redundant vertex row deleted). For any charged coordinate \(j\), choose a spanning tree avoiding its underlying edge; one exists precisely because that edge is not a bridge. The positive and negative copies of the tree give two disjoint bases not containing \(j\). Their reduced incidence minors are triangular with diagonal \(\pm1\) after successive leaf deletion, so they are unimodular. Combining (1)–(2) with common \(w,Z,L,K\) gives
\[
 \big|\widehat\rho(a)\big|\le D^r L^{2r} K_j / Z^{2r+1}.
 \tag{3}
\]
More generally, if removal of the underlying edges touched by a charged subset \(J\) leaves a connected graph, both copies of a surviving tree avoid \(J\), giving the product of all selected charged transform caps and the stronger denominator \(Z^{2r+|J|}\).

## Actual periodic-root specialization

For the literal periodic-root group \(G_m\) of the native map, common macroscopic clock \(m\asymp N\), take the genuine positive primitive half-density \(w=|\beta_{N,m}|\) and actual full orbit phase for each root, with the same rooted convention. The already reviewed pressure and auxiliary-charge estimates give \(D\asymp e^{Hm}\), \(Z\asymp e^{Pm}\), \(L=O(1)\), and a uniform charged cap \(K_j\le C|a_j|N\exp(C|a_j|)\) for any nonzero integer charge on the full physical phase (the fixed compact macroscopic band is essential; constants may be taken for that band). Thus for every fixed paired bridgeless incidence graph with \(r\) retained vertices and \(P-r(H-2P)>0\), the actual full joint conditional angular moments at every nonzero fixed charge converge exponentially to zero:
\[
 |\widehat\rho(a)|\le C_{C,a}\,N\,
          \exp\big(-[P-r(H-2P)]m\big).
\]
There is also a raw signed conclusion for any paired connected incidence graph (bridges permitted): when all charges are nonzero, pick the positive and negative copies of any spanning tree, and take \(J\) to be all \(s-2r\) remaining coordinates. Before dividing by \(M_0\), (1) gives
\[
  \left|\sum_{Cx=0}\prod_i w(x_i)e(a_i\theta_i(x_i))\right|
   \le L^{2r}\prod_{j\in J}K_j
   =O_{C,a}(N^{s-2r}).
\]
For a tree, \(s=2r\) and \(J=\varnothing\); apply the same proof by Cauchy to the two basis products alone, giving \(L^{2r}\) with no remaining factors. There is no exponential mass factor in this raw bound. It also holds with some zero charges whenever the selected two bases cover all of their coordinates, but it does not supply a little-oh improvement at the natural trace-cap degree. Returning to the bridgeless normalized bound (3), the native literal pressure is extremely close to \(H/2\), but the precise admissible graph sizes are determined by this strict inequality, not an unrestricted growing-graph assertion. The same bound with \(\exp(C|a_j|)\) gives an exponential margin for charges in a sufficiently small fixed multiple of \(m\). By finite-dimensional Fourier approximation to boxes or continuous tests, the conditioned joint angular law tends to Haar on the entire phase torus; rates can use the growing frequency bound. The condition \(C x=0\) is on actual group labels, not on synthetic rephased orbits. This statement includes root coincidences: no claim about distinct geometric orbits after the network conditioning is made here. No estimate for the unnormalized residual at the precision of the pinned canonical statistic follows, since \(M_0\) can be exponentially large. The all-order BGS spectral law therefore remains open.
