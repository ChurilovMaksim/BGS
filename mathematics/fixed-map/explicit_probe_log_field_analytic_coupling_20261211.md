# The dimension-limit log field is a circular Gaussian field modulo an analytic function

**BGS-TRACE-494 (scoped).**

11 December 2026. **Changed deterministic probe or relative interpolant.
Odd dimension first; degree cutoff second. Not the literal frozen family.**
Take any single good comparison quantization \(V_N\) of the
[explicit action and quantum trace theorem](explicit_probe_odd_trace_gaussian_20261211.md).
For the [relative version](relative_primitive_actions_preserve_native_jets_20261211.md),
only finitely many primitive orbits are protected, and all other primitive
actions split relative to them. The conclusions below hold for both.

For each fixed cutoff \(M\), form the actual spectral statistic
\[
  Z_{N,M}(\phi)=-\sum_{m=1}^M e^{im\phi}\operatorname{Tr}(V_N^m)/m .
\]
This is a finite Fourier sum of functions of the individual eigenangles
of the quantized map. No logarithm of a determinant at the unit circle
is defined or assumed by this notation. Under odd-dimension sampling
\(N\in[X,2X]\), the full coefficient vector up to \(M\) has the limit
\((-Y_m/m)_{m\le M}\) of the linked proof. These finite limits are
consistent in \(M\).

**Strong comparison.** On a single probability space one may realize this
entire dimension-limit positive-frequency field and independent standard
circular complex Gaussians \(G_m\), \(\mathbb E|G_m|^2=1\), so that
\[
 \mathbb E\sum_{m\ge1} R^m\left|{Y_m\over m}-{G_m\over\sqrt m}\right|<\infty,
                  \qquad R=1+1/16000 .                            \tag{1}
\]
In particular the difference between their holomorphic power series
on \(|z|<1\) extends holomorphically to \(|z|<R\), almost surely.
At the boundary it is real analytic in the angle. The correction need
*not* be independent of the Gaussian field. The positive-frequency
Gaussian series \(-\sum_{m\ge1}G_m z^m/\sqrt m\) has covariance
\(-\log(1-z\bar w)\). Its boundary and that of the comparison field are
random distributions in every \(H^{-s}(\mathbb T),\ s>0\), not generally
pointwise functions. This is a coupling of **coefficient limits**, not
a bound between a finite unaltered matrix and a Gaussian matrix.

## 1. Independent primitive-length blocks

First use the unprotected notation of the linked theorem; the finite
protected modification is treated below. Write \(d=|P|\) and
\(a_{P,m}=\Lambda_{P,m}^{-1/2}/(1-\Lambda_{P,m}^{-1})\) when \(d\mid m\).
Here \(\Lambda_{P,m}\ge5^m\), and \(\lambda=3+2\sqrt2<6\).
The same independent Haar \(Z_P\) is used at every repetition. Split
\[
 {Y_m\over m}=A_m+B_m,\quad
 A_m=\sum_{P: d=m} a_{P,m}Z_P,\quad
 B_m=\sum_{P:d\mid m,\, d<m}{d\over m}a_{P,m}Z_P^{m/d}.
\]
The \(A_m\) are independent across \(m\); the \(B_m\) are **not**
taken independent. Orthogonality of different primitive phases at one
clock, \(a_{P,m}^2\le2\cdot5^{-m}\), and at most
\(O(\lambda^{m/2})\) primitive short orbits give
\[
 \mathbb E |B_m|\le\|B_m\|_2
 \le C(\lambda^{1/4}/\sqrt5)^m.                                  \tag{2}
\]
Put \(\sigma_m^2=\mathbb E|\sqrt m A_m|^2\). From the variance \(D_m\)
and the weighted count of proper-period fixed points in the linked theorem,
\[
 |\sigma_m^2-1|\le C\left(\vartheta^m+(\sqrt\lambda/5)^m\right),
                   \qquad \vartheta=1-1/8000 .                     \tag{3}
\]
Indeed \(D_m/m-\sigma_m^2\) is the proper-orbit subtotal
\(m^{-1}\sum_{d<m,d\mid m}d^2a_{P,m}^2\). Since \(d^2/m\le d\), the
sum of the coefficients apart from \(a^2\) is bounded by the proper-*root*
count \(O(\lambda^{m/2})\), not an unrestricted quadratic orbit count.
Every single summand of \(\sqrt m A_m\) has norm at most
\(w_m=\sqrt m\,5^{-m/2}/(1-5^{-m})\).

## 2. A summable Gaussian coupling, not only a fixed-vector CLT

For completeness the needed Wasserstein estimate follows by elementary
replacement. Regard complex variables as real two-vectors. Let \(S\) be
a sum of independent centered vectors \(X_i\), circular with deterministic
radii \(r_i\le w\) and \(\sum r_i^2=\sigma^2\le C\). Replace each by
an independent circular Gaussian with the same covariance matrix
\((r_i^2/2)I_2\). For a real 1-Lipschitz \(f\), smooth it by a centered
Gaussian of standard deviation \(\delta\). This changes either expectation
by \(O(\delta)\). The third derivative of the smoothed function is bounded
by \(C\delta^{-2}\): integrate \([f(x-y)-f(x)]D^3\gamma_\delta(y)\)
and use the finite unit-Gaussian weighted derivative moment. In a
Lindeberg telescope the first two Taylor terms cancel, conditioning on
the other variables. The third absolute moments of the two collections
sum to \(O(\sum r_i^3)\le Cw\). Consequently
\[
 W_1(S,\sigma G)\le C(\delta+\delta^{-2}w)\le C w^{1/3}
\]
by taking \(\delta=w^{1/3}\); \(w=0\) is immediate. The first inequality
uses the Kantorovich–Rubinstein duality for laws on \(\mathbb R^2\)
with finite first moment. Coupling \(\sigma G\) and \(G\) by the same
\(G\) costs \(C|\sigma-1|\le C|\sigma^2-1|\).
Applying this to \(\sqrt m A_m\), and then rescaling, gives
\[
 W_1(A_m,G/\sqrt m)
 \le {C\over\sqrt m}
       \big(w_m^{1/3}+\vartheta^m+(\sqrt\lambda/5)^m\big).          \tag{4}
\]

Choose an optimal (or arbitrarily near-optimal, with a summable additional
error) coupling at each degree \(m\). To retain the true joint law that
includes the repetitions, conditionally sample \(G_m\) from this coupling
given \(A_m\), *leaving the original primitive phases themselves in place*.
This uses regular conditional laws on Euclidean spaces. The underlying
primitive phases at disjoint degrees are independent and the conditional
randomizations can be chosen independently, so the resulting \(G_m\)'s
are independent standard Gaussians. In contrast, drawing a new copy of
the primitive phases at every repeated degree would not prove (1).
The triangle inequality and (2)–(4) establish (1), since
\[
 R\vartheta<1,\quad R^4\lambda<25,\quad R^6<5 .
\]
They also cover the smaller rate \(\sqrt\lambda/5\). Finite early
degrees can always be coupled at finite first cost. Tonelli gives
almost sure absolute summability with the stated exponential weight.
The Gaussian series belongs to \(H^{-s}\) almost surely for each
\(s>0\) by \(\sum m^{-1-2s}<\infty\), and simultaneously for all
\(s>0\) by a countable nested choice; (1) transfers that statement.

If finitely many designated primitive orbits retain the native action
relations, restrict first to an odd residue modulo 8, absorb the fixed
metaplectic phase into the primitive Haar variables, and retain the
protected phase law from its geometric progression. The latter is
independent of all unprotected Haar phases. The protected contribution
to \(Y_m/m\) is bounded deterministically by
\(C_{\mathcal S}5^{-m/2}/m\), since the protected primitive lengths are
fixed, even if their phases are perfectly coherent. Its coefficients
are summable with weight \(R^m\). Omitting the finitely many affected
primitive-degree rows from (3)–(4) makes no difference. Mixtures of
odd residues are handled conditionally; the Gaussian product law is
the same in each, so their mixture is still that product law. This
proves (1) even when keeping the literal protected coincidences in
a *perturbed comparison map*. It does not prove (1) for the original
map without this perturbation.

## 3. Coalescing angles and a true truncated log statistic

For any finite angle list \(\phi_j=\phi_j(M)\), let
\(0\le \delta_{ij}\le\pi\) be their circular distance. Suppose the
following limits exist, with value 1 for identically coincident angles:
\[
 c_{ij}=\lim_{M\to\infty}
 \min\!\left(1,{\log^+(1/\delta_{ij})\over\log M}\right).
\]
Use the convention \(1/0=+\infty\) whenever a pair coincides, and
\(c_{ii}=1\). Then
\[
 \lim_{M\to\infty}\lim_{X\to\infty}
 {\cal L}_{N\ {\rm odd},\,X\le N\le2X}
 \left(\frac{ Z_{N,M}(\phi_j(M))}{\sqrt{\log M}}\right)_j
       = {\cal N}_{\mathbb C}(0,[c_{ij}])
\]
as weak convergence, with circular complex Gaussian target,
\(\mathbb E Z_i\overline{Z_j}=c_{ij}\), \(\mathbb E Z_i Z_j=0\).
The target can be degenerate. For example distinct fixed angles give
independent variables, whereas separation \(M^{-\alpha}\) yields
correlation \(\min(1,\alpha)\) for \(\alpha>0\).

Indeed on the coupling (1) the truncated limit polynomial differs from
the corresponding Gaussian truncation by \(O(1)\), uniformly in both
the cutoff and *all angles*, almost surely. The Gaussian vector is
already exactly Gaussian at finite \(M\). Its covariance before scaling
is \(\sum_{m\le M}e^{im(\phi_i-\phi_j)}/m\). Uniformly in the angular
distance this equals \(\log^+\min(M,1/\delta_{ij})+O(1)\) in complex
modulus of the difference. For \(0<\delta\le1\) sum first to
\(\min(M,\lfloor1/\delta\rfloor)\), replacing \(e^{im\delta}\) by
one at total cost \(O(1)\). Partial summation and the geometric-series
bound \(2/|1-e^{i\delta}|\) give \(O(1)\) for the remaining tail.
For \(\delta\ge1\) use just the latter bound; for zero the harmonic
sum is \(\log M+O(1)\). This proves the covariance formula and the
convergence. A countable subsequence gives the same conclusion whenever
only subsequential correlation limits exist.

**Order of limits.** Fixed-cutoff convergence is exactly a statement
about the eigenangles of \(V_N\). One may take dimension first at fixed
\(M\), then let the cutoff grow and get the random \(H^{-s}\) field or
the coalescing-angle law. These statements do not exchange the infinite
Fourier tail with the quantum dimension limit and give **no** convergence
claim for \(\log\det(I-zV_N)\) without a cutoff at the boundary, its
extremes, a fixed-matrix microscopic law, or Heisenberg-time traces.
