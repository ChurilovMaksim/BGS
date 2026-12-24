# Actual negative distinct-orbit cancellation for vanishing endpoint shifts

**Claim:** BGS-TRACE-1129.

Keep \(U=U_N\), \(\tau=10^{-80}\), \(N=41^n\), and the TRACE-765 explicit corrected signed periodic-orbit sum \(p_N(m)=P_N(m)\). Use its **actual** periodic weights, including the unit-modulus order-\(1/N\) phase, and also the **exact physical W6** sector decomposition of \(\operatorname{Tr}U^m\) ([the full physical-sector microscopic log-determinant covariance proof](physical_micro_logdet_covariance_signed_protected_20261204.md)). These are two separately defined quantities; the following sum is not an assertion of termwise matching of orbit phases. Angular origin is uniform on the unfolded circle of length N, and the empirical intensity is one. All intervals below are in unfolded units. No fixed positive window count law or value of the canonical \(V_N\) is asserted.

Let \(R_N\to\infty\), \(R_N^2=o(\log N)\), e.g. \(R_N=\log\log N\). Set
\[
 a=a_N=R_N/N,\qquad d=d_N=(\log N)/(N R_N),\qquad
 r=e^{-a/N},\quad v_a(t)=2e^{-at}-e^{-2at}.
\]
Thus \(d/a=(\log N)/R_N^2\to\infty\). For a real interval I, let \(W_I\) be its real two-radius smoothed count, using either the physical coefficients \(\operatorname{Tr}U^m\) or the corrected coefficients \(p_N(m)\) in formula (8) of the [corrected determinant theorem](native_corrected_orbit_determinant_micro_matching.md). The signed distinct-geometric-orbit subtotal of its variance, in either corresponding decomposition, satisfies
\[
 \operatorname{Var}_{\ne}(W_{[0,d]})
 =-\frac1{\pi^2}\log(d/a)-C_J+o(1),\qquad
 C_J=\frac{\log(\pi/2)+4\log(3/2)}{\pi^2}.
 \tag{1}
\]
For fixed \(\ell>0\), the actual endpoint-shift increment \(W_{[d,\ell+d]}-W_{[0,\ell]}\) has signed distinct-geometric-orbit variance subtotal
\[
 \operatorname{Var}_{\ne}(W_{[d,\ell+d]}-W_{[0,\ell]})
 =-\frac2{\pi^2}\log(d/a)-2C_J+o(1).
 \tag{2}
\]
Both total variances are \(O(1/R_N)\), so (1)–(2) are genuine compulsory cancellations against growing **positive** same-orbit subtotals. The shifts are vanishingly small even in unfolded units; they do not prove cancellation for a full fixed-sized window. The dominant clock range is super-Heisenberg.

## 1. Total endpoint increment variance, not just weak smoothing

For any interval of length d the native short trace Fejér cap yields a deterministic pointwise count \(\le C(N/\log N+d)\le C'N/\log N\) at every origin. Its exact mean is d, so its physical sharp count has squared \(L^2\) norm \(O(d N/\log N)=O(1/R_N)\). The same holds for any translate. Convolution on the origin circle with \(P_r,P_{r^2}\), or the nonnegative Haar-mean-one kernel \(J=2P_r-P_{r^2}\), is \(L^2\)-contractive. This proves the total variance bound for the real physical two-radius window.

For the corrected series the pointwise relative scalar-resolvent estimate plus the signed geometric remainder in the determinant note gives
\[
 |W_I^{\rm per}-W_I^{\rm phys}|
 \le C(Na)^{-1}\big(C_{I,r}^{+}+C_{I,r^2}^{+}\big)+C|I|N^{-\delta},
\]
where \(C_{I,r}^{+},C_{I,r^2}^{+}\) are the respective positive physical Poisson-smoothed counts. The inequality follows by integrating the pointwise error separately at the two radii over the specific shifted interval. With \(|I|=d\), their \(L^2\) bounds just proved yield the same \(O(1/R_N)\) squared norm for \(W_I^{\rm per}\); in fact the difference has smaller norm since \((Na)^{-1}=R_N^{-1}\). The analytic norm comparison is legitimate since \(Na\to\infty\). Thus no unweighted microscopic UI is used even for this squared variance statement. The fixed-window endpoint increment is exactly \(W_{[\ell,\ell+d]}-W_{[0,d]}\), by the linear additivity of window integrals; apply the same bound to both short windows. All means are the exact lengths, or zero for the increment.

## 2. Positive diagonal and exact asymptotic

Let \(I_d(t)=\int_0^d e^{2\pi i t u}\,du\), so \(|I_d(t)|^2=\sin^2(\pi d t)/(\pi^2t^2)\). The total actual variance is a sum of nonnegative frequency energies
\[
 2N^{-2}\sum_{m\ge1} v_a(m/N)^2 |I_d(m/N)|^2
             \left|\mathsf p_N(m)\right|^2
\]
with \(\mathsf p_N=\operatorname{Tr}U^m\) or \(P_N(m)\) as appropriate. In the corrected orbit decomposition, a given primitive closed orbit and all its rooted returns have the same closed action, correction, and stability multiplier. The correction is unimodular by TRACE-765 §J. Hence the exact same-geometric-orbit subtotal in \(|P_N(m)|^2\) is
\[
 D_m^{\rm cl}=\sum_{x\in\operatorname{Fix}F^m}d(x)|\det(I-D F^m(x))|^{-1}
 =m+O(m\vartheta_0^m),\quad 0<\vartheta_0<1,
\]
by [the stability-weighted periodic theorem](weighted_periodic_equidistribution.md) and [the classical pair diagonal](../spectral_research/proofs/research_continuation_2026_10_20/classical_trace_and_pair_diagonal.md); \(d(x)\) is least period, so repetitions are counted correctly. In the exact physical W6 expansion the full-sector same-orbit subtotal differs from \(D_m^{\rm cl}\) by
\[
 O(m^2N^{-2} e^{C m/N^2}+N^{-1} m^3 b^m),\qquad b<1,
\]
as established in (A) of the microscopic logdet covariance proof. Multiply by the count weight above and use \(|I_d(m/N)|^2\le C\min(d^2,N^2/m^2)\); the total error is \(O((Na)^{-1}+N^{-3})=o(1)\), since \(v_a^2\le4e^{-2am/N}\) and \(Na\to\infty\). The exponentially small classical error also contributes \(O(N^{-2})\) for \(d\le1\). These estimates also allow any fixed bounded extra endpoint-translation multiplier in the frequency weight.

It remains to compare the positive Riemann sum from \(D_m=m\) to
\[
 D(d,a)=2\int_0^\infty t\,v_a(t)^2|I_d(t)|^2\,dt
       =\frac{1}{\pi^2}\int_0^\infty
         \frac{(1-\cos 2\pi d t)(4e^{-2at}-4e^{-3at}+e^{-4at})}{t}\,dt .
\]
The Riemann error is \(O(N^{-1}\log(2/a))\): the integrand is O(t) with bounded derivative on \(0<t\le1\), and on \(t\ge1\) its derivative is bounded by \(C e^{-2at}(t^{-1}+t^{-2}+a t^{-1})\) uniformly \(0<d\le1\). The same estimate holds after multiplying by \(\cos(2\pi\ell t)\) for fixed \(\ell\). Integrate by differentiating in \(b\) the elementary identity \(\int_0^\infty (1-\cos bt)e^{-st}\,dt/t=\frac12\log(1+b^2/s^2)\). This yields exactly
\[
 D(d,a)=\frac{4\log(1+(\pi d/a)^2)-4\log(1+(2\pi d/(3a))^2)
                              +\log(1+(\pi d/(2a))^2)}{2\pi^2}
       =\pi^{-2}\log(d/a)+C_J+o(1).
\]
Subtracting from the total \(o(1)\) proves (1).

For the endpoint increment the weight has the extra factor \(|e^{2\pi i\ell t}-1|^2=2-2\cos(2\pi\ell t)\). The cosine-weighted version of D is \(O_\ell(d^2)\): for \(s=2a,3a,4a\), \(b=2\pi d,c=2\pi\ell\) the integral is
\[
 \int_0^\infty (1-\cos bt)\cos(ct)e^{-st}\,dt/t
 =\tfrac14\log\frac{(s^2+(c+b)^2)(s^2+(c-b)^2)}{(s^2+c^2)^2}.
\]
The expression is even in b and uniformly quadratically small for fixed c nonzero and \(|b|\le c/2\). This proves (2). All signed distinct-orbit series are interpreted after exact finite orbit grouping at each m. Their series over m is absolutely summable for each N, because it is the difference of the full damped variance and its positive same-orbit subtotal; no absolute ungrouped pair cancellation is asserted.

## 3. Where the necessary negative term lives

The main logarithmic term is supported between \(N/d\) and \(N/a\), up to a bounded contribution outside, since below \(N/d\) use \(|I_d|\le d\), and above \(N/a\) the factor \(e^{-2am/N}/m\) is summable with O(1) mass. This range is \([N^2R_N/\log N,N^2/R_N]\), far beyond every fixed multiple of N. On any dyadic block \(M\le m\le2M\) with \(Md/N\to\infty\) and \(Ma/N\to0\), the same-orbit subtotal is \((\log 2)/\pi^2+o(1)\): the weight \(v_a\) tends uniformly to 1 there, the constant term of \((1-\cos(2\pi m d/N))/(\pi^2 m)\) sums to the displayed value, and the nonconstant term is \(O(N/(Md))\) by geometric summation and Abel summation. The total positive spectral contribution on each such block is \(o(1)\), bounded by the full \(O(1/R_N)\) variance. Thus its complete distinct-orbit subtotal is \(-(\log2)/\pi^2+o(1)\), with doubled coefficient for the endpoint increment (the additional nonconstant cosine terms have frequencies \(\ell,\ell\pm d\) and obey \(O_\ell(N/M)\)). This holds separately for the exact physical and explicit corrected signs. It is an actual negative interference theorem in a regime where the phase regularity of microscopic endpoints is forced, not a control of the unmarked canonical Heisenberg band.

## 4. Complete signed remainder in ordinary super-Heisenberg bands

Fix constants \(0<\alpha<\beta\). Let \(M=M_N\) satisfy \(M\log N/N^2\to\infty\) and \(M/N^2\to0\). For either actual exact or corrected coefficient \(\mathsf p_N(m)\), the complete positive band energy obeys
\[
 E_{M,N}=N^{-2}\sum_{\alpha M\le m\le\beta M}|\mathsf p_N(m)|^2\ll_{\alpha,\beta} M/\log N=o(M^2/N^2).
\]
To prove this choose radius \(\rho=e^{-1/M}\). The native scalar Fejér arc bound implies a pointwise positive Poisson density bound \(f_U\ll M/\log N\): inside an arc of radius \(1/\log N\) the kernel is \(O(M)\) and empirical mass \(O(1/\log N)\); outside it the kernel is \(O((\log N)^2/M)\). Since mean density is one, its squared integral is \(O(M/\log N)\). The pointwise relative Ward comparison to the corrected density has multiplicative error \(O(M/N^2)\) and additive error \(O(N^{-\delta})\) by the corrected determinant theorem. Hence both squared integrals are \(O(M/\log N)\). Parseval identifies the normalized positive-frequency coefficient sum with half the squared integral minus one; each band weight \(\rho^{2m}\ge e^{-2\beta}\), proving the estimate. The same-orbit band diagonal is \(N^{-2}\sum_{\alpha M\le m\le\beta M}m=(\beta^2-\alpha^2)M^2/(2N^2)+o(M^2/N^2)\). The corrected diagonal error is exponentially small, and for the exact physical coefficients (A) gives an additional \(O(M^3N^{-4}e^{C\beta M/N^2})=o(M^2/N^2)\). Therefore in each separate decomposition the complete distinct-orbit subtotal \(E_{M,N}^{\ne}\) satisfies
\[
 \frac{N^2}{M^2} E_{M,N}^{\ne}\to-\frac{\beta^2-\alpha^2}{2}.
\]
For the corrected decomposition alone the same conclusion also holds for \(M\asymp cN^2\) with sufficiently small fixed upper constant \(c>0\) so that the resolvent perturbation bound applies. The physical coefficient from (A) is not asserted at fixed \(M/N^2>0\). This is a complete normalized distinct-orbit cancellation over the specified super-Heisenberg bands, not the canonical \(m\asymp N\) statistic.
