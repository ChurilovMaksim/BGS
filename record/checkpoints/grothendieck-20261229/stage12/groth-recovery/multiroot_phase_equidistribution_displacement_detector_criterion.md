# A general multiroot Fourier criterion for phase equidistribution under correlated displacement detectors

This is a finite-group analytic theorem. It does not assert by itself that the native physical phases satisfy its harmonic approximation hypothesis. For use with the original W6 coefficients the hypothesis must be independently justified at the literal physical coupling, for all fixed positive and negative integer harmonics, including parity of auxiliary dimensions.

Let G be a finite abelian group, let b:G→[0,∞) and phase α:G→U(1) (arbitrary where b=0). Set f_h(X)=b_X α_X^h for integer h, D=Σ_X b_X²>0. Write unnormalized Fourier transform `hat f(χ)=Σ_X f(X) conjugate χ(X)`. On a sequence of such data indexed by N, suppose for each fixed H≥1 and each δ>0 there exist complex functions g_h for 0<|h|≤H with
\[
 |g_h(X)-f_h(X)|\le\delta b_X,\qquad
       \max_{\chi}|\widehat g_h(\chi)|\le C_{H,\delta} B_N,
                                                                    \tag{1}
\]
uniformly in X and the sequence, where B_N>0 is a specified scale. Only the finitely many requested nonzero harmonics need satisfy (1); no Fourier sup estimate for b itself is assumed. The pointwise approximation requirement is deliberate so a very small positive detector mass is not spuriously compared to an absolute error.

For k≥1, choose any nonnegative s:G^{k-1}→[0,∞) and define
\[
 Z_s=\sum_{X\in G,\ \mathbf v\in G^{k-1}}
                 s(\mathbf v)\prod_{i=0}^{k-1} b_{X+v_i},\qquad v_0=0,
 \quad
 \mathbb P_s(X,\mathbf v)=Z_s^{-1}s(\mathbf v)\prod_i b_{X+v_i}.
\]
Assume Z_s>0. The v variables are **arbitrary full displacements** in the true group: s may be nonfactorable, impose exact relations, include zeros or proper repeats, and depend on every v. No independence of the roots holds under this law in general. Let Φ_i=α_{X+v_i}. The detector may vary with N and k; it may select a vanishing fraction of all possible tuples.

**Theorem.** For any fixed H,J≥1, any nonzero vector of integer charges \(\mathbf h=(h_0,\ldots,h_{k-1})\) with at most J nonzero entries and each |h_i|≤H, and any complex displacement test a(\mathbf v) of modulus≤1,
\[
 |\mathbb E_s[a(\mathbf v)\prod_i\Phi_i^{h_i}]|
 \le C_J\delta
    +C_{H,J,\delta} \frac{B_N D^{(k-1)/2}\|s\|_{\ell^2(G^{k-1})}}{Z_s}
                                                                    \tag{2}
\]
for each fixed 0<δ≤1/2. Constants are independent of k, h_i, s, a, with only J entries ever approximated. In particular if
\[
                Z_s/(B_N D^{(k-1)/2}\|s\|_2)\longrightarrow\infty,     \tag{3}
\]
then for any choice of bounded number of distinct root indices their joint phase law tends to independent Haar phases, **jointly with arbitrary unit-bounded displacement tests**. More precisely for any fixed continuous test of these phases, subtracting its torus Haar integral makes its expectation times any such displacement test tend to zero uniformly in the chosen indices. This statement remains meaningful for growing k and changing s. It is finite-dimensional weak phase convergence, not exact independence at finite N or total variation to a continuum for a discrete distribution.

**Proof.** Denote the signed coefficient before summing displacements,
\[
    C_{\mathbf h}(\mathbf v)=\sum_X\prod_i f_{h_i}(X+v_i).
\]
Replace each of the at most J nonzero-harmonic functions by g_h, leaving zero-index factors b untouched. Telescoping the product pointwise and using |g_h|≤(1+δ)b gives
\[
 |C_{\mathbf h}(\mathbf v)-\widetilde C(\mathbf v)|
 \le J\delta(1+\delta)^{J-1}\sum_X\prod_i b_{X+v_i}.
\]
After multiplying by s|a|≤s and summing, this costs C_J δ Z_s, regardless of how tiny or huge Z_s is.

One index i_0 has h_{i_0}≠0. Reroot the algebraic displacement parametrization at that index, X'=X+v_{i_0}, v'_i=v_i-v_{i_0} for i≠i_0; the map from the original k−1 displacement list to the rerooted list is a bijection of G^{k-1}, since the original v_0=0 can be recovered from v'_0. If i_0=0 no change is needed. It preserves counting l2 norms of coefficient arrays and of the detector; it does not assert any physical orbit rotation. With relabeling write g_0 for the selected nonzero-harmonic factor, and g_i for all other chosen factors (including b). The unnormalized Fourier transform in all k−1 displacement variables is exactly
\[
 \widehat{\widetilde C}(\chi_1,\ldots,\chi_{k-1})
   =\widehat g_0\left((\prod_{i=1}^{k-1}\chi_i)^{-1}\right)
                        \prod_{i=1}^{k-1}\widehat g_i(\chi_i).
\]
Indeed changing Y_i=X'+v'_i each Fourier factor leaves χ_i(X') (under our conjugate convention), whose product is the inverse argument at the base factor. Applying finite Parseval in G^{k-1} and the one sup bound at i_0,
\[
 \sum_{\mathbf v}|\widetilde C(\mathbf v)|^2
  \le C_{H,\delta}^2 B_N^2
       \prod_{i\ne i_0}\left[|G|^{-1}\sum_{\chi_i}|\widehat g_i(\chi_i)|^2\right]
  \le C_{H,\delta}^2 B_N^2(1+\delta)^{2J}D^{k-1}.
\]
There is no |G|^{k-1} prefactor, joint phase covariance hypothesis, or Fourier bound on the positive b. Cauchy with s a now proves (2). For k=1 the same proof is the single trivial-character sup bound with empty products and the scalar detector. Given (3), take limsup at fixed δ then δ↓0. Approximate each fixed continuous phase test uniformly by a finite trigonometric polynomial on U(1)^d to conclude the stated joint Haar convergence. Zero charge is exactly the Haar integral and does not require the approximation.

**Useful native-scale interpretation, conditional.** If (1) can be justified with B_N=N and the original W6 b,φ, D=1+O(e^-cm), then (3) becomes a quantitative high-entropy foreground criterion. For k subexponential in m, D^{(k-1)/2}=1+o(1); if only finitely many harmonics are tested, growing k entails no other k-dependent error. The theorem permits arbitrary correlated nonnegative displacement masks and arbitrary bounded functions of the full displacement record, not only one-pair relative phases. The full phase requirement in (1) (including even harmonics) is essential for Haar; knowing only one harmonic or only odd harmonics cannot be substituted. A foreground satisfying (3) need not have the signed sum small in the physical normalization, only small relative to its own positive mass. In particular this lemma does not calculate the original BGS pair correction or assert that every high-order detector satisfies (3).
