# The true shrinking Cauchy core for a single frozen Planck field through growing logarithmic echo clocks

Let \(V(s)=\exp(isH)U\) with the actual fixed-coupling odd-level Floquet matrix and the centered real smooth Gabor field of 31159233. The positive cross-spectrum \(\eta_{s,t}\) of the full unpinched matrices is defined there. Write \(\theta\in(-\pi,\pi]\) for the principal angular displacement. For every deterministic \(h=h_N\ne0,\ h_N\to0\) and real baseline \(t=t_N\) satisfying
\[
             h^{-2}+t^2 h^{-4}=o(\log N),                                   \tag{1}
\]
the pushforward of \(\eta_{t+h,t}\) by \(\theta\mapsto\theta/h^2\) converges weakly in probability to the Cauchy law
\[
                         {1/4\over\pi(y^2+1/16)}\,dy .                       \tag{2}
\]
On \(N=41^n\) the convergence is almost sure under arbitrary couplings of the fields over dimensions. Thus this describes the **entire probability core** on a shrinking scale, not a renormalized angular tail or a fixed-strength limit followed by a formal diagonal substitution. At \(t=0\) it includes \(h^2\gg1/\log N\); at any fixed nonzero baseline it includes \(h^2\gg(\log N)^{-1/2}\). The original microscopic strength \(h^2=\lambda/N\) violates (1); no extrapolation of (2) to that problem or unmarked BGS is made.

## 1. Uniform finite-order packet localization with summed cost per elapsed date

Use the actual coherent frame \(E_x=|g_x\rangle\langle g_x|/N\), grid of \(N^2\) points, and the original area-preserving map \(F\) of FM001/FM013. For \(|a|\le c_1\log N\), with a sufficiently small system-only \(c_1>0\), and \(\delta=N^{-3/8}\), the true kernel \(K_a(y,x)=|\langle g_y,U^a g_x\rangle|\) has both its \(N^{-1}\)-weighted absolute row and column sums bounded by \(C e^{C|a|}\). Restricting to \(\mathrm{dist}(y,F^a x)>\delta\), these sums are at most \(C e^{C|a|}N^{-2}\). Each individual entry is at most one.

Here are the time-uniform estimates, since a fixed-time norm error with an unspecified growing constant would not suffice. Use the actual finite-order packet construction of FM013 §§3--4, equations (5)--(7), truncated at envelope index 5. Within a kick, remove the actual trajectory and action. The index-\(\ell\) envelope is propagated by the quadratic metaplectic evolution, with source a sum of the Taylor operators of degrees \(j+2\) acting on lower envelopes with index \(\ell-j\), \(1\le j\le\ell\). Each Duhamel term has at most five insertions and increases polynomial degree by at most \(3\ell\le15\) starting from the Gaussian. The bare cat steps act exactly metaplectically on the same line profiles. On any segment of \(b\) elapsed dates the linearized map and its inverse have norm bounded by \(C e^{C b}\), including partial kicks, by the variational equation and compactness of the fixed finite Fourier symbol. Conjugation of each fixed product of position and derivative operators by this metaplectic segment has Hilbert-norm cost \(C_s e^{C_s b}\) on the corresponding finite Schwartz seminorms (also see the leading-packet proof in the raw continued-1931 coherent-return source §2). The number of insertions and total seminorm order here are fixed. Expanding Duhamel over their dates gives at most \(C(1+|a|)^5\) date choices times bounded-duration integrals at each insertion. Consecutive metaplectic segment lengths add to at most \(C(1+|a|)\), and derivatives of the Hamiltonian Taylor coefficients along the trajectory are bounded independently of its starting point. Consequently every required fixed weighted seminorm of the polynomial-Gaussian profiles, expressed relative to their transported Gaussian, costs \(C e^{C|a|}\), not an exponential in \(a^2\). Equivalently pull each inserted fixed-degree polynomial through the subsequent linear maps to the initial Gaussian; each coefficient is bounded by an exponential in \(|a|\), with at most fifteen factors.

Taylor with the finite Weyl translations and the integral remainder, as in FM013, then bounds the actual finite sampled semiclassical residual by \(C e^{C|a|}\hbar^{(5+3)/2}\) in the \(i\hbar\partial_t\) equation, \(\hbar=(2\pi N)^{-1}\). Sampling uses fixed weighted seminorms, uniformly in the center, not unrestricted \(L^2\) sampling. Unitary Duhamel over all kicks, dividing by \(\hbar\), gives total state-norm error \(C e^{C|a|} N^{-3}\). Pairing the transported polynomial-Gaussian profiles with the final coherent seed and periodizing by Poisson gives the envelope
\[
 C e^{C|a|}\sum_{z\in\mathbb Z^2}
    \exp[-c N e^{-C|a|}|y-F^a x+z|^2]+C e^{C|a|}N^{-3}.                    \tag{3}
\]
Indeed the transported covariance and its inverse have norms at most \(C e^{C|a|}\), and each of the at most fifteen scaled polynomial factors is absorbed into a reduced Gaussian with another such prefactor. The negative-date kernel follows from adjoints, interchanging the centers; bi-Lipschitz constants of \(F^{\pm a}\) can only decrease the Gaussian exponent by \(e^{-C|a|}\). At date zero the periodized Gaussian formula applies directly. Summing a Gaussian of this width on the grid with weight \(N^{-1}\) costs \(C e^{C|a|}\) by the elementary two-dimensional lattice sum, for either fixed input or fixed output (in the other direction use the inverse map estimate). The constant remainder costs \(C e^{C|a|} N^{-2}\). Outside the indicated tube, the exponent at its inner radius is at least \(c N^{1/4} e^{-C|a|}\), which beats all powers on choosing \(c_1\) small. This proves both asserted row/column bounds.

For integer \(0<|b|\le c_1\log N\), also use the *actual* classical grid fraction
\[
 N^{-2}\#\{x:\mathrm{dist}(F^b x,x)\le D\}
       \le C e^{C|b|}(D+C e^{C|b|}/N)^2 .                                 \tag{4}
\]
For positive \(b\), the map \(x\mapsto F^b x-x\) (in the corresponding torus convention) is a covering; its pushed-forward area density is bounded by \(C e^{C|b|}\) from the true uniform cyclic determinant and degree bound in cbf0103e §2, here one date block. For negative \(b\) change variables by the area-preserving inverse map, reversing the sign of the difference. Extend each grid center to its grid square; the defining radius increases by \(C e^{C|b|}/N\) by the derivative bound. Taking area proves (4), also harmless if the right side exceeds one.

## 2. A quantitative annealed echo at growing dates

Take two deterministic schedules \(s_j,t_j\) on \(0\le j<m\), write \(H_j=U^j H U^{-j}\), \(A=\sum_j(|s_j|+|t_j|)\), and let \(c_N(u)= {\bf E}\operatorname{tr}_N e^{iuH}\). For all \(1\le m\le c_1\log N\),
\[
 \left|{\bf E}\operatorname{tr}_N
  \left[\prod_{j=0}^{m-1}e^{is_jH_j}\prod_{j=m-1}^{0}e^{-it_jH_j}\right]
     -\prod_{j=0}^{m-1}c_N(s_j-t_j)\right|
                  \le C N^{-3/4}\exp(C m+C A^2).                           \tag{5}
\]
Again the physical model is a *single frozen field*. Independent copies by date are used only in the comparison proof, never substituted in the statement.

Expand the two schedules in their actual powers. For a degree-\(p\) term, the successive date differences in its coherent cyclic word obey
\(\sum_i|j_{i+1}-j_i|\le2m\), including the closing edge: deleting some dates from the closed forward-then-backward schedule cannot increase its total variation, and repeated powers add zero. A Wick pairing between genuinely different dates comes with one spatial factor bounded by \( |\langle g_x,g_y\rangle|^2+1/N\) and all the others by \(C^p\). Dropping any one cyclic kernel leaves a chain in the normalized trace with base weight \(N^{-2}\) and \(N^{-1}\) per remaining site. By (3) the total absolute chain cost is \(\le C^p e^{Cm}\), **not** \(e^{Cmp}\). The \(1/N\) component of the selected covariance is negligible at the claimed bound. A specified bad propagation edge costs another \(N^{-2}\) by dropping a different cyclic edge; crossing needs at least two occurrences. Sum over the at most \(p\) bad candidates. The selected spatial covariance outside its own \(\delta\) tube is exponentially small, also with this chain bound.

On all retained tubes the selected occurrence labels \(x_i,x_k\) are within \(\delta\); chaining their intervening physical maps produces
\(\mathrm{dist}(F^{j_k-j_i}x_i,x_i)\le C p e^{Cm}\delta\) (or the reversed sign convention). Indeed the propagation of any one increment only uses a subpath of total elapsed absolute time at most \(2m\). By (4) the admissible grid fraction is \(\le C(1+p)^2 e^{Cm}N^{-3/4}\). Run the dropped-edge chain starting from this restricted base point. The selected pairing's total absolute contribution thus costs \(N^{-3/4}C^p e^{Cm}\), absorbing all fixed powers of \(p\) in \(C^p\). The error bound still holds for huge degrees when its right side is not small. Pairings involving only equal dates agree *identically* with those of independent fields assigned to distinct dates.

At even degree \(p=2u\), the total coefficient absolute sum of the Taylor product is \(A^p/p!\), and there are \((p-1)!!\) Wick pairings. Their sum against \(C^p\) is bounded by \(\exp(C'A^2)\); odd degrees vanish in both models. For each fixed finite \(N\) the Taylor/Wick integration is justified either by Gaussian exponential moments of the finite field or by the same summable absolute-coefficient estimates after chain expansion. Peeling the nested independent-date factors gives exactly the product of \(c_N\)'s as in 31159233. This proves (5). By the same normalized trace Lipschitz proof there the true complex trace variance is at most \(C A^2/N\).

## 3. Identification of the moving-core probability law

Use constant schedules \(s_j=t+h,\ t_j=t\). For any fixed \(T>0\), uniformly over \(0\le m\le T/h^2+1\), (1) gives \(m+A^2=o(\log N)\) (increase constants for the fixed \(T\)); these \(m\)'s are all in (5)'s actual logarithmic corridor eventually. Therefore the means of their exact Fourier coefficients \(\widehat\eta_{t+h,t}(m)\) differ from \(c_N(h)^m\) by \(o(1)\), uniformly. By the variance bound and a union/Chebyshev estimate the supremum of the fluctuation also tends to zero in probability, since there are \(O(1+\log N)\) indices and \(A^2=o(\log N)\). On the \(41\)-power tower the union probabilities are summable for every fixed positive tolerance, so convergence is almost sure, simultaneously for each integer \(T\). Negative indices are obtained by conjugation.

The actual uniform trace Gaussian moments show \(c_N(h)=1-\tfrac12\sigma_N^2 h^2+O(h^4)\) uniformly for small \(h\) and \(\sigma_N^2\to1/2\). It follows uniformly on \(|x|\le T\) that \(c_N(h)^{|\lfloor x/h^2\rfloor|}\to e^{-|x|/4}\). The fractional rounding of the test clock incurs vanishing error:
\[
 \left|\int e^{ix\theta/h^2}d\eta-\widehat\eta(\lfloor x/h^2\rfloor)\right|
        \le \int|\theta|\,d\eta
        \le C |h|\,(\operatorname{tr}_N H^2)^{1/2}.
\]
Indeed \(|\theta|\le(\pi/2)|1-e^{i\theta}|\) for the principal lift, and the exact chord-square integral is \(N^{-1}\|V(t+h)-V(t)\|_{\rm HS}^2\le h^2\operatorname{tr}_NH^2\). This estimate does *not* presume that this RMS controls unscaled typical displacements on the smaller \(h^2\) scale. The positive quadratic \(\operatorname{tr}_N H^2\) is bounded in probability, and almost surely along the tower: its variance is \(2\operatorname{Tr}\Gamma^2/N^2\le C/N\). Thus the true real-line characteristic functions converge, uniformly on compact sets in probability (almost surely on the tower), to \(e^{-|x|/4}\). Lévy continuity and the elementary Fourier transform of the Cauchy density give (2); for convergence in probability one may apply the deterministic continuity theorem on an almost-sure convergent subsubsequence of any subsequence. This is a joint dimension/small-strength limit with an explicit scale condition independent of the native eigenvalue counts.

**Dependencies and boundaries.** Existing actual FM013 fixed-order packet and FM001 hyperbolic geometry; continued-1931 leading coherent recurrence for the time-uniform metaplectic seminorm mechanism, not as a high-order conclusion; cbf0103e §2 for the actual classical covering bound; 31159233 for physical Wick framework, nested echo and Gaussian trace normalization, with the time-uniform estimates above proving the growing-clock extension. No new external scientific contract. A joint estimate of the necessary strength at \(m\asymp N\) is not implied by (5); (2) must not be used to select the literal unmarked microscopic point process.
