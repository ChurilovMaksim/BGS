# Marked pressure-zero action equidistribution for the actual corrected and principal phases

**Claim:** BGS-TRACE-1133.

Use the exact original fixed map, literal pin, and [the damped transfer (A)–(C)](native_pressure_zero_action_dephasing_and_primitive_determinant.md). No half-density signed pair estimate or eigenvalue law is inferred.

## Action phase equidistribution for the actual positive inverse-unstable orbit law

This is equidistribution of actual orbit actions under the full inverse unstable weight, not the physical eigenvalue count law. Let
\[
 S_m=\sum_{F^m x=x}a_{m,x}^2,\qquad
 \nu_{N,m}=S_m^{-1}\sum_{F^m x=x}a_{m,x}^2\,\delta_{\Theta_{N,m}(x)}
\]
on \(\mathbb R/\mathbb Z\), where \(a_{m,x}^{\mathrm{pq}}(N)=e(NA_{m,x})\) and initially \(\Theta_{N,m}=NA_{m,x}\pmod1\). W6 gives \(S_m\) bounded above and bounded away from zero at large m. For the \(j\)-th nonzero Fourier coefficient, take \(\ell=|j|N,\ c=0\) in (C), and calibrate by the \(|j|\)-th tensor power of the level-N holonomy; negative j follows by conjugation. This proves \(|\widehat\nu_{N,m}(j)|\le C|j|N .6^m\) for all integers \(j\ne0\). The error bound in (B) is harmless because \(B\) is unimodular and the vertical correction is \(O(.2^m)\).

An elementary finite-band discrepancy bound gives exponential arc discrepancy at \(m\asymp N\). For clarity convolve an interval enlarged by width \(\eta=K^{-1/2}\) at both endpoints with the ordinary Fejér kernel of degree \(K-1\). On the original interval this convolution is at least \(1-O(1/(K\eta))\), since the Fejér tail beyond \(\eta\) is \(O(1/(K\eta))\). Upper-bound the interval mass by integrating this finite trigonometric polynomial and dividing by that lower value; apply the same bound to its complement. The arc length enlargement is \(O(\eta)\) and the nonzero Fourier coefficients of the convolved indicator are \(O(1/|j|)\). This proves discrepancy \(\ll K^{-1/2}+\sum_{1\le j<K}|\widehat\nu(j)|/j\le C(K^{-1/2}+KN .6^m)\). Choose \(K\asymp(N .6^m)^{-2/3}\) when \(N .6^m\) is small. This is \(O((N .6^m)^{1/3})\). Only the high Fourier modes \(|j|N\) are used; no unproved assertion about the finitely many small absolute Chern levels is needed.

For the physically corrected phase \(\Theta_{N,m}=NA_{m,x}+B_{m,x}/(2\pi iN)\), its \(j>0\) Fourier moment uses the same auxiliary level \(jN\) and physical scalar rate \(j\,b/N\). For \(1\le j\le N\) the coefficient \(j/N\) is bounded by 1. The proof of (A) uses only a fixed absolute bound on the scalar coefficient of \(b\) in the real kick (all degree/shift bounds remain the same), so it applies to this bounded rate uniformly, even though its representation as \(c/\ell\) would give \(c=j^2\). The graph factor \(\exp(jB_m/N)\) is still unimodular. Hence the same Fourier estimate up to \(j=N\), and the Fejér argument with \(K=N\) gives \(O(N^{-1/2}+N^2 .6^m)\) discrepancy for the corrected action at Heisenberg clocks. These statements compare a classical weighted one-orbit action phase distribution with Haar, not the double sum of half-density primitive amplitudes.

A finite collection of analytic base marks can be retained in (C). If each \(f_i\) has absolutely summable physical Fourier coefficients with fixed exponential weight, multiplication by \(f_i\) on the base in the real packet realization has uniformly bounded operator norm \(C_{f_i}\) for large \(\ell\). Indeed the exact splitting of a mode is \(W_d\otimes\exp(\ell^{-1/2}S_d)\); the Gaussian displacement inflates the exponential packet radii by at most \(\exp(C|d|/\sqrt{\ell})\), swallowed by the fixed Fourier weight. Insert these multiplications at any dates around the circle and split powers of the damped transfer at those dates. In the trace estimate one positive-length gap supplies trace norm \(O(\ell)\) times its usual exponential decay, and the other gaps use (A); total decay is \(.6^m\), with at most a fixed constant per mark and the product of the multiplication norms. The exact graph trace inserts the product of the \(f_i\) values at the specified periodic orbit dates, and the vertical-denominator removal error is bounded by \(C .2^m\prod_i\|f_i\|_\infty\) using W6. This is marked pressure-zero dephasing uniformly in the placement of the marks. It is not a statement for nonanalytic hard cylinders, arbitrary \(N\)-dependent growing Fourier norms, or typical conditioned long distinct half-density pairs.


### A linear-density family of marked observations can be decorrelated jointly

Fix a finite nonnegative analytic partition of unity \(f_b\) on the base, with absolutely summable physical Fourier coefficients at a fixed positive exponential weight for each b. For any k distinct cyclic dates \(t_1,\ldots,t_k\) of the real period m and any word \(\mathbf b=(b_1,\ldots,b_k)\), define the positive measure \(\mu_{\mathbf b}\) on the phase circle by weighting each actual orbit point \(x\) of the probability law \(S_m^{-1}a_{m,x}^2\) by \(\prod_i f_{b_i}(F^{t_i}x)\), and push it to its original principal or corrected action phase. Equivalently, given x the labels are drawn independently with the specified distributions. Pointwise partition of unity gives \(\sum_{\mathbf b}\mu_{\mathbf b}(\mathbb T)=1\).

The marked bound above is uniform for k growing up to m: split the exact cyclic operator word at the k multiplication dates, with positive gaps summing to m, use trace norm on one power and operator norm on every other power. Therefore there are fixed constants \(C_b\ge1\) (absorbing the uniform C per gap and the sup norm of that label) such that at every permitted harmonic \(j>0\),
\[
 |\widehat\mu_{\mathbf b}(j)|
   \le C jN\, .6^m\prod_{i=1}^k C_{b_i}.
\]
Uniform graph trace holds for each finite list; its vertical-error bound adds \(O(.2^m)\prod_i\|f_{b_i}\|_\infty\), already covered, not a time-uniform stationary-phase error. The harmonic range is all \(j\ge1\) for the principal phase and \(j\le N\) for the corrected phase. By the same Fejér interval majorant/minorant of degree \(K-1\), applied to every positive \(\mu_{\mathbf b}\) and summed, the zero-mode collar error sums only once:
\[
 \sup_{I\text{ arc}}\sum_{\mathbf b}
   |\mu_{\mathbf b}(I)-|I|\,\mu_{\mathbf b}(\mathbb T)|
 \le C\big[K^{-1/2}+KN\, .6^m(\sum_b C_b)^k\big].
\]
This uses the total mass identity for the constant Fourier terms and the triangle inequality over the positive harmonic error bounds. It does not divide by tiny conditional label-word probabilities. Choose any fixed \(c_*>0\) with \(.6(\sum_b C_b)^{c_*}<1\); then for all \(k\le c_*m\), this is exponentially small for principal phase by taking \(K\asymp[N(.6(\sum C_b)^{c_*})^m]^{-2/3}\), and is \(O(N^{-1/2})\) for corrected phase at \(K=N\) and \(m\asymp N\). This is joint decorrelation for each phase interval against the finite word observations; it is not total variation against a continuum Haar phase (the orbit law is atomic), nor a half-density primitive-pair result.
