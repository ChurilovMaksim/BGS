# A single actual literal aperture, exact logarithmic prefix, and a continuous full-Sine comparison curve with prescribed canonical energy

On the original zero-character tower \(N=41^n\), fix the actual unmodified propagator \(U_N=e^{iN10^{-80}A_N}M_N\). Let \(H=\lfloor c\log N\rfloor\) for a sufficiently small fixed \(c>0\). Write \(V_N(B)=N^{-2}\sum_m w(m/N)|\operatorname{Tr}(B^m)|^2\), \(w(t)=(4-16|t-3/2|)_+^2\), and \(v_N=N^{-1}\sum_m w(m/N)\), its exact Haar expectation, tending to \(8/3\). For **any** \(b_N\to\infty\) with \(b_N=o(N/\log N)\), the following objects exist at every sufficiently large literal level:

* ONE input-dependent physical subspace \(E_N\) of dimension \(O(N/\log N)\), and a continuous path of unitaries \(B_{N,s}=W_{N,s}U_N,\ 0\le s\le1\), with \(W_{N,s}\) equal to the identity on \(E_N^\perp\). Thus the entire rectangular operator \(P_{E_N^\perp}B_{N,s}=P_{E_N^\perp}U_N\) is unchanged, for **every** input vector and every \(s\), not merely its eigenvalue data.
* At every \(s\), the actual determinant and the true complex scalar traces for **every** integer \(1\le |h|\le H\) are exactly preserved. The common-origin weak point law tends to unit Sine₂ **uniformly** on this whole path (equivalently, for every selection \(s_N\)).
* The lower endpoint has \(V_N(B_{N,0})\to8/3\) but strictly below both \(v_N\) and \(8/3\) at each sufficiently large level. The upper endpoint has \(V_N(B_{N,1})>b_N\). Hence for **every** value between \(\min(v_N,8/3)\) and \(b_N\), including \(v_N\) and \(8/3\) separately, there is an exact finite-level hit on the very same path. Every such selection still has the same weak Sine₂ limit. The two endpoints may be taken simple; simplicity is not required along the intervening path.

This is a non-identifiability theorem for observations of the true fixed map. The actual \(U_N\) itself obeys the observation constraints; it need not be on the path, and neither its own canonical limit nor its own weak law is asserted. The aperture is selected, not an arbitrary given aperture or a typical Haar one. The rank scale here is an upper bound, not a sharp lower bound for all apertures.

## 1. Sizes, a CUE bulk with controlled energy, and a paired low block

Set \(q=H+1,\ l=\lceil\sqrt{Nb_N/q}\rceil,\ K=2ql,\ R=\lfloor N^{1/3}\rfloor,\ M=N-K-R\). Hence \(K=o(N)\), \(K/\sqrt N\to\infty,\ R\log N=o(K),\ M/N\to1\), and \(K/q=o(N/\log N)\). Pull a CUE configuration of size \(M\) back to the full circle of unfolded circumference \(N\) without changing its angular phases. A deterministic simple such bulk can be chosen with the following simultaneous properties:
\[
 \max_{h\le H,\ h\ge1}|\operatorname{Tr}_{\rm bulk} B^h|\le N^{1/4},
 \quad V_{\rm bulk}=(M/N)v_N+o(K/N),
 \quad \sup_x \#\{{\rm bulk}\cap[x,x+1]\}=O(\log N),
 \tag{1}
\]
and its own uniformly recentered point process converges weakly to unit Sine₂. The bulk energy here has the full \(N\)-normalization and the full \(N\)-frequency weights.

Here are elementary joint-probability details. The first claim holds with probability tending to one by the true low CUE trace variance \(h\) and a union bound \(O(H^2/\sqrt N)\). For positive band frequencies \(a,d\ge M\) the labelled four-shift determinant calculation in canonical_cold_packet_nongaussian_witness_and_literal_tower_veto.md §2 gives exactly
\[
 {\rm Cov}(|p_a|^2,|p_d|^2)=M^2{\bf1}_{a=d}-(M-|a-d|)_+ .
\]
Thus the unscaled mean at each such frequency is \(M\), and the variance of the displayed bulk energy is \(O(1/N)\) by nonnegativity of the weights. This proves energy concentration on the \(o(K/N)\) scale by Chebyshev and \(K/\sqrt N\to\infty\). For occupancy, after unfolding to circumference \(N\) each factorial correlation of order \(j\) is \(\le(M/N)^j\le1\). On any fixed interval of length two, \(\Pr(\#\ge k)\le2^k/k!\), and \(O(N)\) such intervals cover all unit bins. Finally the expectation of the origin-averaged Laplace test of a compact positive function tends to its sine value from the explicit projection kernel; its variance tends to zero by introducing two independent uniform origins. Their circular separation tends to infinity in probability, on which the off-diagonal compact kernel blocks vanish by the geometric series bound \(C/(1+\operatorname{dist}_N)\); the two-window Fredholm expansions converge to independent sine laws by the factorial bound. A countable diagonal choice makes all these properties simultaneous. No assertion about a typical sample of \(U_N\) is made.

Place \(K\) special labels in \(K/2\) equally spaced pairs. In unfolded units adjacent labels within each pair are at distance exactly \(1/3\) and their centers are spaced by \(2N/K\). The angle of the whole pattern is freely rotatable at this stage. All powers \(1\le h<q\) vanish on this block (the centers already form a \(K/2\)-clock with \(q\mid K/2\)). Its normalized Fourier vector is zero except at \(K/2\mid m\), and there its absolute trace divided by \(K\) is \(|\cos(\pi m/(3N))|\le\sin(\pi/12)\) in our band. A one-dimensional Riemann sum at step \(K/(2N)\) therefore gives
\[
 V_{\rm pairs}\le(2\sin^2(\pi/12)+o(1))(K/N)v_N .
\]
Choose a single rotation giving a nonpositive energy cross term with the chosen bulk: its integral over the angle is zero since \(w(0)=0\). Coincidences can be excluded: if the cross term is not identically zero it is strictly negative on an open set, and only finitely many rotations are forbidden. This bulk-plus-pairs step genuinely lowers the reference by a fixed positive multiple of \(K/N\); an ordinary regular \(K\)-grid would not give that loss.

## 2. Restoring the exact native prefix and determinant at negligible energy cost

The literal short trace estimate (TRACE113, in the form (1) of native_exact_prefix_tagged_universality_and_near_maximal_energy.md) gives \(\max_{1\le h\le H}|\operatorname{Tr}U_N^h|\le C N^{1/4}\). Fill the remaining \(R\) labels by two regularly spaced reserve grids, sizes \(R_1,R_2\sim R/2>2H\), using the exact small Fourier correction from §4 of the same prior source (we use a smaller reserve). The mismatch \(G\) including the bulk and paired block is \(O(N^{1/4})\). Choose rotations \(\alpha_1,\alpha_2\) subject to \(R_1\alpha_1+R_2\alpha_2=c_0\bmod2\pi\) to match the determinant, accounting for the two grid signs and existing bulk. On the first grid \(t_j=2\pi j/R_1\) set
\[
 d_j(y)=\sum_{h=1}^H\left[\frac{y_h e^{-iht_j}}{i hR_1}
        +\overline{\frac{y_h e^{-iht_j}}{i hR_1}}\right].
\]
The real displacements sum to zero. Discrete orthogonality makes the derivative at zero of the vector of powers exactly the identity in \(y\) after removing \(\alpha_1\). On \(\|y\|_\infty\le2G\), \(\max|d_j|\le C(1+\log H)G/R_1\); the nonlinear remainder has Lipschitz norm \(O(H^2(1+\log H)^2 G/R_1)=o(1)\), by \(|e^{iu}-1|\le |u|\) in its first derivative. Consequently the contraction \(y\mapsto g-\mathrm{remainder}(y)\), where \(g_h\) is the rotated target mismatch, solves all the equations exactly. Negative powers follow by conjugation. The first grid's angular displacement derivative as a function of its original position is \(\le 2H\|y\|_\infty/R_1=o(1)\). Both reserve grids therefore have internal unfolded spacings \(\gg N/R\), uniformly over determinant-compatible rotations.

As in that same prior proof, one may select a simple union: vary the two rotations in opposite directions while their determinant sum is fixed. The Lipschitz dependence of the contraction solution on \(g\) implies \(|\Delta d_j|\le C H(1+\log H)G|\Delta\alpha_1|/R_1=o(|\Delta\alpha_1|)\). The corrected first grid phases move strictly with \(\alpha_1\), while the second grid moves in the opposite direction. Avoid finitely many crossings with the fixed bulk, fixed pairs and other grid on a short rotation interval.

The physical squared-tent kernel satisfies
\[
 \left|N^{-1}\sum_m w(m/N)e^{2\pi imz/N}\right|
 \le C/(1+\operatorname{dist}_N(z,0)^2).
\]
Indeed the compact piecewise quadratic \(w\) has finite second-derivative measure, so the sum of absolute second differences of its lattice samples is \(O(1/N)\); discrete integration by parts twice gives the bound away from zero, and its height is \(O(1)\). In the combined low spectrum the maximum unit-bin count is \(O(\log N)\) by (1), the sparse pairs and the two separated reserve grids. For each reserve label the sum of absolute interaction kernels with the whole spectrum is \(O(\log N)\), so addition of the whole reserve changes the squared canonical energy by at most \(O(R\log N/N)=o(K/N)\), regardless of the prefix-dependent rotations. Combining §§1–2 gives, with a fixed \(c_1>0\),
\[
 V_{\rm low}\le v_N-c_1K/N .
 \tag{2}
\]
On \(N=41^n\) one has \(v_N=8/3-32/(3N^2)+8/N^3\) (TRACE834). Moreover \(V_{\rm low}\to8/3\): by Cauchy the low block vector changes the bulk norm by at most \(O(\sqrt{K/N})\) and its reserve has the above negligible energy cost. We now freeze this one low target.

## 3. Realize the low target from the true native operator on a small subspace

In unfolded units denote \(\Delta(Z)=\sup_I|\#Z(I)-|I||\) over all circular arcs. The short true trace bound gives \(\Delta(U_N)=O(N/H)\), and *the same bound applies to the low target with identical first \(H\) powers*. This is the deterministic trace-to-discrepancy implication of TRACE1586 (native_growing_exterior_sine_resampling.md §2), or the finite Erdős–Turán inequality with normalized moments \(\le C N^{-3/4}\). Both directions of the estimate are for all arcs, not just fixed probes. Thus the supremum count difference between the two configurations is \(O(N/H)\).

The cyclic-interlacing argument in sharp_diverging_port_rank_for_full_cold_sine_and_canonical_replacement.md §1 realizes this target by \(B_{N,0}=W_0U_N\) with \(\operatorname{rank}(W_0-I)=O(N/H)\): the minimum rank is the oscillation of the circular prefix count difference, equivalently the maximum arc count difference. This rotation of eigenvectors preserves the desired target's phases but does not generally preserve the original eigenbasis. Set \(E_0=\operatorname{ran}(W_0-I)\); normality means \(W_0\) fixes \(E_0^\perp\) pointwise.

## 4. A single physical boundary ray for each movable \(q\)-clock

The paired pattern splits into \(L=K/q=2l\) disjoint \(q\)-clocks of centers \(\gamma_j\) in radians, each contributing the eigenphases \(\gamma_j+2\pi k/q,\ 0\le k<q\). In its orthogonal reducing subspace for the above **actual** \(B_{N,0}\), choose the Fourier basis in which the restriction is \(e^{i\gamma_j}\) times a cyclic shift. One coordinate ray \(v_j\) in that basis is a boundary port. Left multiplication on it by \(e^{i\varphi_j}\), and identity on its orthogonal complement, rotates each root in that clock through \(\varphi_j/q\) as a multiset: the new \(q\)-th power is multiplied by \(e^{i\varphi_j}\), and its characteristic polynomial is the cyclic product polynomial. The rest of the spectrum is exactly unchanged. Put \(E_N=E_0+\operatorname{span}\{v_1,\ldots,v_L\}\); since \(L=o(N/H)\), its dimension is \(O(N/H)\). Both the boundary phases and \(W_0\) act identically on \(E_N^\perp\), so the entire projected rectangular operator stays exactly fixed along every path below.

Choose tiny offsets \(\zeta_j\), distinct with \(\sum\zeta_j=0\) and \(\max|\zeta_j|=o(N^{-1})\). Move the \(j\)-th clock center to \(\beta+\zeta_j/q\). Determinant preservation for the total block is precisely
\[
 K\beta-q\sum_j\gamma_j+\sum_j\zeta_j=0\bmod2\pi .
\]
There are \(K\) possible common placements \(\beta=\beta_0+2\pi a/K\). Choose generic tiny offsets in the zero-sum hyperplane to avoid collisions of the endpoint with the finitely many fixed eigenangles for all these placements; \(L\to\infty\). Every placement is physically realized using the **same fixed rays**. Pick real lifts \(\varphi_j\) of \(q(\beta-\gamma_j)+\zeta_j\) with \(\sum\varphi_j=0\), possible by the determinant equation. The phases \(e^{is\varphi_j}\) give the continuous path with determinant fixed at all \(s\); alternate choices of lifts only permute roots of a clock at the endpoint. All the powers \(1\le |h|\le H=q-1\) remain exactly invisible on every \(q\)-clock, so the native prefix remains exact throughout.

At the endpoint restrict to \(m\) divisible by \(q\) but not by \(K\). The moving block trace is \(K e^{im\beta}\) times \(L^{-1}\sum_j e^{i(m/q)\zeta_j}=1+o(1)\) after factoring the phase and total mass, uniformly over the band. The cross term with the fixed bulk and reserves averages to zero over the \(K\) possible placements since \(K\nmid m\). Choose one placement where the **weighted sum** of these cross terms is nonnegative. The true band is nonnegative also outside the selected clocks, so
\[
 V_{\rm high}\ \ge\ (1-o(1))\frac{K^2}{N^2}
       \sum_{q\mid m,\ K\nmid m} w(m/N)
   =(8/3-o(1))\,\frac{K^2}{Nq}>b_N .
\]
Here the full \(q\)-multiple sum is \((N/q)(8/3+o(1))\); omitting multiples of \(K\) costs \(O(1+N/K)=o(N/q)\), and \(K=2q\lceil\sqrt{Nb_N/q}\rceil\). No modewise favorable-phase assumption has been made.

At every parameter the **same** \(M\) true bulk phases remain present. Relative to that bulk, the extra \(R+K=o(N)\) labels change the common-origin mean of a compact positive Laplace test with profile \(f\) by at most \((R+K)\|f\|_1/N\), uniformly in their positions and multiplicities. This proves the claimed uniform weak Sine₂ even at the high-energy endpoint; it does not assert local uniform integrability of its pair counts. The finite map \(s\mapsto V_N(B_{N,s})\) is continuous; (2) and the upper endpoint give the stated exact individual finite calibrations, with no universal crossing parameter claimed.

**Prior scope.** TRACE113 and TRACE1586 provide the actual trace and discrepancy estimates. The prior native_exact_prefix_tagged_universality_and_near_maximal_energy.md already gives arbitrary admissible tagged point laws and near-maximal divergent energies with exact native prefixes/determinants, including its sparse Fourier reserve and discrete comb phase averaging; the subsequent exact_native_prefix_full_joint_secular_universality.md strengthens that joint law. Existing finite port surgery and rank-one interlacing are also prior (including the independent same-day three-port work). What is added here is a strict, jointly typical cold *lower* endpoint, the one fixed physical aperture preserving the full true rectangular observation, and an entire continuous path with exact prefix/determinant, uniform local Sine₂ and every prescribed intervening canonical value. It is not a theorem that the physical unaltered \(U_N\) lies on this path.
