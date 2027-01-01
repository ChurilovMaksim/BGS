# Signed cyclic chiral-to-real Wilson winding transfer below Heisenberg heat time

**Scope.** The exact finite-cutoff native smooth connection from native_elliptic_chiral_rank_and_permutation_signature.md is used, at a generic constant anisotropy \(a\in[1/2,2]\) (available by native_generic_anisotropic_holomorphic_stability.md). In the actual two-tape swap signed trace there is a quadratic, \(N^2\)-rather-than-\(N^4\) scale comparison between individual winding coefficients of the chiral and ordinary Wilson heat traces. It gives \(o(N)\) comparison of the nonzero-winding \(dt/t\)-integral up to \(N^{1-\delta}\) for any fixed \(\delta>2\eta\), with the tiny curvature exponent \(\eta\) already in the native finite derivative bounds. This is not a comparison at \(t\asymp N\) or an identification with the anti-root chronological product. In particular it does not estimate the large-time signed chiral tail in the exact determinant identity.

## 1. Exact paired chiral signs

On the flat torus with the metric associated to \(v_s,a v_u\), and the \(q\)-copy bundle \(F^{\otimes q}\), \(F=\operatorname{End} E_N\), let
\[
  \mathcal H=P_s^2+a^2P_u^2,\qquad
  C=P_s+ia P_u,\qquad
  \mathcal L_+=C^*C=\mathcal H+i a[P_s,P_u],\quad
  \mathcal L_-=CC^*=\mathcal H-i a[P_s,P_u].
\]
The two real generators here are the exact finite-cutoff covariant derivatives; include a flat unitary line twist \(\chi\) on the entire tensor bundle throughout, not one twist per tape. The local curvature endomorphism \(i a[P_s,P_u]\) has the form \(\sum_{j=1}^q \operatorname{ad}D\) acting on the \(q\) factors \(F\), for the same Hermitian physical traceless curvature \(D(x)\) in every factor. The physical scalar curvature cancels on \(F\). By finite native mixed derivative and bracket bounds,
\[
  \|D\|_\infty\le \kappa=C(1+p)^2N^{-1}(\Lambda/\lambda)^{2p}.
\tag{1}
\]
The bounded factor \(a\) is included in \(C\). Here and below constants may depend on fixed tensor order and the actual fixed symbol, not on \(p,N,t,\chi\).

Let \(P_\pi\) be any fixed tensor permutation with \(c\) cycles of lengths \(\ell_1,\ldots,\ell_c\). It commutes with the exact covariant derivatives and with both chiral operators. At generic anisotropy physical \(E_N\) is holomorphically indecomposable and primitive rank-degree; the Atiyah decomposition makes its \(q\)-copy balanced Dolbeault complex acyclic for all twists outside the finite \(N\)-torsion subgroup. For such twists positive spectra of \(C^*C\) and \(CC^*\) are identified by \(C\), also on each \(P_\pi\) eigenspace. Since acyclic, their signed heat traces are exactly equal at every \(t>0\). Thus the signed heat trace of \(\mathcal L_+\) is the arithmetic mean of the two chiral signs. The excluded finite twists have measure zero for all Fourier coefficients.

## 2. Brownian path tensor trace and symmetric curvature cancellation

Use the heat-kernel transport representation for a unitary connection and smooth bounded Hermitian potential, or its elementary Trotter product proof. For a fixed lifted Brownian bridge from a point to its deck translate by \(b\in\mathbb Z^2\), let \(U\) denote physical unitary parallel transport (with the genuine deck identification at the end). In a parallel frame along that same path, let \(D_r\) denote the Hermitian curvature potential, conjugated by the partial physical parallel transport; it obeys \(\|D_r\|\le\kappa\). For real or complex \(z\) define the ordinary matrix ODE
\[
 B_z'(r)=-zD_r B_z(r),\qquad B_z(0)=I,\qquad A_z=U B_z(t).
\]
Changing all orientation choices merely replaces \(z\) by \(-z\) or reverses the path and does not change the estimate. The ODE may be read as a time-ordered bounded-integrable coefficient equation. On the End bundle the potential is a derivation and the resulting transport is exactly \(\operatorname{Ad} A_z\) (ordinary similarity \(X\mapsto A_z X A_z^{-1}\), not unitary adjoint for \(z\ne0\)). On the tensor powers it is \((\operatorname{Ad} A_z)^{\otimes q}\); all factors follow the same Brownian path. This assertion follows already from each time-sliced product: exponentiating \(\operatorname{ad} D\) gives conjugation by \(\exp(D)\), tensor products commute between distinct factors, and all intermediate parallel transports act by the genuine same physical similarity. Flat line twist only supplies the winding phase.

The ordinary trace with permutation of a tensor power satisfies the finite contraction identity
\[
 f(z)=\operatorname{Tr}\big(P_\pi(\operatorname{Ad}A_z)^{\otimes q}\big)
  =\prod_{j=1}^c \operatorname{Tr}(A_z^{\ell_j})\,
                         \operatorname{Tr}(A_z^{-\ell_j}).
\tag{2}
\]
Indeed each closed permutation cycle is the ordinary trace of the \(\ell_j\)-th power of the common linear map, and vectorization of similarity gives \(\operatorname{Tr}(\operatorname{Ad}A_z^\ell)=\operatorname{Tr}(A_z^\ell)\operatorname{Tr}(A_z^{-\ell})\). At \(z=0\) each factor is nonnegative \(|\operatorname{Tr}(U^{\ell_j})|^2\); at \(z=\pm1\) the transport is nonunitary and no positivity is asserted.

By Dyson expansion, \(\|B_z(t)\|\le e^{|z|\kappa t}\), \(\|B_z(t)^{-1}\|\le e^{|z|\kappa t}\). The inverse solves the right-generator reverse ODE, with the same bound. Differentiating either time-ordered series \(k=1,2\) times in \(z\) gives norms \(\le(\kappa t)^k e^{|z|\kappa t}\). Product differentiation with \(q\) fixed, ordinary \(|\operatorname{Tr}M|\le N\|M\|\) in (2), and symmetric Taylor remainder yield the pointwise estimate
\[
 \left|\tfrac12(f(1)+f(-1))-f(0)\right|
 \le C_q N^{2c}(\kappa t)^2 e^{C_q\kappa t}.
\tag{3}
\]
The key is the cancellation of the first derivative for the two chiral signs and the factor \(N^{2c}\) in the cyclic trace, rather than the fibre dimension \(N^{2q}\). No factor of \(N\) from a trace-norm comparison of the entire high-dimensional bundle is used.

The twisted heat trace Fourier coefficient at winding \(b\) is the integral over the starting base of the heat-kernel transport around the lifted bridge to \(x+b\). Its scalar Gaussian factor is \(A(4\pi t)^{-1}\exp(-|b|_g^2/(4t))\), with \(A\) the flat area and \(g\) the indicated metric; this holds with normalized twist Haar, or by the standard deck heat-kernel sum. On a compact flat base the vector potential is bounded at this fixed cutoff, so the deck series for \(t>0\) converges absolutely by the scalar Gaussian times \(e^{C_q\kappa t}\). Apply (3) and the equality of the two twisted chiral traces from §1, then integrate the Fourier coefficient in \(\chi\) to obtain
\[
 \left|\widehat{\operatorname{Tr}(P_\pi e^{-t\mathcal L_+})}(b)
      -\widehat{\operatorname{Tr}(P_\pi e^{-t\mathcal H})}(b)\right|
 \le C_q N^{2c}\kappa^2 t\,e^{C_q\kappa t}e^{-|b|_g^2/(4t)} .
\tag{4}
\]
The uniform bounded anisotropy keeps \(A\) bounded above/below independently of \(N,p\).

## 3. Native sub-Heisenberg consequence and missing step

For a single cycle (\(c=1\)), which includes the two-copy swap, the ordinary Wilson coefficient is real nonnegative by (2) and the positive Brownian bridge law. For every \(T>0\), (4) integrated with \(dt/t\) over \(0<t\le T\) gives, uniformly in nonzero \(b\),
\[
 \int_0^T
  \left|\widehat{\operatorname{Tr}(P_\pi e^{-t\mathcal L_+})}(b)
      -\widehat{\operatorname{Tr}(P_\pi e^{-t\mathcal H})}(b)\right|
       \frac{dt}{t}
 \le C_q N^2\kappa^2 T e^{C_q\kappa T}.
\tag{5}
\]
The right side applies also to a convex winding average. For the finite \(p\asymp\log_\lambda N\) cutoff, the literal fixed tiny coupling gives \(\kappa\le C N^{-1+\eta}\operatorname{polylog}N\) with the previously used tiny fixed \(\eta=10^{-8}\) (or the explicit homogeneous propagation exponent bound). Thus \(T\le N^{1-\delta}\) with \(\delta>2\eta\) makes the right side \(o(N)\); the same is true of the pointwise error in (4) in that range.

By generic anisotropic indecomposable native cyclic determinant winding identity, for odd \(N\) and the two-cycle swap the exact all-time \(dt/t\) chiral coefficient vanishes at every \(b\notin N\mathbb Z^2\). However that identity integrates the entire time range, including the uncontrolled portion \(t>T\). Chiral signed winding is not nonnegative, so the missing tail cannot be dropped. At \(t\asymp N\) even the present pathwise quadratic error bound is too large for arbitrary fixed \(\eta\); at larger heat times it worsens. Moreover the signed original antiperiodic pulse product has not been identified with these Brownian winding tests. These are separate analytic obstacles. The argument establishes actual finite-cutoff sub-Heisenberg comparison, not full signed Heisenberg or native weak universality.

## 4. Upgrade to the true infinite isotropic Wilson heat without rough-path transport

In fact the ordinary Wilson heat on the right of (5) may be taken to be the **actual infinite isotropic** bounded-coefficient connection. No claim is made that the chiral determinant on the left has an infinite-cutoff limit. We give the quantitative comparison for \(q=2\) (fixed general \(q\) is analogous with a sufficiently larger fixed logarithmic cutoff).

Use the exact flat deck Fourier section Hilbert space, of fibre dimension \(d_{\rm fib}=N^{2q}\), with an arbitrary unitary flat character twist \(\chi\). All finite and infinite real derivative generators are flat directional derivatives plus uniformly bounded multiplication coefficients, and differ finite-to-infinite by \(\epsilon_p\le C_q\lambda^{-p}\) in operator norm. For \(a\in[1/2,2]\) every corresponding nonnegative quadratic form \(h\) obeys \(h\ge c h_{\rm flat}-C_q I\), by the inequality on squared norms under bounded perturbation. Compact resolvent as before and the flat shifted Fourier Gaussian sum give
\[
  \operatorname{Tr}e^{-th}\le C_q d_{\rm fib}(1+t^{-1}),\qquad t>0 .
\tag{6}
\]
Indeed for \(t\le1\) use the form lower bound, minmax, and the shifted flat torus Gaussian sum (uniform over all rational deck phase classes and twists in their compact torus); for \(t\ge1\) use monotonicity of the heat trace of a nonnegative operator. A real derivative \(P_i\) entering the form satisfies \(\|P_i e^{-th}\|+\|e^{-th}P_i\|\le C t^{-1/2}\) by the form bound and the scalar spectral estimate. Its corresponding trace-norm product at time \(t\) is bounded by \(C d_{\rm fib}(1+t^{-1})t^{-1/2}\), after splitting heat in two halves, one trace-class and one providing the operator norm bound.

Let \(H_{p,a}\), \(H_{\infty,a}\) denote these Wilson heat generators at fixed \(a\). As quadratic forms their difference is a sum of the terms \(P_{p,i}E_i+E_i P_{\infty,i}\), with bounded selfadjoint \(E_i=P_{p,i}-P_{\infty,i}\) (include \(a\) in the unstable derivative). The ordinary form version of Duhamel gives
\[
 e^{-tH_{p,a}}-e^{-tH_{\infty,a}}
  =-\int_0^t e^{-(t-s)H_{p,a}}
       (H_{p,a}-H_{\infty,a})e^{-s H_{\infty,a}}\,ds .
\]
This holds weakly by differentiation in the interior of \([0,t]\) using form-domain smoothed vectors; the estimates below give an integrable trace-norm bound, allowing the endpoints to be taken strongly with the correct Duhamel limit. For instance on \(s\le t/2\), the left heat half is the long one. The term containing \(P_{p,i}E_i\) costs \(C d_{\rm fib}(1+t^{-1})t^{-1/2}\epsilon_p\) in trace norm, and the term \(E_i P_{\infty,i}\) costs \(C d_{\rm fib}(1+t^{-1})\epsilon_p s^{-1/2}\). On the complementary half use the analogous long-right bounds. Integrating gives
\[
  \|e^{-tH_{p,a}}-e^{-tH_{\infty,a}}\|_1
  \le C_q d_{\rm fib}\epsilon_p\sqrt t(1+t^{-1}).
\tag{7}
\]
Moreover \(H_{\infty,a}-H_{\infty,1}=(a^2-1)P_u^2\) as forms. In Duhamel place one \(P_u\) on each heat kernel, bound the derivative norms by \((t-s)^{-1/2}\) and \(s^{-1/2}\), and use the long heat half to obtain the trace-class factor \(C d_{\rm fib}(1+t^{-1})\) as above. Their product in time is integrable with integral \(\pi\). Hence
\[
 \|e^{-tH_{\infty,a}}-e^{-tH_{\infty,1}}\|_1
 \le C_q |a-1|d_{\rm fib}(1+t^{-1}).
\tag{8}
\]
All estimates are uniform over twists; multiplying by the unitary permutation and taking a twisted Fourier coefficient does not increase a trace-norm bound.

Take \(p=\lceil 10\log_\lambda N\rceil\) in (1). The literal small propagation exponent still satisfies \(20\log_\lambda(\Lambda/\lambda)\ll\eta=10^{-8}\), giving \(\kappa\le C N^{-1+\eta}\operatorname{polylog}N\). At each finite dimension and cutoff choose generic \(a\) within \(N^{-10}\) of 1, using exact analytic discreteness (no quantitative stability radius is presumed). Now \(\epsilon_p=O(N^{-10})\), \(d_{\rm fib}=N^4\), and (7),(8) integrated with \(dt/t\) over \(N^{-1}\le t\le T\le N\) give respective bounds
\[
 C N^4 N^{-10}(\sqrt T+\sqrt N),\qquad
 C N^4 N^{-10}(\log(NT)+N),
\]
both \(o(1)\). For \(0<t<N^{-1}\) and nonzero winding \(b\), each ordinary finite Wilson signed coefficient separately obeys the bound \(C N^2 t^{-1}e^{-c|b|^2/t}\) from the unitary bridge trace (2) at \(z=0\). Its infinite-coefficient version inherits exactly the same bound at every fixed \(N,t\) by (7) as \(p\to\infty\), without uniform stochastic estimates for the rough coefficient. Since \(|b|\) is bounded below for nonzero integral labels, the \(dt/t\) integral of each of these bounds for \(t<N^{-1}\) is \(O(N^2 e^{-cN})\), uniformly \(b\ne0\) and bounded anisotropy. This proves that the difference between the two ordinary Wilson coefficients \(H_{p,a}\) and the true \(H_{\infty,1}\), integrated in absolute value with \(dt/t\) over \(0<t\le T\le N\), is \(o(1)\) uniformly over nonzero winding.

Consequently (5) is an actual comparison between the generic finite-\(p\) chiral determinant integrand and the **true infinite isotropic** real Wilson heat signed winding integrand:
\[
 \int_0^T
   \left|\widehat{\operatorname{Tr}(P_{\rm swap}e^{-t\mathcal L_{+,p,a}})}(b)
       -\widehat{\operatorname{Tr}(P_{\rm swap}e^{-tH_{\infty,1}})}(b)\right|
       \frac{dt}{t}
 \le C N^2\kappa^2 T e^{C\kappa T}+o(1)
\tag{9}
\]
for \(b\ne0\), \(T\le N\), in particular \(o(N)\) for \(T\le N^{1-\delta}\), \(\delta>2\eta\). The true real Wilson signed coefficient itself is nonnegative, inherited from the finite-cutoff unitary path formula and fixed-time convergence. The finite chiral term has its exact full all-time determinant identity, but the portion above \(T\) remains unestimated and may cancel a positive low-time contribution. This is not a self-contained native bound on the real heat coefficient, nor a comparison of the real Wilson heat with the actual chronological anti-root pulse.
