# The exact pressure sampling frame of the unheated map: global crystallization from one cluster, and a syndetic native exclusion

Use the actual zero-twist fixed-coupling tower \(N=41^n\), \(\tau=10^{-80}\), original eigenangles \(\theta_j\), \(\mu=N^{-1}\sum_j\delta_{\theta_j}\), \(\widehat\mu(m)=N^{-1}\operatorname{Tr}U_N^m\) up to complex conjugation. Distances on the physical circle are radians. Let \(P\) be the actual half-pressure in TRACE632 and \(q=\lfloor\log N/P\rfloor\), not a constant fraction of this length. For \(j\ge0\), \(\varphi_j\) is the degree-\(j\) orthonormal circle polynomial for \(\mu\), with positive leading coefficient. Use
\[
 K_b(z,w)=\sum_{j=0}^{b-1}\varphi_j(z)\overline{\varphi_j(w)},\quad
 K_b(z)=K_b(z,z),\qquad d\nu_b(z)=K_b(z)d\mu(z),\quad z=e^{i\theta}.
\]
Thus \(\nu_b\) has mass \(b\), not one. In particular \(K_q=q+O(1)\) uniformly by TRACE632 §3. The following conclusions all concern the same genuine, **unheated** original spectrum.

**I. Full-pressure sampling.** At every anchor \(a\), set \(\sigma_{a,N}=(q/N)\sum_{j,l\in\mathbb Z}\delta_{q(\theta_j-a+2\pi l)}\), with \(j\) running only over the \(N\) labels. All subsequential vague limits at arbitrary moving anchors are exact isometric sampling measures for the Fourier band \([-1/2,1/2]\) in the normalization \(du/(2\pi)\). In particular, writing \(s(x)=\sin(x/2)/(x/2)\) with removable value one, any such limit obeys the simultaneous continuum of coherent identities
\[
 \int s(x-u)s(u-y)\,d\sigma(u)=s(x-y).
 \tag{1}
\]
Every atom has mass at most one. For atoms of masses \(m_1,m_2\) at different points \(x,y\), \((1-m_1)(1-m_2)\ge m_1m_2 s(x-y)^2\), with the corresponding positive-semidefinite constraint on *every* finite list. One mass-one atom at \(x\) forces \(\sigma=\sum_{l\in\mathbb Z}\delta_{x+2\pi l}\) on the entire line.

**II. A global microscopic inequality from one local cluster.** Fix any anchor \(a\), \(0\le r\le r_0\) with \(r_0\) a small absolute system constant, and the actual ball \(B=B(a,r/q)\). Its *exact native load* and deficit are
\[
 L=\nu_q(B)=\frac1N\sum_{\theta_j\in B}K_q(e^{i\theta_j}),\qquad
 e=(1-L)_+ +r^2 .
\]
An empty ball has \(e\ge1\). There is a unique \(q\)-node circle quadrature representing the true prefix through \(q-1\) and containing \(a\); denote its nodes by \(\xi_j\), with \(\xi_0=e^{ia}\). Their weights are \(1/K_q(\xi_j)\). For \(0<w\le1\) the *actual* mass outside the union of their angular \(w/q\) neighborhoods is at most \(Cqe/w^2\). Consequently for every fixed \(H>0\), with \(A\) uniform on the full physical circle and \(C_N(H)\) the **ordered distinct label count** at torus distance \(\le H/N\),
\[
 \begin{split}
 \Pr\{\text{any original eigenangle in }B(A,H/N)\}
     &\le C_H\big[(qe)^{1/3}+q/N\big],\\
 C_N(H)/N &\ge c_H\min\{N/q,(qe)^{-1/2}\}-C_H .
 \end{split} \tag{2}
\]
The inequalities hold for *each* single test cluster even though their left sides measure the entire original spectrum; take the infimum of \(e\) for the first bound. No averaging of the anchor and no heat are used. If a sequence of anchors satisfies \(qe\to0\), the actual common-origin local weak law there converges to the empty process globally and the entire normalized microscopic distinct-pair count diverges. Conversely a nonvacuum unheated local weak limit forces an \(\Omega(1/q)\) exact load deficit in this sense along that subsequence. The converse to the sufficient vacuum test need not hold.

Locally the price is \(e\), not \(qe\): for a uniform additional offset in \([-1,1]/q\) about \(a\), the same hitting probability is \(\le C_H(e^{1/3}+q/N)\). Each quadrature tooth at physical distance \(\le R/q\), fixed \(R\), obeys
\[
 1-C_R e/w^2\ \le\ \nu_q(B(\arg\xi_j,w/q))
        \ \le\ 1+Cw^2,\qquad 0<w\le w_0
 \tag{3}
\]
for fixed small \(w_0\), with a larger \(C_R\). Thus every such tooth contains \(\gtrsim N/q\) literal labels in radius \(O_R(\sqrt e/q)\) for small \(e\). At the local pressure scale the true positions of these teeth are \(q(\arg\xi_j-a)=2\pi l+O_R(q^{-1})\) for each fixed neighboring index \(l\), in the natural lifts. The resulting bounded-Lipschitz distance on a fixed compact from the translated ordinary comb is \(O_R(e^{1/3}+q^{-1})\). These individual-tooth estimates are **around the true finite quadrature nodes**; no \(1/q\) floor is imposed on the cluster deficit itself. In unweighted counts one always has \( \# B \le (N/q)(1+C(r^2+q^{-1}))\), and such a nearly maximal count with an \(o(1)\) relative deficit gives the local statement. One must use the exact load for deficits finer than \(q^{-1}\).

**III. A genuine unconditional advance at the next physical clock.** Put \(s_N=\{\log N/P\}\). For every sufficiently high level with \(s_N\ge1/4\), the original \((q+1)\)-clock polynomial Gram has minimum eigenvalue bounded below by \(0.02\). Uniformly for every cluster above,
\[
                     e\ \ge\ c/q .                                          \tag{4}
\]
Such levels include at least three in *each five consecutive sufficiently high tower levels*, with no irrationality assumption. On **every** high level the analogous non-saturation statement holds at the preceding \(q-1\)-clock load (with \(q-1\) in the definitions). Thus the vanishing-defect hypothesis forcing global vacuum in (2) is actually excluded on a syndetic part of the unaltered tower. This does not exclude other causes of vacuum, give a lower hitting probability, or identify the original invariant density \(I\) or the fixed-\(\tau\) BGS limit.

## 1. Coherent cardinal sampling and its atom constraint

The direct previous input TRACE632 §2 is the *actual* \(q\)-clock Gram \(G=I+E\), \(G_{ij}=\int z^{i-j}\,d\mu\) (or its transpose with the conjugate column convention),
\[
 \|E\|_{\ell^1\to\ell^1}<.72,\qquad\sum_{ij}|E_{ij}|<2.5 .
\]
These bounds themselves are not new. On the pressure circle of length \(2\pi q\) use the centered cardinal kernel \(d_q(t)=\sin(t/2)/(q\sin(t/(2q)))\), equal to \(q^{-1}\sum_{l=0}^{q-1}\exp(i(l-(q-1)/2)t/q)\). Its sign after a period can depend on parity of \(q\); the paired integrand is periodic. Expand both finite sums in
\[
 \int d_q(x-u)d_q(u-y)\,d\sigma_{a,N}(u)=d_q(x-y)+O(1/q).                 \tag{5}
\]
Integrate here over one fundamental pressure period, including each label exactly once. The identity-matrix part is \(d_q\); every entry of the remainder has coefficient of modulus \(1/q\). The error bound \(2.5/q\) holds simultaneously at all \(a,x,y\), including off-diagonal coherences. Each unit pressure interval has uniformly bounded mass by TRACE632 §5 (also from the diagonal of (5)). For bounded \(x,y\), the integrand in a centered fundamental interval is \(O_R((1+|u|)^{-2})\); this follows from \(|\sin v|\ge 2|v|/\pi\) in the principal range and the circle triangle inequality. Hence discarding \(|u|>M\) costs \(O_R(1/M)\) uniformly for \(M\ge2R+2\). Compact convergence of the kernels gives (1) at every moving-anchor limit. The functions \(s(x-\cdot)\) are evaluation kernels of \(f(u)=\int_{-1/2}^{1/2}h(t)e^{itu}dt\) with norm \(\|h\|_2\), and span a dense subspace by Fourier uniqueness. Polarization and uniform pointwise convergence of norm-approximations extend (1) to the claimed isometry. For masses \(m_j\) at \(x_j\), dropping the complementary positive integral gives the Bessel inequality for the vectors \(\sqrt{m_j}e^{-itx_j}\), or
\(\big(\sqrt{m_i m_j}s(x_i-x_j)\big)_{ij}\preceq I\). If a mass-one atom occurs at \(x\), all the residual measure in (1) with \(y=x\) is on the other zeros of \(s(x-\cdot)\); inserting each of these grid positions into the same diagonal identity shows that its mass is exactly one.

## 2. A uniformly regular, exactly anchored cardinal system

The finite polynomial space of degree \(<q\) has the true \(\mu\)-inner product. Multiplication by \(z\) is a partial isometry on the degree-\(<q-1\) subspace \(D\) onto \(R=zD\). Its two defect spaces have dimension one; TRACE632 §4 extends it to a unitary and uses cyclicity of 1 for \(q\)-point quadrature. To require the prescribed node \(\xi_0\), take its evaluation vector \(k_0=K_q(\cdot,\xi_0)\). On \(D\), evaluation of \(zf\) is \(\xi_0 f(\xi_0)\); thus the projections of \(k_0\) onto \(D,R\) have equal norms and match under the partial shift up to the appropriate unit scalar. The remaining two defects therefore have equal norms. They cannot vanish: in that case \(k_0\) would be in both \(D\) and \(R\), and the partial shift would take \(k_0\) to \(\xi_0 k_0\), impossible for multiplication of a nonzero polynomial by \(z\) in this positive definite Gram. There is a unique unitary extension taking \(k_0\) to \(\xi_0 k_0\), since the single missing phase is determined. Cyclicity of 1 gives \(q\) distinct nodes; their evaluation vectors normalized by \(\sqrt{K_q(\xi_j)}\) are orthonormal, the measure weights their reciprocals. Conversely any such \(q\)-node quadrature produces this extension in its evaluation representation, ensuring uniqueness.

Here is the uniform input needed for **global** inverse bounds rather than only fixed neighboring teeth. Its proof is given to avoid applying a fixed-degree orthogonal-polynomial constant at increasing dimension. Let \(\Phi_l\) be monic orthogonal polynomials, \(s_l=\|\Phi_l\|_{L^2(\mu)}^2\in[.28,1]\) for \(l<q\) by the minimum quadratic form at monic polynomials and the monomial trial. For \(j+1<q\), solving the monic orthogonality equations on the first \(j+1\) monomials gives
\[
 |\Phi_{j+1}(0)|\le C\sum_{m=1}^{j+1}|\widehat\mu(m)|
       \le C e^{-P(q-j-1)}
\]
by TRACE632 (C4) and the uniform inverse column-sum bound from \(\|E\|_1<.72\). To see the elementary reflection bounds, write \(\Phi_j^*(z)=z^j\overline{\Phi_j(1/\bar z)}\). The polynomials \(z\Phi_j,\Phi_j^*\) are both orthogonal to \(z,\ldots,z^j\); their monic combination is \(\Phi_{j+1}=z\Phi_j+\Phi_{j+1}(0)\Phi_j^*\), by killing the remaining constant projection. Its squared norm obeys \(s_{j+1}=(1-|\Phi_{j+1}(0)|^2)s_j\), by orthogonality of \(\Phi_{j+1}\) to \(\Phi_j^*\). Thus \(|\Phi_{j+1}(0)|\le\sqrt{1-.28}<1\) and the sum of all these absolute values through \(q-1\) is uniformly bounded. On the unit circle the reversed polynomial has the same modulus. The products of \(1\pm|\Phi_{j+1}(0)|\) provide uniform positive lower and finite upper bounds for \(|\Phi_{q-1}|\), hence \(c\le|\varphi_{q-1}(z)|\le C\) at every \(z\).

Put \(h_j(z)=|K_q(z,\xi_j)|/\sqrt{K_q(z)K_q(\xi_j)}\). For each boundary \(z\), \(\sum_j h_j(z)^2=1\); for each \(j\), \(\int h_j(z)^2d\nu_q(z)=1\). The normalized evaluation direction varies at speed \(O(q)\) by differentiating \(G^{-1/2}(1,z,\ldots,z^{q-1})^t\) and its norm, as in TRACE632 §3. Hence \(1-h_j(z)^2\le C q^2 d(z,\xi_j)^2\), and distinct nodes are separated by \(c/q\). The exact polynomial \(K_q(\cdot,\xi_j)\) vanishes at all \(q-1\) other nodes, and has nonzero leading coefficient equal to the leading coefficient of \(\varphi_{q-1}\) times \(\overline{\varphi_{q-1}(\xi_j)}\). Thus, away from the nodes, the *entire* discrete cardinal family satisfies
\[
       {h_j(z)\over h_0(z)}
       = b_j {|z-\xi_0|\over|z-\xi_j|},\qquad
       b_j=
       {|\varphi_{q-1}(\xi_j)|/\sqrt{K_q(\xi_j)}
        \over|\varphi_{q-1}(\xi_0)|/\sqrt{K_q(\xi_0)}}\in[c,C].             \tag{6}
\]
No undistorted grid is substituted in (6). In a fixed \(R/q\) neighborhood of the anchor the actual nodes do approximate the regular grid to \(O_R(q^{-2})\) angular error: \(\sum_{ij}|(G^{-1}-I)_{ij}|\le C\) by the inverse column-sum bound and \(\sum|E_{ij}|\le2.5\). For the polynomial \(K_q(e^{ia+i u/q},\xi_0)/q\) this gives \(O_R(1/q)\) uniform approximation on complex compact disks by the ideal one-sided cardinal kernel, hence by \(e^{iu/2}s(u)\). Its simple zeros \(2\pi l\ne0\) each capture a unique zero at distance \(O_R(1/q)\) by a small-circle Rouché estimate. There are no other zeros on a fixed compact away from these disks for large \(N\); the true zeros are exactly the other quadrature nodes.

## 3. From near-saturation to the actual unlabeled spectrum

The anchored inequality \(h_0^2\ge1-Cr^2\) on \(B\) gives \(\nu_q(B)\le1+Cr^2\) and
\(\int_{B^c}h_0^2d\nu_q\le C e\). If \(z\) is distance \(>w/q\) from all nodes, separation gives \(\sum_j|z-\xi_j|^{-2}\le C q^2/w^2\) by summing a \(j^{-2}\) tail and isolating the nearest nodes. By (6), \(h_0^2\ge c w^2/q^2\) there. On a fixed \(R/q\) neighborhood of \(\xi_0\) this improves to \(c_R w^2\), using \(|z-\xi_0|\le R/q\) in (6). For \(w\ge r\), the off-grid region is disjoint from \(B\), giving
\[
 \mu(\text{global off-grid})\le C qe/w^2,\qquad
 \nu_q(\text{off-grid within }R/q)\le C_R e/w^2.
\]
If \(w<r\), the first bound is trivial as \(e\ge r^2\), and the second uses the uniform local mass bound. For \(\xi_j\ne\xi_0\) within \(R/q\), its integrated \(h_j^2\) outside radius \(w/q\) costs \(\le C_R e/w^2\): on \(B^c\) the ratio in (6) is bounded by \(C(1+|\xi_j-\xi_0|/|z-\xi_j|)\le C_R/w\); on \(B\), separation and small \(r_0\) give ratio \(O(r)\) and mass \(O(1)\). For the anchor itself use the outside-\(B\) integral when \(w\ge r\), otherwise the lower bound is trivial after adjusting constants. Upper tooth mass follows from its own \(h_j^2\) bound. This proves (3). Fixed-window BL comparison follows by transferring each tooth's mass within distance \(w\), using (3), the local off-grid bound, \(K_q/q=1+O(q^{-1})\) and the local node locations, then choosing \(w=e^{1/3}\). Zero deficit is interpreted by limits.

For (2), a uniform origin whose \(H/N\) window touches a covered tooth lies in one of \(q\) intervals of radius \(w/q+H/N\); their total probability is \(O_H(w+q/N)\). Every uncovered physical label covers at most \(2H/N\) radians. Combine with the global off-grid mass bound and take \(w=(qe)^{1/3}\), treating \(qe\) bounded below trivially. For the analogous local estimate use the independent uniform offset on \([-1,1]/q\), the bounded number of separated teeth there or within \(H/N\) of it, and \(\#\text{off-grid in this neighborhood}\le C(N/q)e/w^2\). For the pair inequality choose \(w=C'\sqrt{qe}\) when \(qe\) is small, so at least \(N/2\) genuine labels are covered. Partition the union into at most \(C_H(q+wN)\) cells of diameter at most \(H/N\), assigning overlaps to one cell. The sum of squared counts divided by \(N\) is at least \(c_H N/(q+wN)\) by Cauchy–Schwarz. Subtract the labeled diagonals (at most \(N\)). Large \(qe\) makes the lower bound trivial after changing constants, and limits handle \(e=0\). Vanishing hit probabilities on every fixed window imply the empty vague weak law; a nonempty limiting process has positive lower hitting probability on some open bounded interval along its subsequence. No unbounded count moment is passed through a weak limit.

## 4. Why the actual next clock excludes the most extreme loading on many levels

The physical estimate used to prove TRACE632 (C4) holds also at the single endpoint \(m=q\): the exact odd-sector trace and Gaussian modulus (5.4),(5.10)–(5.11),(8.7),(9.5) bound each individual root by \(e^{-S_m\phi/2}e^{Cm/N^2}(1+C\vartheta_0^m)\), while the real weighted periodic sum for \(-\phi/2-P\) is \(1+O(\vartheta_1^m)\). These inequalities apply to \(m=O(\log N)\) without a strict \(m<q\) endpoint; the role of \(q\) in TRACE632 is subsequent normalization of this estimate. Therefore \(|\widehat\mu(q-d)|\le e^{-P(s_N+d)}(1+o(1))\) for each fixed \(d\ge0\), and \(\le C e^{-Pd}\) for all \(0\le d<q\). Split the Gram for indices \(0,\ldots,q\) into left and right consecutive halves. Each diagonal block differs from the identity by \(o(1)\) in norm, since the nonzero frequencies there are at most \(\lceil q/2\rceil\). For its off-diagonal block index rows from the left edge by \(i\) and columns from the right edge by \(j\); lag is \(q-i-j\). Fix \(D\), bound the corner \(i+j\le D\) entrywise by \(e^{-P s_N}(1+o_D(1))e^{-Pi}e^{-Pj}\), and bound the omitted operator norm by \(\sum_{d>D}C(d+1)e^{-Pd}\). Positive entrywise domination of a complex matrix bounds its operator norm by that of the positive majorant applied to absolute coordinate vectors. Let \(D\to\infty\). Because the symmetric off-diagonal Gram part has norm the off-diagonal block norm (not twice it), we obtain
\[
 \lambda_{\min}(G_{q+1})\ \ge\
       1-\frac{e^{-P s_N}}{1-e^{-2P}}-o(1).                                \tag{7}
\]
At \(s_N\ge1/4\), \(P>.88\) implies the subtracted fraction is at most \(0.970\). Thus \(\lambda_{\min}\ge.02\) eventually. The preceding fixed-map pressure bound \(.88<P<.8814\) gives \(.213<\log(41)/P-4<.220\). For any five consecutive levels the five fractional parts are translates of \(\{0,\Delta,2\Delta,3\Delta,4\Delta\}\) with \(\Delta\) in that interval. The circular span of any three consecutive such points is at least \(\min(2\Delta,1-3\Delta)>1/4\); at most two can be in \([0,1/4)\). No equidistribution is used.

On these levels \(s_q=\|\Phi_q\|^2\ge.02\), so \(|\Phi_q(0)|\le\sqrt{1-.02}\). The reflection recurrence and the already uniform lower bound for \(|\Phi_{q-1}|\) give \(\inf_{\mathbb T}|\varphi_q|\ge c>0\); no full inverse column-sum bound at \(q+1\) was assumed. Consequently \(d\nu_{q+1}=d\nu_q+|\varphi_q|^2d\mu\ge(1+c'/q)d\nu_q\). The unit evaluation direction at degree \(q\) also has speed \(O(q)\) by (7), the uniform upper Gram bound from the same block argument, and the monomial vector derivative. Its anchor test on \(B\) gives \(\nu_{q+1}(B)\le1+Cr^2\). Hence \(1-\nu_q(B)\ge c''/q-C'r^2\), proving (4) (if \(r^2\ge c''/(2C'q)\) it is already automatic). With \(q-1\) in place of \(q\) on every level, TRACE632's existing uniform \(G_q\) conditioning and the proved lower \(|\varphi_{q-1}|\) give the identical conclusion.

**Sources, prior scope and sharpness.** TRACE632 §§2–5 already supplies exact endpoint-summable Gram control, tight whitened evaluation, finite unitary quadrature and comparison arrays matching the full true prefix/determinant. These are not new; the uniformly anchored, global inverse ratio (6), the true local and global microscopic payoff from one cluster, and the extra-clock syndetic exclusion (7) are the additions here. TRACE632 §2 cites the Gaussian modulus and native weighted-periodic estimate used at \(q\); the admitted literal pressure upper \(<.8814\) is also explicitly recorded in physical_native_fixed_tau_shrinking_seam_guard_union.md §4. Critical Fourier sampling and circle orthogonal polynomial quadrature are classical (for Paley–Wiener sinc kernels and sampling terminology, Poltoratski and Zhang, *Periodic approximations in inverse spectral problems for canonical Hamiltonian systems*, §3); all finite and limiting steps used here are derived. 02e07866 instead starts from a genuine extreme empty gap or an averaged CLAMP. Here the input to (2) is one heavy true near-point, no gap, transform extremality, heat or simple spectrum required. Any conclusions about original invariant intensity \(I=1\), \(C_N=o(\log N)\), the signed pair constant, or BGS remain open.
