# Working companion: complex independent microscopic ratio sources and full character variance

**Scope and status.** This is an unnumbered companion to the frozen finite-hole character proof (source SHA256 54de9f0994e6e7cb80a235a29b986c2ddea34d6004a14ae94cef341955c8a293). Positivity and the inverse of the sea Toeplitz matrix are unnecessary for its coefficient estimates. The new proof handles singular sea matrices, independent complex numerator/denominator data, arbitrarily many exterior holes in a general analytic symbol, and simultaneous analytic source derivatives. Neither a Haar norm nor an analytic bound in Haar norm is an estimate on the actual literal BGS unitary. No native signed residual estimate is asserted.

## 1. Uniform minors without positivity or invertibility

Let N>=1, S={0,...,N−1}, and let an analytic Laurent symbol on an annulus containing the unit circle have coefficients
\[
  \widehat\phi(r)=\delta_{r0}+E_r,\qquad
  |E_r|\le {C\over N}e^{-\eta |r|/N},\quad C\ge0,\ \eta>0.
\tag{1}
\]
No Hermiticity, positivity or normalization of phi is assumed. Write
\[
 D_M=\det[\widehat\phi(m_i-s_j)]_{i,j=1}^N
\]
for each sorted N-set M of integers. Put l=|M\setminus S|, and d_m=dist(m,S) for each exterior exponent m. Then, with 0^0=1,
\[
 |D_M|\le \sqrt 2\,e^{2eC^2}
 \left({\sqrt 2 C\sqrt l\over N}\right)^l
 \exp\left[-{\eta\over N}\sum_{m\in M\setminus S}d_m\right].
\tag{2}
\]

**Proof.** Unsort the rows so that each unchanged sea exponent retains its own row position; assign the l exterior rows arbitrarily to the l missing sea positions. The determinant differs from D_M only by a sign. An unchanged row i is e_i^T+E^{(i)}. Expand multilinearly over the choice J of unchanged rows in which E^{(i)} rather than e_i^T is used. If j=|J|, the remaining identity rows fix their columns, leaving an (l+j)-square minor, regardless of which exterior row is assigned where. Its l exterior rows have every entry bounded by C N^-1 exp(-eta d_m/N), the j other rows by C N^-1. Hadamard gives an absolute bound
\[
 (C/N)^{l+j}(l+j)^{(l+j)/2}e^{-\eta\sum d_m/N}.
\]
This also holds for the empty matrix, with determinant 1. Sum over the at most N^j/j! choices. By the binary entropy inequality,
\((l+j)^{(l+j)/2}\le 2^{(l+j)/2}l^{l/2}j^{j/2}\),
including l=0 or j=0. The elementary logarithmic integral for j! gives j^{j/2}<=e^{j/2} sqrt(j!). Thus the remaining sum, extended over all j>=0, is at most
\[
 \sum_{j\ge0}{(\sqrt{2e}C)^j\over\sqrt{j!}}
 \le \left(\sum_{j\ge0}2^{-j}\right)^{1/2}
      \left(\sum_{j\ge0}{(4eC^2)^j\over j!}\right)^{1/2}
 =\sqrt2 e^{2eC^2}.
\]
This proves (2). In particular even the full sea determinant is uniformly bounded; no inverse is used.

## 2. A full, non-rational, all-depth Haar estimate

Let U be any N-dimensional unitary and define the common-origin product directly by
\[
 Z_\phi(U)=\int_{|z|=1}\prod_{\alpha=1}^N\phi(z\lambda_\alpha(U))\,dz.
\]
The same multiply-by-Vandermonde and row expansion as in the frozen source gives
\[
 Z_\phi(U)=
 \sum_{\substack{M,\ |M|=N\\\sum M=\sum S}} D_M\chi_M(U).
\tag{3}
\]
For fixed N, (2) ensures uniform absolute convergence on U(N), since Weyl dimensions grow only polynomially in all exterior exponents. The equality extends to repeated eigenvalues by continuity. Root factors dz are normalized, and chi_M is the increasing-exponent unitary alternant quotient. For Haar U the expectation equals D_S; the centered complex second moment equals the sum of |D_M|^2 over the other balanced M, by orthogonality (the characters may be complex).

A nontrivial balanced M necessarily has both at least one exterior exponent above S and at least one below S: a set of l new exponents all above (all below) S would have strictly larger (smaller) sum than the l removed exponents. Hence l>=2. Suppose r upper and s lower exponents, r+s=l. Fix the l missing positions (at most N^l/l! choices), the other r−1 upper distances and all s lower distances. The largest upper distance is uniquely determined by the neutrality equation. Dropping its squared exponential weight only increases the sum; allowing arbitrary remaining distinct positive integer distances on each shore also only increases it. Therefore
\[
 \sum_{\substack{M\ {\rm balanced},\ |M\setminus S|=l}}
 e^{-2\eta\sum d_m/N}
 \le {N^l\over l!}\left({N\over2\eta}\right)^{l-1}
      {2^{l-1}\over(l-1)!}.
\tag{4}
\]
Indeed each sorted list of k distinct distances has exponential sum at most the k-th power of the geometric sum divided by k!, the geometric sum is 1/(exp(2 eta/N)−1)<=N/(2 eta), and the sum over r=1,...,l−1 of 1/[(r−1)!(l−r)!] is (2^(l−1)−1)/(l−1)!. This does not rely on a finite excitation cap.

Combining (2)^2 and (4), using l^l/l!<=e^l, summing over l>=2, and putting q=2e C^2/eta, gives the explicit bound
\[
 \boxed{\ 
 \mathbb E_{\rm Haar}|Z_\phi(U)-\mathbb E_{\rm Haar}Z_\phi(U)|^2
 \le {2\eta\over N} e^{4eC^2} q(e^q-1).
 \ }\tag{5}
\]
In particular it is O_eta(C^4/N) for C bounded and small; it is N^-1 times a constant exp(O_eta(C^2)) for general C>=1. The finite-hole support was not used here; (5) holds for every symbol satisfying (1). For a sequence with varying C_N and fixed eta>0, C_N^2=o(log N) is sufficient for the right side to be N^(-1+o(1)) (or smaller). This is variance of the common-origin average under the auxiliary Haar law, not variance over origin of a native map.

## 3. Independent complex microscopic ratio families, growing number of probes, derivatives

Let there be p_+ and p_- one-shore factors of the independent forms
\[
 \phi(t)=
 \prod_{j=1}^{p_+}{1-\beta_j^+ t\over1-\alpha_j^+t}
 \prod_{j=1}^{p_-}{1-\beta_j^- t^{-1}\over1-\alpha_j^- t^{-1}},
 \quad
 \alpha_j^\pm=e^{-a_j^\pm/N},\quad
 \beta_j^\pm=e^{-c_j^\pm/N}.
\]
Assume all parameters have modulus at most M, and Re a_j^\pm>=delta>0. The numerator parameters need not have positive real part, be paired, or be conjugate. All probe shifts can be absorbed as imaginary parameter translations. Pole multiplicity or exact numerator zero is allowed as long as the denominator slack remains. Fix eta=delta/2. For each factor the only nonidentity coefficient entries are on its own strict shore:
\[
 E_{\pm r}=(\alpha-\beta)\alpha^{r-1},\quad r>=1,
 \qquad |\alpha-\beta|\le {e^M\over N}|a-c|.
\]
For the last inequality integrate exponential along the straight segment of a and c. In the weighted Fourier norms \(\|x\|_{1,\eta}=\sum_r|x_r|e^{\eta |r|/N}\) and \(\|x\|_{\infty,\eta}=\sup_r |x_r|e^{\eta |r|/N}\), the corresponding error e_j has bounds
\[
 \|e_j\|_{1,\eta}\le {B\over\delta-\eta}|a_j-c_j|,
 \qquad
 \|e_j\|_{\infty,\eta}\le {B\over N}|a_j-c_j|,\quad B=e^{2M}.
\]
These follow since |alpha|^(r−1)<=exp(M)exp(-delta r/N) and the geometric sum is at most N/(delta−eta). Submultiplicativity of the weights implies the ordinary weighted l^1 convolution bound and the weighted l^infinity−l^1 bound. For S_*=sum_j |a_j-c_j| over both shores, telescope the product of delta_0+e_j into a sum of single e_j times preceding factors. Hence
\[
 \|\widehat\phi-\delta_0\|_{\infty,\eta}
 \le {B S_*\over N}\exp\big[B S_* /(\delta-\eta)\big].
\tag{6}
\]
Thus (1) holds with C=B S_* exp(B S_* /(delta−eta)). The rational function is bounded at 0 and infinity (a numerator factor has the same degree as its denominator), so the prior partial-fraction argument applies verbatim: strictly upper/lower Fourier tails span spaces of dimensions at most p_+,p_− respectively, with repeated poles handled by powers of the coefficient index. Consequently nonzero coefficient depths satisfy l<=p_++p_− and r<=p_+, s<=p_−, even for complex independent sources. Positive-definiteness of the sea is irrelevant.

For fixed p and compact complex parameter sets with the denominator slack, (5) has uniform O(1/N) variance. More strongly the same holds when the number of sources grows but S_* is bounded. If S_*=o(log log N), C^2=o(log N), so the variance is at most N^(-1+o(1)); in particular this holds for p_++p_−=o(log log N) under the fixed compactness assumption. These sufficient growing-source estimates are not claimed optimal.

For any fixed finite-dimensional complex source polydisc with its closure in that slack region, the map phi, its common-origin product, and its Haar centered expectation are holomorphic in the sources. Integration over compact circles and compact U(N) is justified at each finite N by uniform absence of denominator zeros. For a multi-index nu in the sources and radii R_i>0 of a closed polydisc centered at z_0, the Cauchy formula and Minkowski inequality give
\[
 \left\|\partial_z^\nu (Z_\phi-\mathbb E_{\rm Haar}Z_\phi)(z_0)
 \right\|_{L^2({\rm Haar})}
 \le \nu!\,\prod_i R_i^{-\nu_i}
 \sup_{z\in\partial_{\rm distinguished}\mathrm{disc}}
 \left\|Z_\phi(z)-\mathbb E_{\rm Haar}Z_\phi(z)\right\|_2.
\tag{7}
\]
This is O(N^-1/2) for each fixed source derivative under the compact slack assumptions. The same Cauchy bound applies individually to each coefficient (2); near repeated poles all arguments are uniform without separate residue estimates. Bounded holomorphic scalar normalizations can be included throughout. Formula (7) remains a Haar norm assertion and does not confer analytic normal-family bounds at the deterministic native sequence.

**Native limitation.** This companion extends the analytic observable family and proves its full complex character norm bound without positivity, but the norm is averaged over Haar U. In particular at the fixed literal unitary the one-ratio two-hole character block from the frozen source has the same unknown signed secant residual. Cauchy estimates do not convert the Haar norm into a prescribed deterministic pointwise bound or identify a native phase average. No additional J2 reduction or result is numbered.

**Attribution.** The alternant/Toeplitz expansion and character orthogonality are the classical framework already credited in the frozen source (Bump–Diaconis, JCTA 97 (2002), DOI 10.1006/jcta.2001.3214, and García-García–Tierz, JCTA 172 (2020), DOI 10.1016/j.jcta.2019.105201). The elementary row expansion, uniform counting, and complex family estimate are given self-contained here. No historical priority claim is made.
