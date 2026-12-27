# Bandwidth-independent conditional spectral inversion from approximate bispectra

**Stable claim:** BGS-TRACE-1165.

**Scope.** Independently audited at stated mathematical scope; not a new claim of the literal canonical limit.

## 1. A cardinality-independent approximate character lemma

Let \(G\) be any finite abelian group, written additively, with normalized counting measure. Let \(r:G\to\mathbb S^1\) and
\[
 \Delta^2=\mathbf E_{a,b\in G}|r(a)r(b)-r(a+b)|^2.
\]
Then there is a character \(\chi:G\to\mathbb S^1\) such that
\[
 \boxed{\|r-\chi\|_{L^2(G)}\le\Delta.}                 \tag{1}
\]
Indeed by expanding the square and using \(|r|=1\),
\(\operatorname{Re}\mathbf E_{a,b}r(a)r(b)\overline{r(a+b)}=1-\Delta^2/2\).
With \(\widehat r(\chi)=\mathbf E_a r(a)\overline{\chi(a)}\), exact Fourier expansion and orthogonality give
\[
 \mathbf E_{a,b}r(a)r(b)\overline{r(a+b)}
   =\sum_{\chi\in\widehat G}|\widehat r(\chi)|^2\widehat r(\chi).
\]
The weights sum to one by Parseval. Thus some \(\chi\) has \(\operatorname{Re}\widehat r(\chi)\ge1-\Delta^2/2\), which is exactly (1).

If the multiplicativity defect is bounded in supremum by \(\delta<\sqrt2\), the same selected character satisfies the stronger bound
\[
 \boxed{\sup_{a\in G}|r(a)-\chi(a)|
    \le \frac{\delta}{1-\delta^2/2}.}                  \tag{2}
\]
For each a, multiply \(r(a+b)-r(a)r(b)\) by \(\overline{\chi(b)}\) and average b. The left side becomes \((\chi(a)-r(a))\widehat r(\chi)\) whose modulus is at most \(\delta\). Since \(|\widehat r(\chi)|\ge1-\delta^2/2\), (2) follows. Neither conclusion loses a factor of \(|G|\).

## 2. Truncated integer phases: no bandwidth-length accumulation

Suppose \(L\ge1\) is an integer, \(r_m\in\mathbb S^1\) for \(|m|\le L\), \(r_0=1\), \(r_{-m}=\overline{r_m}\), and
\[
 |r_a r_b-r_{a+b}|\le\delta
 \qquad\text{whenever } |a|,|b|,|a+b|\le L.
\]
For \(\delta<1/\sqrt2\) there is a real \(\theta\) with
\[
 \boxed{\max_{|m|\le L}|r_m-e^{im\theta}|
                   \le\frac{2\delta}{1-2\delta^2}.}    \tag{3}
\]
Choose \(\theta_0\) such that \(r_L=e^{iL\theta_0}\). Removing this linear phase replaces the sequence by one with \(r_L=1\) and leaves the defect unchanged. Consider its restriction to residues \(0,\ldots,L-1\) on \(\mathbb Z/L\mathbb Z\) (L=1 trivial). For residue sums \(a+b<L\) the defect is at most \(\delta\). If \(a+b\ge L\), set \(c=a+b-L\). The original triangle estimates give \(|r(a)r(L-a)-1|\le\delta\) and \(|r(c)r(L-a)-r(b)|\le\delta\), since \(c+(L-a)=b\). Thus \(|r(a)r(b)-r(c)|\le2\delta\). This proves a uniform cyclic defect bound \(2\delta\), so (2) gives approximation by a cyclic character \(m\mapsto e^{2\pi ikm/L}\) with error at most \(2\delta/(1-2\delta^2)\) on \(0\le m<L\). It also holds at \(m=L\) because both values are one, and at negative indices by conjugation. Restore the initial phase \(\theta=\theta_0+2\pi k/L\). This is uniform as L grows, even through or past Heisenberg-scale bandwidths, not an \(O(L\delta)\) recursive estimate.

## 3. Quantitative recovery of spectral moments from pair and triple data

For probability measures \(\mu,\nu\) on the unit-normalized angular circle, write
\[
 z_m=\int e^{2\pi imx}\,d\mu(x),\qquad z'_m=\int e^{2\pi imx}\,d\nu(x),
 \qquad B(a,b)=z_a z_b\overline{z_{a+b}}
\]
and \(B'\) similarly. These are normalized Fourier coefficients of the full second and oriented third difference measures.

Suppose for all \(|m|\le L\) both moment moduli are at least \(\mu_*>0\), their squared moduli differ by at most \(\epsilon_2\), and \(|B(a,b)-B'(a,b)|\le\epsilon_3\) throughout the valid triangle \(|a|,|b|,|a+b|\le L\). Define
\(r_m=(z'_m/|z'_m|)\overline{(z_m/|z_m|)}\).
Then \(r_m\) has the conjugation/normalization symmetries of §2, and
\[
 |r_a r_b-r_{a+b}|
 =|B'(a,b)/|B'|-B(a,b)/|B||
 \le 2\epsilon_3/\mu_*^3=:\delta .
\]
The normalized-direction inequality follows by adding and subtracting \(B'/|B|\), using \(\big||B'|-|B|\big|\le|B'-B|\) (and using the minimum modulus in the denominator). The pair error gives \(\big||z'_m|-|z_m|\big|\le\epsilon_2/(2\mu_*)\). Since \(|z_m|\le1\), (3) now proves, whenever \(\delta<1/\sqrt2\), the quantitative recovery
\[
 \boxed{\max_{|m|\le L}|z'_m-e^{im\theta}z_m|
 \le E:=\frac{\epsilon_2}{2\mu_*}
                +\frac{2\delta}{1-2\delta^2}.}          \tag{4}
\]
When data include the bispectrum slice \(b=0\), the pair error may be bounded by the bispectrum error because \(B(a,0)=|z_a|^2\). There is no growth loss in L in (4), only the necessary inverse conditioning in the nonzero moment lower bound. This is a quantitative converse to pair-plus-phase compatibility, not inversion from pair data alone; pair homometry counterexamples explicitly preclude that.

For data on a finite cyclic group \(G=\mathbb Z/T\mathbb Z\) instead, use raw or normalized spectral traces supported on a T-clock lattice (after a separate common phase normalization for each spectrum). Suppose their normalized pair-modulus Fourier difference has \(L^2(G)\) norm \(\epsilon_2\), their normalized bispectrum difference has \(L^2(G^2)\) norm \(\epsilon_3\), and the same modulus lower bound holds for every clock. Applying the mean-square direction estimate and (1) directly gives
\[
 \|z'-\chi z\|_{L^2(G)}
   \le \epsilon_2/(2\mu_*)+2\epsilon_3/\mu_*^3          \tag{5}
\]
with no smallness requirement (if the right side is large this is only a trivial bound). Uniform bounds instead permit (2) with defect \(2\epsilon_3/\mu_*^3\), smaller than the wrap-based loss in (4).

For two lists of nonnegative integer multiplicities on the same T-clock lattice of total N, denote their raw traces by \(p_m=N z_m\) and \(p'_m=N z'_m\), and assume raw modulus lower bound \(m_*>0\). Let \(E_2,E_3\) be the raw squared-modulus and raw bispectrum error norms in the same normalized counting conventions. The same derivation, now \(|p_m|\le N\), proves
\[
 \|p'-\chi p\|_{L^2(G)}\le E_2/(2m_*)+2N E_3/m_*^3 .
\]
By discrete Parseval this norm is the ordinary \(\ell^2\) norm of the difference between the corresponding integer multiplicity lists after the cyclic rotation supplied by \(\chi\). In particular if the right side is strictly below \(\sqrt2\), the lists agree exactly, since a nonzero integer vector of total zero has squared norm at least two. This gives a concrete stable-inversion statement for the arithmetic spectra with \(|p_m|\ge1\). It uses actual pair/triple Fourier data, not abstract noisy eigenvalue labels.

## 4. From recovered low moments to a circle transport estimate

Rotate \(\mu\) by the angle \(\theta/(2\pi)\) in (4), so the recovered moments differ by at most E through L; call the rotated probability \(\widetilde\mu\). In the unit-normalized circle metric,
\[
 W_1(\widetilde\mu,\nu)\le C(L^{-1}+E) .
 \tag{6}
\]
Here is an elementary proof, for \(L\ge2\). Choose \(K=\lfloor L/2\rfloor+1\) and use the positive normalized Jackson trigonometric kernel \(J_K=F_K^2/\int F_K^2\), where \(F_K(x)=K^{-1}|\sum_{j=0}^{K-1}e^{2\pi ijx}|^2\). Its degree \(2(K-1)\le L\), \(\widehat J_K(0)=1\), and all Fourier coefficients have modulus at most one by positivity and normalization. The geometric-sum sine formula gives \(F_K(x)\le C\min(K,(K\,d(x,0)^2)^{-1})\), and \(\int F_K^2=(2K^2+1)/(3K)\). Thus \(J_K(x)\le C\min(K,(K^3 d(x,0)^4)^{-1})\); integrating \(d(x,0)J_K(x)\) over \(d\le1/K\) and \(d>1/K\) gives \(O(1/K)\). For any real 1-Lipschitz circle test f the convolution \(f*J_K\) approximates f uniformly by \(O(1/K)\).

The absolute sum of the nonzero Fourier coefficients of such an f is bounded universally, independent of f: its a.e. derivative has \(L^2\) norm at most one, so Parseval and Cauchy--Schwarz yield
\[
 \sum_{m\ne0}|\widehat f(m)|
 \le\left(\sum_{m\ne0}m^{-2}\right)^{1/2}
     \left(\sum_{m\ne0}m^2|\widehat f(m)|^2\right)^{1/2}
 \le 1/(2\sqrt3).
\]
The constant coefficient cancels between the two probabilities. Therefore integration of \(f*J_K\) against \(\widetilde\mu-\nu\) costs at most \(E/(2\sqrt3)\); the uniform approximation errors cost \(O(1/K)\). Taking the 1-Lipschitz dual supremum for Wasserstein-1 proves (6). For L=1 the circle's finite diameter provides the same bound with an enlarged absolute C.

For N-point empirical measures with equal label weights, an optimal discrete transport plan can be chosen to be a permutation of labels, since the feasible plans correspond to doubly stochastic matrices and a linear objective has a permutation minimizer. Thus on the unfolded circle of length N, (6) gives an average matched distance at most \(C(N/L+N E)\). In particular the displayed upper bound tends to zero if one controls a growing bandwidth \(L/N\to\infty\) and moment error \(E=o(1/N)\). These conditions are sufficient for this bound to tend to zero, not necessary for the actual displacement. The estimate by itself does not transfer factorial local pair moments without crowding/uniform-integrability information.

## 5. Actual arithmetic applicability and literal-native barrier

The exact modular Weyl fixed-vector identity gives raw \(|p_m|\ge1\) at every finite clock for linear arithmetic cat quantizations. This supplies the uniform raw lower bound used above; the earlier split/inert homometry examples show that pair Fourier data alone cannot recover spectrum, while exact and approximate bispectral data have the stated inversion properties.

For the original literal fixed map, exact all-clock **nonvanishing** of \(p_{m,N}\) is already proved in FM-010 (*Exact nonvanishing and scalar-return rigidity at the frozen coupling*) using algebraic-time coefficient separation and the nonzero bare trace. Thus exact third correlation inversion applies at each fixed N also to the nonlinear map. But FM-010 gives no useful quantitative lower bound on \(\min_{|m|\le L}|p_{m,N}|\), and in particular none uniform in N at \(L\asymp N\) or higher. Fixed-clock native phase support can approach zero trace at some dimensions; exact nonzero cannot be substituted for a lower conditioning bound. Likewise no uniform small bispectrum defect comparing the literal map with an arithmetic model has been demonstrated. This stability theorem cannot infer the native Heisenberg limit by dividing through uncontrolled small moment moduli.

Attribution: classical compact-group bispectral completeness is represented by R. Kakarala, *The bispectrum as a source of phase-sensitive invariants for Fourier descriptors: a group-theoretic approach*, arXiv:0902.0196, https://arxiv.org/abs/0902.0196. The Fourier approximate-character proof, wrap-to-cyclic argument, and spectral transport estimate above are given self-contained for this application, without asserting general priority in stability theory.
