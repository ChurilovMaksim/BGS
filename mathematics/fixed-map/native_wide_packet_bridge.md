# Exponential Gaussian packet bounds and an all-compatible wide tracking bridge

Registered scope: **BGS-TRACE-972**.

We use the original kicked cat map at the literal coupling \(\tau=10^{-80}\), odd \(N\), zero physical boundary character, and clocks in a fixed positive compact band of \(m/N\). The analytic input is the exact one-step plane kernel. We prove a global overlap bound and use a **new** tracking radius
\[
\rho_N=(\log N)^{-a},\qquad a>0 ,
\]
to compare signed frame-root coefficients with the exact W6 coefficients. The frame and the physical operator are unchanged; only the truncation is new.

## 1. Global plane packet bound

Put \(h=(2\pi N)^{-1}\), \(t_*=\tau/(2\pi)\), and let \(V\) be the exact plane lift at this time. The common unit phase used for the physical Bloch normalization is immaterial for overlap magnitudes. Equations (25) and (28) of [the exact amplitude proof](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md) give the exact kernel
\[
K_V(Q,q)=C_h e^{iF(Q,q)/h}B_h(Q,q),\qquad
 |C_h|=(8\pi h)^{-1/2}.
\]
The amplitude \(B_h\) is uniformly bounded and holomorphic on a fixed horizontal product strip over the entire real \((Q,q)\)-plane. The real generating function \(F=F_0+G\), with \(F_0(Q,q)=-(3Q^2-2Qq+3q^2)/8\), has uniformly bounded Hessian on a smaller complex strip. On the real plane \(F_{Qq}\) is bounded away from zero positively, by the explicit short-time bound on \(G_{Qq}\); see also [the Gaussian contour reduction](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md). The canonical graph of \(F\) is the actual plane lift \(\widetilde F\), in the convention \(p=-F_q\), \(P=F_Q\).

A fixed squeezed Gaussian Weyl packet with centre \(z=(q_0,p_0)\) has, up to a unit scalar, the form
\[
\psi_z(q)=c_\nu h^{-1/4}
 \exp\left[-\frac{\nu(q-q_0)^2}{2h}
             +\frac{i p_0(q-q_0/2)}h\right],
\qquad \Re\nu>0,
\]
with fixed \(\nu\). This allows the adapted fixed covariance. In the exact overlap with \(z'=(Q_1,P_1)\) the analytically reflected analysing Gaussian has width \(\bar\nu\). Write \(X=(Q_1,q_0)\), \(u=(Q,q)-X\), and
\[
 \Phi(Q,q)=F(Q,q)-P_1(Q-Q_1/2)+p_0(q-q_0/2),
 \qquad
 b=\nabla\Phi(X)=(F_Q(X)-P_1,F_q(X)+p_0).
\]
The prefactors in the two-variable overlap integral have total modulus \(O(h^{-1})\).

If \((Q_*,P_*)=\widetilde F(q_0,p_0)\), the real twist bound gives
\[
 |F_q(Q_1,q_0)+p_0|\ge c|Q_1-Q_*|,
 \qquad
 |P_1-P_*|\le |F_Q(Q_1,q_0)-P_1|+C|Q_1-Q_*|.
\]
The reverse bounds follow from the bounded Hessian. Thus \(|b|\) is uniformly comparable to the true planar mismatch \(d=\|z'-\widetilde F(z)\|\), globally.

Shift the two integration contours by \(iv\), where \(v=\kappa b/\max(1,|b|)\) and \(\kappa>0\) is a sufficiently small fixed constant. By the complex Hessian bound and reality of \(\Phi\) on the real slice,
\[
 \Im \Phi(X+u+iv)\ge b\cdot v-C(|u|+|v|)|v|.
\]
The real parts of the shifted packet quadratics and Young's inequality bound the full exponential by
\[
 \exp\!\left[\frac{-c_0|u|^2-b\cdot v+C_0|v|^2}{h}\right].
\]
Here \(b\cdot v=\kappa\min(|b|^2,|b|)\) and \(|v|^2\le\kappa^2\min(|b|^2,|b|)\), so a fixed sufficiently small \(\kappa\) absorbs the positive term. The contour shift is valid one coordinate at a time: intermediate imaginary vectors have the coordinate signs of \(b\), so the same estimate, with \(b\cdot v\ge0\), gives integrable Gaussian decay on the vertical sides. All contours stay within the fixed strip. Cauchy's theorem and then dominated convergence give the shift. The two-dimensional Gaussian integral is \(O(h)\), cancelling the prefactor. Thus
\[
 |\langle\psi_{z'},V\psi_z\rangle|
 \le C\exp[-cN\min(d^2,d)].                                         \tag{1}
\]
The constants are uniform for all real planar centres. In particular (1) is summable in the distant integer aliases, not just for a nearest representative.

## 2. Wide tracking, all compatible fibres, and exact winding

Use the original tight Gaussian analysis frame of [TRACE-959](physical_native_frame_encounter_union.md). Its analysis map \(B_1\) is an isometry, with entries \(N^{-1/2}\langle\psi_z,\cdot\rangle\) for the normalized torus packets. Define \(A^{(\rho)}\) by keeping precisely the links of \(B_1U_N B_1^*\) whose next centre is within torus distance \(\rho_N\) of the physical image of the input centre. This is not the fixed log-Planck truncation.

Use the same phase-corrected plane lift and normalized combs as in [TRACE-960](physical_native_frame_winding_bridge.md). At a time-\(m\) compatible character \(\chi\), the actual fibre at date \(i\) is \(\chi_i=\chi\circ L^{-i}\), with \(\chi_m=\chi\). On a retained link let \(d_i\in\mathbb Z^2\) be the unique tracking lift: the target representative plus \(d_i\) is within \(\rho_N\) of the plane image. The unique nearby term in the periodization pairing has character factor \(\chi_{i+1}(d_i)\), because its deck index is \(-d_i\) and the pairing uses the conjugate character. All other terms sum to \(O(e^{-cN})\) by (1). On a deleted link every alias is at least \(\rho_N\) from the image; the finitely many near aliases contribute \(O(e^{-cN\rho_N^2})\), and the rest have exponentially decaying sums. The normalized packet factors differ from their plane normalizations by \(O(e^{-cN})\) uniformly in the characters, as in TRACE-960.

The modified fibre edge on retained links is
\[
 A^{(\rho,\chi)}_i(z_{i+1},z_i)
  =\chi_{i+1}(d_i)A^{(\rho)}(z_{i+1},z_i)
\]
and is zero elsewhere. Its difference from the exact normalized fibre edge is \(O(N^{-1}e^{-cN\rho_N^2})\) per entry. Schur's bound on the \(N^2\) frame labels gives operator error \(\varepsilon_N\le C N e^{-cN\rho_N^2}\). The exact edges have operator norm at most one by tightness, and the modified edges have norm at most \(1+\varepsilon_N\). The \(m\)-link telescope and the final trace dimension \(N^2\) cost only polynomial factors in \(N\). At \(m\asymp N\) the trace error is \(O(e^{-c' N\rho_N^2})\), uniformly over the entire compatible group, with no union factor over characters.

Every retained cyclic record has a genuine periodic shadow. Build its plane lifts by \(n_{i+1}=Ln_i+d_i\) and \(r_i=z_i+n_i\), with \(n_0=0\). Then \(r_m=r_0+n_m\). The residual \(r_{i+1}-\widetilde F(r_i)\) has size \(O(\rho_N)\) and is periodic on the twisted lift. Writing \(\widetilde F=L+E\), solve for the cyclic correction with the bounded stable/unstable Green inverse for \(u_{i+1}-Lu_i\) and contraction for the small Lipschitz perturbation \(E\). This gives \(O(\rho_N)\) shadow distance uniformly in \(m\). The correction is cyclic, so the exact root has winding \(n_m\) modulo \((L^m-I)\mathbb Z^2\). Periodic expansivity gives uniqueness. The character product along the record is exactly
\[
 \prod_{i=0}^{m-1}\chi_{i+1}(d_i)
   =\chi\!\left(\sum_{i=0}^{m-1}L^{m-1-i}d_i\right)
   =\chi(n_m).
\]

Let \(t^{(\rho)}_x\) be the signed sum of the retained one-shore weights whose actual rooted shadow is \(x\), and let \(\beta_x\) be the exact W6 coefficient in the same common plane phase. The trace estimate and exact W6 Fourier readout on the compatible group give
\[
 \left\|\widehat{t^{(\rho)}}-\widehat{\beta}\right\|_\infty
        \le e^{-cN\rho_N^2},
 \qquad
 \left\|t^{(\rho)}-\beta\right\|_{\ell^2}
        \le e^{-cN\rho_N^2}.                                      \tag{2}
\]
The second statement uses normalized finite-character Parseval, not a count of winding classes. For the W6 exact plane trace and common scalar, see [the odd trace identity, equations (7.8) and (8.5)](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), [the exact W6 sector factorization](physical_native_exact_wiener_sector_harmonics.md), and TRACE-960. These are absolute Fourier-sup and \(\ell^2\) bounds, not pointwise relative estimates on individual coefficients.

For example, (2) transfers any polynomial-operator-norm test between the true-root coefficient vectors. It also transfers a same-cube mask with disjoint blocks of at most \(2^k\) rooted vertices when \(k=o(N\rho_N^2)\): the block operator norm is at most \(2^k\), whereas \(\|\beta\|_2=O(1)\) by [TRACE-614](physical_native_orbit_assignment_entropy.md). If a separately constructed family of such cubes is used, this transfers its marked sum but does not estimate its exterior. In particular the natural Gaussian \(W\) in these applications is evaluated on actual shadow roots, with the norm control of TRACE-960, rather than replaced by the widened packet-centre hard mark below.

## 3. Full-clock hard encounter before projection

Choose a fixed \(C_{\mathrm{close}}>2C_{\mathrm{shadow}}\), where \(C_{\mathrm{shadow}}\rho_N\) bounds centre-to-shadow distance in the preceding construction. On retained pairs of raw records use the full-clock hard marker \(D_j\) testing that the two centres, with relative origin \(j\), are at distance at most \(C_{\mathrm{close}}\rho_N\) at every date. Each \(D_j\) is exactly the corresponding rotation relation of the actual rooted shadows:
\[
 D_j=1 \quad\Longleftrightarrow\quad x=F^j y.
\]
If the roots agree with this rotation, the two tracking errors suffice for the forward estimate. If the centre test holds, the two orbits stay within a fixed expansivity tolerance at every date for sufficiently large \(N\); periodicity gives the converse. Cyclic rerooting preserves \(t^{(\rho)}_x\) along one geometric orbit by cyclic reindexing of actual cut frame paths.

Let \(p_m(x)\) be the least period of \(x\in\operatorname{Fix}F^m\). The genuine unprojected hard Boolean union \(1-\prod_j(1-D_j)\) has signed trace exactly
\[
 \sum_x p_m(x)|t^{(\rho)}_x|^2,
\]
whereas the raw linear sum \(\sum_jD_j\) has trace \(m\sum_x|t^{(\rho)}_x|^2\). Their difference is supported on proper periods. Their number is \(O(m\lambda^{m/2})\) by conjugacy to \(L\); the actual W6 squared modulus per such root is \(O(5^{-m})\) uniformly on the macroscopic band by the stability comparison in TRACE-614. Together with (2) this gives a stretched-exponentially small Boolean–linear difference in the **unprojected** trace. Both marked canonical weighted contributions therefore tend to \(4\), since \(\sum_x|\beta_x|^2=1+O(N^{-1})\) and \(N^{-2}\sum_m w(m/N)m\to4\). This argument does not require extending the old fixed-log absolute path pressure estimates by a propagated Gaussian approximation at larger radius.

## 4. Limits of the comparison

The original fixed log tube and the new wide tube are not interchangeable at exponential accuracy. A discarded fixed-log edge at distance comparable to \(C\sqrt{\log N/N}\) can have only polynomially small modulus: the local leading Gaussian with relative error at every fixed log-tube constant in TRACE-959 gives such entries in the annulus. Consequently an exponentially accurate operator telescope for the difference between the two truncations does not follow; their operator-norm difference can itself be polynomial. No lower bound on their signed trace difference is inferred. Equation (2) applies to \(t^{(\rho)}\), not to the old fixed-log \(t_x\).

Likewise the exact rotation characterization is valid for pairs of physically tracked records **before** a replica projection. Placing an invariant projector in the cyclic trace introduces \(B_1 V B_1^* A^{(\rho)}\) in its Haar representation, whose raw record labels need not obey that physical tracking condition. The hard Boolean–linear identity is therefore not available in that projected trace. The single linear projection calculation of [TRACE-964](physical_replica_invariant_linear_complement.md) is a different step, and no projected Boolean sector is evaluated here. The exterior signed value and the unmarked canonical limit remain open.
