# Full radial and sharp pair stability under primitive loop deletion

**Claim:** BGS-TRACE-1148.

**Scope.** Same literal \(\tau=10^{-80}\), zero-character \(U_N\), \(N=41^n\), and TRACE-765 explicit **corrected** orbit expansion. This extends the canonical-band corrected loop-insertion shoreline in BGS-TRACE-1141 to a broad clock range up to \(2N^2\), with a new **absolute \(L^1\)** stability theorem for the full Poisson-square intensity, including all interactions with the remaining orbits, at each fixed microscopic radial width. It also deletes the library in the finite Jackson count polynomials of TRACE-1130 with additive stability of their products. No upper occupancy bound, actual full canonical limit, or unbounded sharp pair-moment comparison is inferred. The literal W6 orbitwise amplitudes are **not** identified with these corrected amplitudes at super-Heisenberg times.

## 1. Clock ranges and geometric inputs

Use the proved logarithmic library of TRACE-1141 §5 with all rooted actual primitive short loops of odd \(r_0\le r\le R_N=\lfloor(\log N)/16\rfloor\), their exact last-exit cone apertures at their marked roots and the associated true primitive target shadow of \(\gamma\gamma\eta\) on each odd clock. Keep it now in the range
\[
             N^{3/5}\le m\le 2N^2,\quad d=(m-r)/2.
\]
At other clocks no new selected target is removed. Repeated imprimitive target cycles can separately be removed at all clocks by the earlier pressure-zero repeat theorem; they never overlap this primitive library. Its total rooted short-loop weight \(W_R=\sum_{\eta}\Lambda_\eta^{-1/2}\) still satisfies \(W_R\le C N^\kappa\), \(\kappa=(\log3)/16<1/8\), and tends to infinity.

The geometric extension does not imitate canonical \(m/N\) scaling: the actual small-error cyclic shadowing, no-slide/uniqueness, exact separate-chart splice, action area and stability ratio, and exponential comparison of the finite ends to the isolated splice in TRACE-1141 §§1–2 and §5 only use \(d\gg J+r\), where \(J=C_J\log N\), and a sufficiently small fixed aperture. Here \(J+r\ll d\) uniformly. In the actual pressure-zero goodness estimate the bad-root bound before choosing \(J\) is \(O(d^2 5^{-J}+e^{-c d})\): the padded word covers at most \(d/2+O(J)\) clocks, still leaving a free gap proportional to d. Since \(d\le N^2\), increasing the fixed \(C_J\) makes that bad mass \(O(N^{-30})\) uniformly. No change to the tested fixed trajectory geometry other than the allowed duration is needed.

For a fixed \(r,z\), the corrected root factor of its true target is therefore a clock/loop-common unit scalar times
\[
 \Lambda_\eta^{-1/2}\rho_d(x)G_\eta(x)
 e(2NA_{d,x})e^{2B_{d,x}/N}e(N\Delta_\eta(x))
 e^{D_\eta(x)/N}(1+O(e^{-c d})).
\tag{A}
\]
Symbols have exactly the normalization of TRACE-1141 §5. In particular \(\rho_d=\Lambda_d^{-1}\); \(G_\eta\) has bounded \(C^{3/4}\) norm, \(\Delta_\eta\) bounded \(C^{1,3/4}\) norm, and \(D_\eta\) bounded \(C^{1/4}\) norm by the invariant feedback graph already proved there. The last phase is retained, not replaced by \(1+O(1/N)\). These norms are uniform in the library. Factor \(e(NA_{\eta})e^{B_{\eta}/N}\) is among the constant unit scalars. Each accepted target has its full \(m\) rooted copies and one selected source/loop presentation.

## 2. Marker Fourier budget increasing with the actual clock

Choose \(K=\lfloor c_0 m\sqrt N\rfloor\), with a sufficiently small fixed \(c_0>0\). At the lower clock bound \(K/N\to\infty\), and at the upper it is polynomial in N. Use Jackson of bandwidth \(O(K)\) to approximate the hard aperture in weighted \(L^1(\rho_d)\), the amplitude in uniform norm, and the localized feedback exponential in uniform norm. The resulting errors are respectively
\[
 O(K^{-1}),\qquad O(K^{-3/4}),\qquad O(N^{-1}K^{-1/4}).
\]
The aperture step follows by translating its boundary sides and using positive periodic equidistribution with a polynomial-norm Hölder collar majorant, just as in TRACE-1141 §5; the weighted mass is bounded, and the exponential remainder absorbs all polynomial losses also at the present d. The feedback exponential minus one has \(C^{1/4}\) norm \(O(N^{-1})\) even after a fixed cutoff.

For the rapid principal phase, first Jackson-smooth the real \(\Delta_\eta\) at \(K_0=\lfloor K^{9/10}\rfloor\), then exponentiate and truncate that phase factor itself at bandwidth \(O(K)\). The real phase error is \(O(NK_0^{-7/4})=O(NK^{-63/40})\). The smoothed \(\Delta_\eta\) has uniformly bounded real gradient; by polynomial maximum modulus, on a tube of width \(c/K_0\) the gradient is still bounded and \(|\Im \Delta_{\eta,K_0}|\lesssim K_0^{-1}\). Thus the complex exponential has strip norm at most \(\exp(C N/K_0)\), and a Fourier cutoff at size \(K\) incurs at most
\[
  \operatorname{poly}(K)\exp((C N-c K)/K_0)=O_A(N^{-A})
\]
for each prescribed \(A\), uniformly, since \(K/N\to\infty\). The point of this choice is that the strip norm need not be bounded, only smaller than the available Fourier truncation gain. The truncated factor has bounded **real** sup by its uniform approximation to a real unit-modulus phase.

Multiply the polynomials. On the auxiliary exact \(2N\) pressure-zero packet transfer this single marker has op norm at most \(\operatorname{poly}(K)e^{C'K/\sqrt N}\) by the actual guiding Weyl and transverse translation formula, with bounded real sup. Choose \(c_0\) small so this is beaten by the \(O(N .6^d)\) marked trace uniformly, since \(d\asymp m\) on the chosen range; the graph denominator removal continues to use the real sup. The level is \(2N,c=4\), retaining \(2B_{d,x}/N\). Tail tracking and goodness cost superpolynomial or negligible uniform terms, all carrying \(\Lambda_\eta^{-1/2}\). Consequently, if \(S_{N,m}\) is the removed scalar including actual \(m\)-fold geometric multiplicity and normalized by N,
\[
 |S_{N,m}|
 \le C W_R\frac{m}{N}
        \big[K^{-1}+K^{-3/4}+N K^{-63/40}+N^{-1}K^{-1/4}+N^{-20}\big].
\tag{B}
\]
This is a signed sum; no absolute half-density estimate for generic roots is used. Even at fixed radial width the deleted library has the previously proved large unsigned square subtotal at canonical clocks, so this is not a deletion of a negligible absolute-mass set.

## 3. Spectral effect in the entire fixed-width Poisson-square measure

Define the corrected primitive scalar normalized by N, the remaining scalar with (B) subtracted, and the associated real intensity at \(a>0\) by the usual Fourier series with multiplier \(e^{-a|m|/N}\) and constant one. Denote the latter intensity by \(F^{\rm rem}_{N,a}\), and the exactly unitary positive Poisson intensity by \(F^U_{N,a}\). The remaining intensity is a signed Fourier observable and is not asserted nonnegative or itself a spectrum.

For a dyadic clock size \(M\), let \(d_M=\min(1,N/M)\). For each fixed \(a\), \(e^{-am/N}\le C_a d_M\) on that block. The same envelope applies to every compact BV count test Fourier transform \(|\widehat f(m/N)|\le C_f d_M\). Thus (B), Parseval, and geometric summation over \(N^{3/5}\le M\le 2N^2\) give, with either of these multipliers,
\[
 \sum_m \big|\text{multiplier}(m)S_{N,m}\big|^2
  \le C W_R^2 N^{-5/4}.
\tag{C}
\]
In detail each dyadic bound has factor \(M\min(M/N,1)^2\) multiplying the square of the bracket in (B), with \(K\asymp M\sqrt N\). For \(K^{-3/4}\), the two regimes give \(M^{3/2}N^{-11/4}\) and \(M^{-1/2}N^{-3/4}\), maximized at \(M\asymp N\) with size \(N^{-5/4}\). For \(N^{-1}K^{-1/4}\), they give \(M^{5/2}N^{-17/4}\) and \(M^{1/2}N^{-9/4}\), the maximum at \(M\asymp N^2\) again \(N^{-5/4}\). The phase and aperture errors are smaller, as is \(N^{-20}\); every geometric dyadic series has a nonzero exponent. The \(m=0\) coefficient is unchanged.

Removal of all repeats alone costs \(O(\sqrt{\log N}/N)\) in this \(L^2\) norm: its unnormalized absolute scalar is uniformly \(O(1)\) per clock and exponentially small signed after a sufficiently large logarithmic threshold, by TRACE-1132's pressure-zero half-repeat plus the shorter divisors. This applies also to the finite Jackson clock polynomial. The multiplicity uses the full orbit index in (B); the positive square and the cross term do not lose another factor of m.

The physical \(F^U\) has mean one and sup \(O_a(N/\log N)\) by the actual arc cap. The conditioned corrected Poisson field differs by a pointwise relative error \(O_a(1/N)\) plus a uniform \(O_a(N^{-\delta})\) error from the primitive orbit determinant, by the resolvent and analytic residual estimates of TRACE-1128/1132. Therefore passing between physical and unremoved corrected square densities costs \(O_a(1/\log N)+O_a(N^{-\delta})\) in \(L^1\), without assuming bounded second moments. Then
\[
 \boxed{
 \big\|(F^{\rm rem}_{N,a})^2-(F^U_{N,a})^2\big\|_{L^1}
 \le C_a\left(\frac1{\log N}+N^{-\delta}+
            \frac{W_R N^{-1/8}}{\sqrt{\log N}}\right)=o(1).
 }
\tag{D}
\]
For the selected deletion apply \(\|F^2-G^2\|_1\le\|F-G\|_2(\|F\|_2+\|G\|_2)\), (C), and the original \(O_a(\sqrt{N/\log N})\) second-norm bound, which transfers to the remainder by the triangle inequality. The same proof covers every two fixed microscopic radial widths, independent unfolded offsets, and finite integrals of these fields against bounded compact supported tests, by spatial translation invariance and Minkowski. Thus it gives absolute stability of the full smoothed short-distance pair product, not just of one compact canonical frequency interval, and in particular squared UI is equivalent across these smooth models, not established for either.

For TRACE-1130's *finite Jackson corrected count polynomial*, replace the full corrected coefficients by the remaining ones over its existing cutoff \(2\lfloor N^2\rfloor\). For every fixed compact BV test, (C) gives \(L^2\) change at most \(C_f W_R N^{-5/8}+O_f(\sqrt{\log N}/N)\). By TRACE-1130 the unremoved polynomial has norm \(O_f(\sqrt{N/\log N})\); hence every product of two such polynomials changes by \(o(1)\) in \(L^1\). Its existing \(L^2=o(1)\) approximation to the physical sharp-count observable and the known rounded-law/second-moment **UI equivalences** are unchanged. This last \(L^2=o(1)\) statement does not by itself transfer unbounded sharp products additively when norms grow; the actual sharp-zero matching theorem and the fixed-width Poisson-square statement (D) are separate justified comparisons. Full \(V_N\), fixed-map Sine2, and the signed action correlations among the remaining generic primitive orbits are open.

## 4. Absolute sharp pair transfer by reflection-symmetrizing the radial zero directions

The previous caveat about a one-sided raw corrected polynomial can be removed with a different polynomial, using *both* radial directions of the same corrected zeros. This yields an additive physical sharp pair estimate without bounded variance, and supports full primitive library deletion from the unsymmetrized source shore.

Write \(\lambda_j(B_N)=\rho_j e^{i\vartheta_j}\), \(\alpha_j=-N\log\rho_j=O(N^{-1})\), with algebraic multiplicities as in TRACE-1130. The reciprocal adjoint \(B_N^{-*}=(B_N^*)^{-1}\) has eigenvalues \(\rho_j^{-1}e^{i\vartheta_j}\), hence identical projected angles and opposite radial shifts even though \(B_N\) can be nonnormal. If \(z_j=1/\lambda_j(B_N)\) are the corrected determinant zeros, the reciprocal-adjoint trace is simply \(\sum_j\overline{z_j}^{\,m}\). Work in the same reflected angle convention as TRACE-1130. Let \(K=\lfloor N^2\rfloor\) and let \(c_m\) be that theorem's normalized finite Jackson Fourier coefficients. For compact BV \(f\), begin with the polynomial
\[
 Z_f(x)=\int f+
 2\Re \sum_{m=1}^{2K} c_m\,
  \frac{\operatorname{Tr}B_N^m+\operatorname{Tr}(B_N^{-*})^m}{2N}\,
        \widehat f_+(m/N)e^{2\pi i m x/N}.
\tag{E}
\]
For a real signed test use this real formula; complex tests follow by separating real and imaginary parts. For the physical sharp-root observable \(X_f\) one has
\[
 \|X_f-Z_f\|_{L^1(dx/N)}\le C_f/N,\qquad
 \|X_f\|_\infty+\|Z_f\|_\infty\le C_f N/\log N .
\tag{F}
\]
Consequently \(\|X_f X_g-Z_f Z_g\|_1=O_{f,g}(1/\log N)\) without a bounded variance hypothesis. Tests at independent fixed unfolded offsets are included by translation.

**Proof of the radial improvement.** Use the exact finite kernel
\[
 k_{K,\alpha}(u)=N^{-1}\sum_{m\in\mathbb Z}c_m e^{-\alpha|m|/N}e^{2\pi i m u/N}.
\]
It is well defined even at negative \(\alpha\). For \(|\alpha|K/N\le C_0\) one has \(\|k_{K,\alpha}\|_{L^1(du)}\le C\) and \(\|k'_{K,\alpha}\|_{L^1(du)}\le C K/N\), uniformly. Indeed \(\sup|\Delta c_m|\le C/K,\ \sup|\Delta^2c_m|\le C/K^2\) by the tent convolution formula for \(c_m\). The radial factor has analogous first and second differences on the support, with an \(O(1/K)\) second difference only at its single zero cusp. For \(b_m=c_m e^{-\alpha|m|/N}\), the sum of absolute second differences is at most \(C/K\). For \(m b_m\) it is at most \(C\), by the discrete product rule, \(\sum|\Delta b_m|\le C\), and \(|m|\le2K+O(1)\) on the support. These bounds hold at the outer support edges too (extend \(c_m\) by zero, and apply the tent difference bounds on its full integer support). Trivial sup bounds and two summations by parts give, with unfolded circular distance \(d=d(u,N\mathbb Z)\),
\[
 |k_{K,\alpha}(u)|\le C\min(K/N,\ N/(K d^2)),\qquad
 |k'_{K,\alpha}(u)|\le C\min(K^2/N^2,\ d^{-2}).
\]
Integrating over one period proves the asserted \(L^1\) bounds. The kernel identity
\(\partial_\alpha^2 k_{K,\alpha}=-(2\pi)^{-2}\partial_u^2 k_{K,\alpha}\) is exact since \(|m|^2=m^2\). Hence for compact BV \(f\), moving one distributional derivative onto \(f\) gives
\[
 \|\partial_\alpha^2(k_{K,\alpha}*f)\|_{L^1(du)}
      \le C\operatorname{Var}(f) K/N .
\]
The two-sided Taylor integral then bounds
\(\|(\frac12 k_{K,\alpha_j}+\frac12 k_{K,-\alpha_j}-k_{K,0})*f\|_1\le C_f\alpha_j^2 K/N\). This is \(O_f(1/N)\) at \(K=N^2\). Summing over the \(N\) roots and normalizing the uniform root measure \(dx/N\) leaves the same \(O_f(1/N)\). This quadratic radial cancellation is the step missing from the one-sided polynomial: its pointwise radial correction need not be positive or have a first-order small \(L^1\) derivative at the count jump.

For angular errors, the TRACE-1130 RMS matching gives \(\|X_f-Y_f\|_1=O_f(1/N)\), where \(Y_f\) uses the **projected** corrected zero angles. Ordinary Jackson smoothing of \(Y_f\) costs \(O_f(N/K)=O_f(1/N)\) in \(L^1\) by its displacement moment and the unfolded BV translation estimate. The two-sided radial estimate compares that smoothed \(Y_f\) to \(Z_f\), giving the first half of (F). For its second half, each shifted kernel/test convolution is bounded by \(C_f\) from the \(L^1\) kernel estimate and \(\|f\|_\infty\). At distance \(d\ge1\) outside the translated support its absolute value is at most \(C_f N/(K d^2)\); sum shells, each of actual projected angular occupancy \(O_f(N/\log N)\) by the transferred native arc cap. The exact fixed-width local count bound gives the corresponding sup for \(X_f\). This proves (F).

**Remove the actual primitive library on the one source shore.** Define the remaining *unnormalized* analytic Fourier coefficient \(p^{\rm rem}_N(m)=p^{\rm prim}_N(m)-N S_{N,m}\). In (E) replace only \(\operatorname{Tr}B_N^m\) by \(p^{\rm rem}_N(m)\), and call the resulting polynomial \(\widetilde Z_f\). The conjugate-reciprocal term is still computed from the **same remaining orbit determinant**: subtracting the finite selected scalar array changes its analytic determinant only by
\[
           \exp\left(\sum_{m\le2N^2}\frac{z^m N S_{N,m}}m\right),
\]
which is entire and nonvanishing. Removing repeats is likewise zero-free on the established fixed disk. Thus all \(N\) corrected outer zeros and the sum of their conjugate powers remain exact. The recipe uses this zero extraction for the reflected shore; it is not a new periodic-orbit formula for the reciprocal-adjoint transfer.

Replacing \(\operatorname{Tr}B_N^m\) first by \(p^{\rm prim}_N(m)\) costs \(O_f(N^{-\delta})\) in sup norm in the finite sum, by the TRACE-1130 short/long split and the sharp primitive repeat bound; the \(O(\log N/N)\) low-repeat error is absorbed by reducing \(\delta>0\). Its effect on the pair products is \(O_{f,g}(N^{-\delta})\) in \(L^1\) because (F) ensures \(\|Z_f\|_1\le\|f\|_1+O_f(1/N)\); no large sup multiplier is used at this step. Next the selected correction has \(L^2\) norm \(O_f(W_R N^{-5/8})\) by (C). The preselected polynomial norm is \(O_f(\sqrt{N/\log N})\) by interpolation in (F). Therefore \(\mathbb E|\widetilde Z_f\widetilde Z_g-Z_fZ_g|=O_{f,g}(N^{-\delta}+W_R N^{-1/8}/\sqrt{\log N})\). Combining with (F) gives the promised **absolute** comparison for the true sharp product:
\[
 \boxed{
 \|X_f X_g-\widetilde Z_f\widetilde Z_g\|_{L^1(dx/N)}
 \le C_{f,g}\big((\log N)^{-1}+N^{-\delta}
               +W_R N^{-1/8}/\sqrt{\log N}\big).
 }
\tag{G}
\]
This covers factorial second moments by also subtracting the one-label intersection term (the analogous \(L^1\) individual approximation follows immediately from (F) and the two replacements). It avoids any higher occupancy moment because the true/zero radial comparison is in \(L^1\) before the known native sup cap is applied, while the actual selected signed mass is removed in \(L^2\) much more accurately. It is an additive transfer to a reduced primitive-determinant observable, not an evaluation of that remaining observable. No limit of its second moments or the full \(V_N\) has been shown.
