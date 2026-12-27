# A common Laplace witness for the original full-circle Gibbs residual on the first 33 native levels

**Registry:** BGS-TRACE-1713. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Scope and status.** Proved finite analytic consequence of the registered native spectral inputs below. The literal model is the odd, zero-character \(U_N=e^{iN10^{-80}A_N}M_N\) of FM-001, at its original fixed coupling, not a surrogate or a coupling shrinking along the tower. This independently recovers and strengthens the stated numerical existence claim \(>0.7344\) on the first 33 levels; it does not identify an earlier unspecified test or simulate the extremely large matrices. The frequency is astronomically bounded and the test depends on the entire finite panel. No violation of an infinite-tower Gibbs condition, uniform-frequency result, or BGS asymptotic conclusion follows.

**Theorem.** For \(N=41^j\), \(1\le j\le33\), let \(P_N\) be the process of actual unfolded eigenlabels viewed from one uniformly random common origin, extended periodically with period \(N\). Set \(I=[-20,20]\) and take the original full physical-circle canonical count-preserving beta-two resampler \(K_{I,N}^{\rm circ}\) defined below. There exists **one** nonnegative continuous compactly supported function \(\phi\), common to every one of these dimensions, with \(F_\phi(\xi)=e^{-\langle\phi,\xi\rangle}\), such that
\[
 P_N(F_\phi-K_{I,N}^{\rm circ}F_\phi)>0.8706>0.7344.
\tag{1}
\]
The sign and observable are exactly those of TRACE-1555 equation (13) and TRACE-1584 condition (C), not conditional total variation, not a cutoff exterior, and not a test of a separate reference process.

## 1. Exact kernel and a uniform oscillatory estimate

Write \(e_N(y)=e^{2\pi i y/N}\). At a given origin \(s\), use the original representatives \(u=x_{N,i}-s\bmod N\) in \([-N/2,N/2)\), with multiplicity. For the realized interior count \(n=\xi_s(I)\), the unchanged exterior polynomial is exactly
\[
 P_{\rm out}(z)
 =\frac{\det(zI-e_N(-s)U_N)}{\prod_{u\in \xi_s|_I}(z-e_N(u))}.
\]
It has degree \(N-n\). The resampler replaces exactly \(n\) labelled points in \(I\) with the normalized density
\[
 Z_n^{-1}\prod_{a<b}|e_N(y_a)-e_N(y_b)|^2
                 \prod_{a=1}^n |P_{\rm out}(e_N(y_a))|^2\,d\mathbf y ,
 \qquad \mathbf y\in I^n .
\tag{2}
\]
For \(n=0\) the configuration is unchanged. The normalization is positive and finite by boundedness on \(I^n\) and positivity off the finitely many collision sets. This is precisely TRACE-1555 §6: the exterior and count stay fixed, and the original period is restored after replacement. For the test below, outside \(I\) the exterior Laplace factor is at most one; no moved noncentral copy can meet its support.

Set \(\chi(y)=(1-4(|y|-20)_+)_+\). On the unit circle choose the continuous periodic function \(0\le g\le1\) equal to one for \(\|t\|\le49/1000\), zero for \(\|t\|\ge1/20\), and linear in between; \(\|t\|\) denotes distance to the nearest integer. Write \(f(t)=e^{-10g(t)}\) and
\[
 q=\int_0^1 f(t)\,dt\le1-(98/1000)(1-e^{-10})<903/1000 .
\tag{3}
\]
For example, the exponential series through degree five shows \(e^{-10}<1/1000\). For any positive integer \(K\), let \(\phi_K(y)=10\chi(y)g(Ky)\). Its support is contained in \([-20.25,20.25]\), strictly inside the smallest original centered period of length 41; \(\chi=1\) throughout \(I\). Thus the interior product of the Laplace test is \(\prod_a f(K y_a)\).

Condition (2) on every trial coordinate except a selected one. Its one-site density is \(h/Z\), where
\[
 h(y)=\prod_{\ell=1}^{N-1}|e_N(y)-e_N(z_\ell)|^2,\qquad
 Z=\int_I h(y)\,dy .
\]
Here the \(z_\ell\) are **all** the other trial coordinates and unchanged original exterior labels. The product rule yields \(\|h\|_\infty\le4^{N-1}\), \(\|h'\|_\infty\le\pi4^{N-1}\), since each chord-squared derivative has modulus at most \(4\pi/N\). Delete the circle arcs of radius \(10/N\) around every \(z_\ell\) from \(I\); their total lengths are less than 20. The remainder has measure at least 20 and every chord there has modulus at least \(40/N^2\), by \(2\sin(\pi d/N)\ge4d/N\) for shortest-arc distance \(d\le N/2\). Hence
\[
 Z\ge20(40/N^2)^{2(N-1)} .
\]
The mean-zero periodic function \(f-q\) has a periodic antiderivative with sup norm at most one, obtained by integration on \([0,1]\). Integration by parts now gives the uniform bound
\[
 \left|\int_I (f(Ky)-q)\,\frac{h(y)}Z\,dy\right|
 \le\frac{2\|h\|_\infty+40\|h'\|_\infty}{K Z}
 \le\frac{7N^{4N}}K .
\tag{4}
\]
Indeed \((2+40\pi)/20<7\) and \(4/(40/N^2)^2=N^4/400\). This estimate does not require distinct exterior labels or any conditional spacing. It holds for a.e. trial configuration, so by the tower property it holds when conditioning on just the coordinates preceding the selected one. Multiplying by the preceding product (bounded by one), taking conditional expectations, and iterating gives
\[
 \left| E_{(2)}\!\left[\prod_{a=1}^n f(K y_a)\right]-q^n\right|
 \le7nN^{4N}/K.
\]
No independence or product-law substitution is made. Including the untouched exterior factor and then averaging over the original origin yields
\[
 P_N K_{I,N}^{\rm circ}F_{\phi_K}
 \le E_s q^{n_s}+ 7N^{4N+1}/K.
\tag{5}
\]

## 2. A single frequency aligning all 33 actual spectra

Let \(N_*=41^{33}\), \(L=10^4 N_*^{4N_*+1}\) and \(M=\sum_{j=1}^{33}41^j\). Simultaneous box-pigeonhole approximation of all \(M\) real numbers \(Lx_{N,i}\) yields an integer \(1\le k\le2001^M\) with
\[
 \|kL x_{N,i}\|<1/2000
 \quad\text{for all actual labels at all 33 levels}.
\]
Indeed there are \(2001^M\) boxes of side \(1/2001\) and \(2001^M+1\) successive multiples: subtract two in the same box. Fix any such \(k\), for instance the least, and take this single \(K=kL\), \(\phi=\phi_K\). This specifies an explicit finite upper bound on the required frequency, without claiming a practical computation of its value. Since \(K,N\) are integers, \(Ks\bmod1\) is uniform and periodization changes no \(K\)-phase. All native labels after translation have \(K\)-phase within \(1/2000\) of the common \(-Ks\). Except on an arc of phase-measure \(2(1/20+1/2000)=101/1000\), \(g\) vanishes simultaneously on every label. Hence
\[
 P_N F_\phi\ge899/1000,\qquad
 P_N K_{I,N}^{\rm circ}F_\phi
 \le E_s q^{n_s}+7/10^4< E_s q^{n_s}+1/1000.
\tag{6}
\]
This construction is the same at all the finitely many levels and is independent of the sampled origin.

## 3. Native count control on these fixed-coupling levels

We establish the common estimate
\[
 E_s q^{n_s}\le \frac18q^{32}+\frac78q^{40}+\frac1{128}.
\tag{7}
\]
Write \(T=5N/41\), \(D=N/T=41/5\). The bare spectrum has \(T\) equally spaced teeth, each of multiplicity at least eight: indeed in the split modular coordinate dilation, each valuation layer \(r=0,\ldots,j-1\) splits into eight cycles of length \(T/41^r\); the zero site adds one fixed eigenvector. The order of either split multiplier is \(T\); this rank profile is exactly TRACE-807 §2. An arc of length \(4D<\ell<5D\) contains four or five bare teeth at a uniformly random origin with probabilities \(5-\ell/D\) and \(\ell/D-4\), respectively. A shared phase of the bare spectrum does not affect these probabilities.

**Levels \(1\le j\le29\).** Replay TRACE-807 §1's actual angle-barrier exclusion with its \(j=31\) parameters \(\epsilon=1/1600\), \(\gamma=.9\). The Weyl Fourier support of the given native generator (nonzero coefficients only) consists of primitive labels modulo 41; the split multiplier and its inverse both have order \(T\), so each such rail has \(T\) distinct slots. The source's HS projection bound and Wiener mass \(a<1.151\) apply unchanged, using these actual support labels, not arbitrary nonzero vectors. Its tangent-remainder bound \((a N10^{-80})^3T/(3\epsilon)<.001\) decreases at smaller levels. With \(\log T<116\) and thus \(W/T<(1600+2(1+116)/(1-\epsilon))/3<612\), each one-sided bad-barrier fraction is bounded by
\[
 b\le10^{-160}N^3 a^2(W/T)^2/(4\gamma^2)
  <(9.75\cdot10^{-11})(1.325)612^2/(4\cdot.9^2)
  <1.5\cdot10^{-5}.
\]
The good centers, a fraction \(1-\beta\), \(\beta<3/100000\), retain their full multiplicities within the disjoint unfolded cages of radius \(\epsilon D\) in the actual endpoint spectrum. Take the inner arc of length \(\ell=39.98\), leaving margin .01 at both endpoints of \(I\); \(\epsilon D<.01\). Its tooth count \(m=4,5\) has \(\Pr(m=4)<1/8\) because \(39.98>39D/8\). If it contains \(B_s\) bad centers, then \(n_s\ge8(m-B_s)\). The secant bound for the convex exponential gives
\[
 q^{n_s}\le q^{8m}+(B_s/m)(1-q^{8m})
          \le q^{8m}+B_s/4.
\]
Uniform origin implies \(E_s B_s=\beta \ell/D<5\beta\), so the error is less than \(5\beta/4<1/128\). This proves (7) for these levels.

**Levels \(30,31,32,33\).** The normalized average circular transport cost in unfolded shortest-arc distance between bare and actual labels is <\(1/4\). For \(j=30,31,32\), TRACE-997 and TRACE-1013 give permutation matching in **turns** with \(T W_1<c_j\), \(c_j=1345/10^{12},353/10^9,965/10^7\). The corresponding unfolded cost is \(<D c_j<1/4\); there is no \(2\pi\) multiplier. For \(j=33\), TRACE-1600 §3 gives the actual two-leg common-seam eigenangle matching with normalized costs \(<.233\) and \(<.01614\) in unfolded units; triangle inequality yields \(W_1<.24914<1/4\). These are finite actual matrix matching inputs, not an inference from a scalar revival.

Match all labels, with multiplicity. Let \(M_s\) be the number of paired labels whose bare position lies in \(I\) after translation but actual position does not. For a pair of shortest-arc displacement \(d\), the two sets of origins placing the respective positions in \(I\) are equally long circular translates. Their symmetric difference has measure at most \(2d\), and their oriented differences have equal measures. Consequently the exit event has probability at most \(d/N\), including at the circular seam, and \(E_s M_s\le W_1<1/4\). The bare 40-arc has tooth count \(m=4,5\), with \(\Pr(m=4)=5/41<1/8\), and at least \(8m\) labels. Thus \(n_s\ge(8m-M_s)_+\). The convex secant bound (trivial when \(M_s>8m\)) gives
\[
 q^{n_s}\le q^{8m}+M_s/(8m)\le q^{8m}+M_s/32 .
\]
Averaging proves (7) on these four levels.

Substitute (3), (6), and (7). The strict lower bound in (1) follows from the exact rational inequality
\[
 \frac{898}{1000}
 -\frac18(903/1000)^{32}-\frac78(903/1000)^{40}-\frac1{128}
 =0.8706384291647168\ldots > \frac{8706}{10000}.
\tag{8}
\]
The finite dependence of \(K\) on the panel is essential. Even a very large finite value of this residual is compatible with (C), which fixes \(I,\phi\) and *then* sends \(N\to\infty\). No statement about conditional TV or an asymptotic native failure is needed or proved.

## 4. Dependencies and reproducibility

The exact finite native source inputs are:

- [TRACE-807, §§1–2: actual Cayley spectral barriers and bare rank profile](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_41_cayley_spectral_barriers.md).
- [TRACE-997: native finite angular transport](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_multicut_fixed_angular_transport_through32.md) and [TRACE-1013: exact finite transport inputs](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_finite_microscopic_count_and_selected_near_through32.md).
- [TRACE-1600, §3: actual n33 Cartan transport](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_n33_cartan_transport_upper_palm_tails.md).
- [TRACE-1555, §6, eqs. (11),(13): exact characteristic-polynomial circular kernel and residual](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_conditional_discriminant_dlr_resampling.md); [TRACE-1584, §1: the identical bounded circular condition (C)](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/circular_beta2_residual_vacuum_tilt_selection.md). No DLR classification theorem is used.

Independent analytic audit passed the finite count/transport/synchronization implication, including exact kernel normalization, actual Weyl support, and smallest-circumference seam (see audit-gibbs-first33-dense.md); the effective bound (4) was separately checked using the conditional product-rule and normalization estimates above. Independent exact replay verified the 32 nonzero native Fourier coefficients, directed Wiener upper bound 1.15099751242272, split orders and multiplicity totals through all 33 levels, all source Cayley guards, 112 circular-exit fixtures, the actual four transport margins and final secants. The maintained source verifiers replay_cayley_spectral_barriers.py, replay_native_punctured_hard_positional_tube.py, replay_native_finite_microscopic_through32.py, verify_native_n33_cartan_upper_palm.py passed at the cited snapshot.

The accompanying gibbs-first33-replay.py reproduces the exact rational guards and (8); its optional numerical test preserves the full circular beta-two interaction in six **synthetic** conditional Andreief determinant fixtures and agrees with \(q^n\) to \(1.10\cdot10^{-11}\) absolute. It is not a direct numerical verification of the giant original eigenspectra. FinitePanelGibbsLaplace.lean compiles in Lean 4.33.1, with no sorry and only standard Lean axioms for the finite arithmetic inequalities and one-site recursion. It does not formalize the trigonometric analysis, conditional integration, Dirichlet step or inherited native matrix results. These narrowly stated verification boundaries are part of the theorem's record.

