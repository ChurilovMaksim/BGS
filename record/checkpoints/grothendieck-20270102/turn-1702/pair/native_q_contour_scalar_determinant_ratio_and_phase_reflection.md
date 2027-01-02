# Near-common q contour: microscopic determinant-ratio transfer and reflected band Ward

**Native scope.** The literal zero-character W6 scalar categorical mark $g_z$ with phases $z_i=e^{iq_i/\sqrt{m_0}}$, a fixed proportional reference clock $m_0\asymp N$ and bounded real q (as N varies, the number of categories may grow; $\max_i|q_i|$ is fixed). The actual finite band comparison of 109ff3a6 and microscopic damping equivalence of c3d1e08e apply. This source gives a phase-specific reflected *microscopic determinant-ratio* relation in common-origin probability. It neither evaluates those ratios nor the all-ones signed trace covariance; the unitary q-perturbed spectral law remains unknown.

## 1. Literal marked determinant germ and logarithmic ratio comparison

Normalize the common mark phase out (equivalently q1=0). Denote by $g$ the resulting fixed scalar categorical symbol at each N. Its real-slice modulus is at most one, and its difference from constant 1 in every required fixed weighted Fourier norm is $t_N=O(N^{-1/2}\log^C N)=o(1)$. Write
$$P_m(g)=\sum_{F^m x=x}\beta_m(x)\prod_{t=0}^{m-1}g(F^t x),\quad T_g=M_gE_N,\quad B_g=B_N(g)$$
where B_g is the conditioned N-dimensional annular band of T_g. Keep this same g for all clocks m in the determinant. Define the actual literal marked determinant germ by
$$\mathcal D_g(z)=\exp\left[-\sum_{m\ge1}\frac{z^m}{m}P_m(g)\right]$$
on the small disk where the series converges. It is not asserted to be the finite matrix characteristic polynomial (for general scalar marks it is only this marked primitive/Fredholm germ).

We first verify a radius $e^{-s_*/N}$ of absolute convergence and the needed comparison on microscopic ratios. The proof of the small quotient-Wiener ratio e237bacb gives for all integer m the explicit extension
$$\|D_m-1\|_{A(G_m)}\le C(m/N^2+.22^m)e^{Cm/N^2}.$$
This follows directly from its exponential power-series formula, without needing m≤BN (that restriction was used to state its proportional conclusion). The actual bounded-label chronological proof of TRACE1521 §3 (with the near-constant scalar mark whose moments are uniformly bounded, real modulus≤1) gives complete character-marked trace cap $CN e^{Cm/N}$ for every finite m, by the explicit Gronwall (5), fixed inner decay and a nuclear step. Its constants do not grow with m; the proportional version only absorbs the final exponential. Each character uses its own actual bounded-digit chronology as there. Expand the small quotient-Wiener ratio, and remove the single contracting vertical determinant by the absolute half-density pressure estimate. This gives
$$|P_m(g)-\operatorname{Tr}T_g^m|\le C(m/N+N .22^m)e^{Cm/N}+Ce^{-cm}\qquad(m\ge1).$$
For m≤2 log N, instead use the direct pointwise ratio error times the actual raw half-density root mass $Ce^{(H/2+\eta)m}$, where $H=\log\lambda=1.762\ldots$ and fixed η tiny. The m/N² term is then o(1) (since H+2η<2), while $.22^m e^{(H/2+\eta)m}$ decays. Thus for every m, combining the two ranges,
$$|P_m(g)-\operatorname{Tr}T_g^m|\le C(1+m/N)e^{Cm/N}.\tag{1}$$
In particular the defining germ converges at $|z|\le e^{-s_*/N}$ for sufficiently large fixed s_*: T_g has band norm $1+O(h^2+h t_N)$, inner spectral disk radius <1/2 with uniform resolvent and nuclear step, and (1) controls the remaining coefficients. No global continuation of the marked germ outside that disk is asserted.

For short m≤c_0 log N with small fixed c0, the actual unmarked trace and the scalar graph trace have the direct raw cap $Ce^{(H/2+\eta)m}$, while $B_g$ differs from U_N by O(t_N+h²), hence the finite trace telescope bounds $|\operatorname{Tr}B_g^m|\le Ce^{(H/2+\eta)m}+CNmt_N e^{Cmt_N}$. For longer m the inner band contribution to $\operatorname{Tr}T_g^m-\operatorname{Tr}B_g^m$ is $O(N2^{-m})$ by the actual inner contour and one nuclear step.

Let $z_j=e^{-s_j/N+i(\Theta+\alpha_j/N)}$, j=1,2, with fixed bounded shifts, $s_j>s_*$, one uniform Θ. The canonical analytic logarithm of the ratio in its defining germ is compared to the same analytic branch of $\det(I-z_j B_g)$ by
$$\log\frac{\mathcal D_g(z_1)}{\mathcal D_g(z_2)}
-\log\frac{\det(I-z_1B_g)}{\det(I-z_2B_g)}
=-\sum_{m\ge1}\frac{z_1^m-z_2^m}{m}
   [P_m(g)-\operatorname{Tr}B_g^m].$$
The Fourier multiplier satisfies $|(z_1^m-z_2^m)/m|\le C N^{-1}e^{-s_{\min}m/N}$. Common-origin orthogonality therefore bounds the mean square of the displayed difference by
$$C N^{-2}\sum_{m\ge1}e^{-2s_{\min}m/N}|P_m(g)-\operatorname{Tr}B_g^m|^2=o(1).\tag{2}$$
Indeed (1) costs O(1/N); the long-m inner trace costs O($2^{-2c_0\log N}$); the short-m direct bound costs O($t_N^2(\log N)^3+N^{-2+2(H/2+\eta)c_0}\log N$)=o(1). This is a true common-origin log-ratio transfer, not a pointwise trace telescope at Heisenberg times. It applies to any fixed finite list of such ratios. For ratios with numerator and denominator shifts chosen to be close in the standard microscopic manner, no further loss occurs.

## 2. Microscopic eigenmatching implies ratio matching away from radial poles

Use c3d1e08e: the actual conditioned band B_g has eigenvalues λ_j with a permutation matching to the genuinely unitary weak phase perturbation $U_N^{(q)}$, after scalar radial shift $b_q=N q^T K_N q/(2m_0)+o(1)$:
$$\sum_j|e^{b_q/N}\lambda_j-e^{i\theta_j^{(q)}}|^2=o(N^{-1}).\tag{3}$$
Since q is bounded, both the maximum radial excursion of $\widetilde B_g=e^{b_q/N}B_g$ and its inverse from the unit circle are $O(1/N)$: use its comparison to $e^{-B^{(q)}/N}U_N^{(q)}+o(1/N)$ with bounded Hermitian $B^{(q)}$. The matching (3) also gives the maximum paired squared Euclidean displacement $o(1/N)$.

For fixed shifts $z_1,z_2$ with radii $e^{-s_j/N}$, $s_j>C_q$ sufficiently large, consider the logarithmic ratio as a sum over eigenvalues. Along the straight segment from each matched unit complex value to its normalized band eigenvalue, the radial modulus stays ≤$1+C_q/N$ (and at least $1/2$). For any v on such a segment,
$$\left|\partial_v[\log(1-z_1v)-\log(1-z_2v)]\right|
=\frac{|z_2-z_1|}{|1-z_1 v||1-z_2 v|}.$$
Uniform origin integration bounds this by O(1) in L¹: the numerator is O(1/N), and Cauchy–Schwarz with $\int |1-r e^{i\Theta}|^{-2}d\Theta/(2\pi)=(1-r^2)^{-1}=O(N)$ for each relevant radius gives the result. Hence the expected absolute log-ratio difference between $\widetilde B_g$ and $U_N^{(q)}$ is at most $C\sum_j|e^{b_q/N}\lambda_j-e^{i\theta_j^{(q)}}|=o(1)$ by (3). There is no local count UI premise and no nonnormal determinant perturbation bound hidden here.

Apply this on the inner ratios after choosing s_j large enough also that $e^{b_q/N}z_j$ lies in the disk of §1. Equation (2) then yields
$$\log\frac{\mathcal D_g(e^{b_q/N}z_1)}{\mathcal D_g(e^{b_q/N}z_2)}
-\log\frac{\det(I-z_1 U_N^{(q)})}{\det(I-z_2 U_N^{(q)})}\longrightarrow0$$
in common-origin probability. This is a genuine normalized q **determinant-ratio transfer**, not a normalized signed trace evaluation.

## 3. Reflected outer band Ward (without asserting outer germ continuation)

For each unitary $U_N^{(q)}$ the exact determinant reflection is
$$\frac{\det(I-z_1 U_N^{(q)})}{\det(I-z_2 U_N^{(q)})}
=(z_1/z_2)^N\,\overline{\frac{\det(I-\bar z_1^{-1} U_N^{(q)})}{\det(I-\bar z_2^{-1} U_N^{(q)})}}.$$
The comparison of §2 works also on the corresponding outer offsets, in multiplicative ratio form. Indeed the straight matched segments have modulus at least $1-(C_q+o(1))/N$: the two endpoint radial bounds hold and the possible extra decrease along the segment is at most a constant times their squared Euclidean difference, uniformly o(1/N) by (3). Thus $|\bar z_j^{-1}v|\ge1+c/N$ for the chosen s_j>C_q, and the same L¹ integral formula uses $(r^2-1)^{-1}=O(N)$ when r>1. Define the log of the ratio comparison along these pole-free segments; its expected absolute difference is o(1), so the multiplicative comparison tends to one in probability. No global logarithm branch outside the circle is needed.

Combining, the actual literal **inner** marked ratio above, divided by
$$(z_1/z_2)^N\,\overline{\frac{\det(I-\bar z_1^{-1}\widetilde B_g)}{\det(I-\bar z_2^{-1}\widetilde B_g)}},$$
converges in probability to 1. This is the phase-specific microscopic reflected band Ward. It does not assert analytic continuation of the literal marked germ to the outer offsets. A bounded continuous test of the log ratios (or other bounded ratio tests after the stated comparisons) can be transferred to the actual unitary weak q-perturbed family. Its law remains unevaluated. In particular neither this reflection nor the actual positive Gaussian occupation covariance fixes the canonical scalar $P_m(1)$, and no signed form-factor or original Sine₂ closure follows.
