# Actual soft induced occupation coefficients at the natural reduced square-root scale

**Native scope.** Use the literal physical U_N, actual AW of one moving smooth ball at the explicit audited shrinking radius, and the exact soft Schur return of 08984e0f. This establishes a genuine signed occupation coefficient bound below the earlier logarithmic absolute contour cap, using quantum time-average concentration in addition to the actual complex overlap-hole contraction. It does not evaluate the coefficients, their same-origin Fourier sum, or Sine₂.

## 1. The actual soft return and physical complex occupation symbol

Take the same type of moving heat-majority bump g as in 6a97ed5f, in a single ball centered arbitrarily: it is 1 up to the deep error on a fixed inner core, is 1/2+o(1) on an intermediate buffered annulus of width comparable to the radius (use an exact raw half plateau before filtering), and decays to the deep exterior value beyond its support. Let $C=AW_N(g)$, a genuine positive contraction, and $a=\operatorname{Tr}(C)/N\asymp\delta_N^2$, $r=Na\to\infty$. The exact identity $\operatorname{Tr}AW(g)/N$ equals the discrete uniform symbol mean, which approximates the area at this smooth shrinking scale. The positive transition operator $B=C(I-C)$ has mean $\bar b=\operatorname{Tr}B/N\asymp a$: the ordinary AW product law gives $B=AW(g(1-g))+O(h\log^D N)$, and the half-annular plateau supplies a ball of area comparable to δ² on which g(1−g) is bounded below. Upper bound $\bar b\le a$ is exact.

Put $K_w=[I+(w-1)C]U_N$ for |w|≤1. This is precisely $AW(g_w)U_N$ for $g_w=1-g+w g$. It is a contraction and the pointwise exact loss is
$$1-|g_w(x)|^2=(1-|w|^2)g(x)+|1-w|^2 g(x)(1-g(x)).\tag{1}$$
Choose a heat-majority cutoff χ inside the buffered half-annular region. On it both g and g(1−g) are bounded below. On the exterior the cutoff is at most E_N. Thus for $p=c_0[(1-|w|^2)+|1-w|^2]\le1$ with fixed small c0,
$$1-|g_w|^2\ge p\chi-O(p E_N).$$
The generalized two-sided complex cutoff comparison in 6a97ed5f §1 applies here directly on the **physical** AW guide, not the W6 outer transfer. The ordinary AW comparison error in its inequality (2) is O(h polylog) per date and the additive deep exterior error divided by p is merely O(E_N), uniformly even p→0. The associated hard comparator $AW(1-\chi)AW(g_w)U_N$ differs from the direct deep-hole physical guide by O(h polylog) per date; the actual direct damped FUP of f0f0c22a gives hard block norm <1/4 after J=O(log N) steps uniformly for all complex w. Hence for p>0 its two-sided loss telescope gives
$$\|K_w^J\|\le1-c[(1-|w|^2)+|1-w|^2].$$
The p=0 case is the unitary trivial cap. In particular at w=0 it proves spectral radius of $(I-C)U_N$ below 1 as required by the soft Schur return. For proportional m, the incomplete final block is a contraction; for |w|≤1,
$$|\operatorname{Tr}K_w^m|\le C N\exp[-c m((1-|w|^2)+|1-w|^2)/J].\tag{2}$$
This uses the actual finite matrix directly; no vertical return or W6 ratio error needs to be absorbed.

## 2. Relative quantum time-average concentration for the transition observable

Choose L=⌊c_1 log N⌋ with c_1 fixed sufficiently small for ordinary fixed-order Egorov at this length (using the uniform finite-derivative growth $e^{Ct}$ of the fixed smooth map). Write
$$B_L^U=L^{-1}\sum_{t=0}^{L-1}U_N^t B U_N^{-t}.$$
The actual symbol b=g(1−g) has uniformly bounded sup and $L^2(dx)$ norm squared O(a); its fixed Hölder and derivative norms are polylog. The normalized Hilbert-Schmidt approximation $B=AW(b)+O(h\log^D N)$ and actual logarithmic Egorov product estimates transfer the classical variance bound to B_L^U with error $O(N^{-\nu}\log^D N)$ for some fixed ν>0 after choosing c1 small. Explicitly, variance of the L-date area average is at most $C a(\log\log N)/L$ plus negligible polynomial-log small errors: split the exponentially mixing correlation sum at a sufficiently large multiple of loglog N, use the $L^2$ norm bound O(a) for short lags and the fixed Hölder exponential-decay correlation estimate for longer lags. The latter follows from the same fixed mixing symbolic pressure/Gibbs input of weighted_periodic_equidistribution.md. Choose the cutoff to absorb all fixed polylog costs and a^-1. Egorov derivative costs $e^{C L}\log^D N$ are beaten by the fixed h power, and ordinary normalized trace/HS alias errors have the same polynomial margin. The exact trace mean differs from the area mean by O(h polylog). Thus uniformly in the chosen moving center,
$$\sigma_B^2:=a^{-2}\|B_L^U-\bar b I\|_{2,N}^2\le (\log N)^{-1+o(1)}.\tag{3}$$
The same argument for C itself supplies the stronger relative condition $\sigma_C^2/a\to0$ of 08984e0f (and L/r→0), since a and its reciprocal are powers of the explicit iterated logarithm, while L~log N. No QUE pointwise on eigenvectors is used.

## 3. Near-unit phase trace cap via time-average damping and singular log-majorization

For |θ| sufficiently small, the normal positive-functional-calculus factor $D=(1-C)+e^{i\theta}C$ is invertible. Write
$$D=e^{-H_\theta}e^{i\Phi_\theta},\quad
H_\theta=-\frac12\log(I-|1-e^{i\theta}|^2 B),\qquad V_\theta=e^{i\Phi_\theta}U_N.$$
Here Hθ is positive, $c\theta^2 B\le H_\theta\le C\theta^2 B$, $\|H_\theta\|\le C\theta^2$, and the unitary Vθ differs from U_N by O(|θ|) in norm. These are exact scalar functional-calculus estimates (pick the continuous principal phase near 1). The actual occupation matrix is $K_{e^{i\theta}}=e^{-H_\theta}V_\theta$.

For $|\theta|\le\theta_0=C_2\sqrt{J\log\log N/m}$, the time average $B_L^{V_\theta}$ differs from $B_L^U$ by O(L|θ|) in norm, by the elementary unitary-power telescope; this is negligible in (3) after normalization by a. Hence uniformly in this range, the normalized HS variance of $B_L^{V_\theta}$ relative to $\bar b I$ divided by a² is still $\widetilde\sigma_B^2\le(\log N)^{-1+o(1)}$.

Use the exact finite time-average coboundary similarity from c3d1e08e §1, now with small damping operator Hθ not divided by N. Put $H_{\theta,L}=L^{-1}\sum_{t<L}V_\theta^t H_\theta V_\theta^{-t}$. A similarity (exponential of the signed triangularly weighted sum of these conjugates, of norm O(L θ²)=o(1)) transforms $K_{e^{i\theta}}$ into
$$\widetilde K=e^{-H_{\theta,L}}V_\theta+O_{\rm op}(L^2\theta^4),$$
by the exact first-order coboundary and exponential Taylor as proved there. In the stated inner range, $m L^2\theta_0^4=O(\log^4N(\log\log N)^2/N)=o(1)$. Every singular value of $\widetilde K$ is therefore at most the corresponding singular value $e^{-\lambda_j(H_{\theta,L})}$ (with consistent decreasing order) plus $O(L^2\theta^4)$. Here $\|H_{\theta,L}\|=O(\theta^2)=o(1)$, so after taking m-th powers the extra multiplicative cost is $e^{O(mL^2\theta^4)}=1+o(1)$ uniformly.

The exact eigenvalues of $\widetilde K$ are those of the original K by similarity. Weyl multiplicative majorization (via exterior powers) and convexity of $e^{m x}$ on log moduli give
$$|\operatorname{Tr}K_{e^{i\theta}}^m|\le\sum_j|\lambda_j(K)|^m\le\sum_j s_j(\widetilde K)^m\le C\operatorname{Tr}e^{-m H_{\theta,L}}.$$
Pointwise operator order $H_{\theta,L}\ge c\theta^2 B_L^{V_\theta}$ gives the corresponding eigenvalue and trace exponential inequality. The fraction of eigenvalues of $B_L^{V_\theta}$ below $\bar b/2$ is at most $C\widetilde\sigma_B^2$ by its actual normalized HS variance and $\bar b\asymp a$. All remaining eigenvalues are at least ca. Therefore the exact finite physical signed trace obeys
$$|\operatorname{Tr}K_{e^{i\theta}}^m|\le C N\left[e^{-c m a\theta^2}+\widetilde\sigma_B^2\right]\quad(|\theta|\le\theta_0).\tag{4}$$
The error is a quantitative exceptional spectral fraction, not an inference that each state sees the classical aperture area.

## 4. Integrate the two bounds and obtain the signed occupation coefficients

Set $F_m(w)=\operatorname{Tr}K_w^m$, an exact polynomial of degree ≤m. By Cauchy's formula on the unit circle, every signed complex coefficient has modulus at most $(2\pi)^{-1}\int_{-\pi}^\pi |F_m(e^{i\theta})|\,d\theta$. In the inner range (4) gives an integrated bound
$$C N/\sqrt{ma}+C N\widetilde\sigma_B^2\theta_0
=O(\sqrt{N/a})+o(\sqrt{N/a}),$$
since the ratio of the second term to $\sqrt{N/a}$ is $O(\widetilde\sigma_B^2\sqrt{aJ\log\log N})=o(1)$ by (3). For the outer range use (2), and $|1-e^{i\theta}|\ge c|\theta|$ on principal angles. Its Gaussian tail integral is at most $C N\sqrt{J/m}\exp[-c m\theta_0^2/(2J)]$. Choose the fixed C2 sufficiently large that this is $o(\sqrt{N/a})$, since J=O(log N). Consequently
$$\boxed{\quad \sup_{0\le k\le m}|[w^k]\operatorname{Tr} ([(I-C)+w C]U_N)^m|\le C\sqrt{N/a}\qquad(m\asymp N).\quad}\tag{5}$$
This is a genuine bound on a complete signed physical occupation coefficient with no independent phase replacement. Combining the exact induced determinant coefficient identity (4) of 08984e0f with k~r=Na and m~N gives
$$|[z^m]\operatorname{Tr}S(z)^k|\le C(k/m)\sqrt{N/a}\le C\sqrt r.\tag{6}$$
It is at the natural square-root induced dimension, not the earlier loose $\sqrt{N J}$ contour estimate times k/m. It controls coefficients, not their full z-boundary Fourier sum (there remain many m, so a coefficientwise cap alone does not determine the spectral process). No asymptotic coefficient value, J2, or weak Sine₂ is inferred.
