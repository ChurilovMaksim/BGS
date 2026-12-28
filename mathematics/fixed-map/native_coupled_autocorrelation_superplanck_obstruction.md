# Coupled stability of the complete signed histories is insufficient even for deterministic Heisenberg tightness

**Registry:** BGS-TRACE-2061. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**TRACE-2061 candidate, nonnative comparison to the exact native pin.** This is an obstruction to an inference from the new *complete* history arrays, not an obstruction to the BGS conjecture itself. Keep the actual $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, its primitive scalar modulation $Z_N$, and its actual rank-one position projectors $E_j$ from TRACE-2057. Use the actual fixed-degree one-axis constant character gap of TRACE-2053. All limits below are through the original odd dimensions, and all marked experiments use the same actual $Z_N$ for both compared unitaries.

Let $V_N$ be any dimension-$N$ unitary with
$$
 \varepsilon_N=\|U_N-V_N\|\longrightarrow0.
$$
The notation $V_N$ in this note denotes a comparison matrix, not the canonical scalar; write the latter as $\mathcal V_N(U)$. Multiplying $V_N$ by a scalar phase, which does not affect its balanced moments or scalar statistic, arrange
$$
 V_N=U_N e^{iD_N},\qquad D_N=D_N^*,\quad \operatorname{Tr}D_N=0,\quad
 \|D_N\|\le C\varepsilon_N.                                      \tag{1}
$$
Indeed use the principal Hermitian logarithm of $U_N^*V_N$ for small $\varepsilon_N$, and subtract its mean eigenvalue. This changes the matrix by at most another $C\varepsilon_N$ and preserves its determinant relative to $U_N$. Centering is unnecessary for balanced-in-each-matrix intensity moments, but permits comparison of the complex marked traces themselves.

For each $m\ge1$ define the **coupled** marked words with the same independent uniform $a=(a_0,\ldots,a_{m-1})\in(\mathbb Z/N)^m$:
$$
 Y_U(a)=Z_N^{a_0}U_N\cdots Z_N^{a_{m-1}}U_N,\qquad
 Y_V(a)=Z_N^{a_0}V_N\cdots Z_N^{a_{m-1}}V_N.
$$
For each fixed $r\ge1$ and every mixed monomial in $\operatorname{Tr}Y_U,\operatorname{Tr}Y_V$ and their conjugates with total degree $r$ in nonconjugate factors and $r$ in conjugate factors, its expectation equals
$$
 r!+O_r\big(m\varepsilon_N^2+N^{2r-1}\rho_r^m\big),\qquad 0<\rho_r<1,     \tag{2}
$$
where the constants are uniform in the (finitely many fixed-degree) ways of assigning the two matrices to the factors and in $m$. In particular, if $m/\log N\to\infty$ and $m\varepsilon_N^2\to0$, then for each fixed positive integer $q$,
$$
 \mathbb E\left|\operatorname{Tr}Y_U-\operatorname{Tr}Y_V\right|^{2q}\to0,
 \qquad
 \mathbb E\left|\,|\operatorname{Tr}Y_U|^2-|\operatorname{Tr}Y_V|^2\,\right|^{2q}\to0.              \tag{3}
$$
These are common-mark convergence statements, strictly stronger than separate marginal design/moment convergence of the two words.

For the original complete single-body history amplitude $f_{U,m}(\gamma)=\operatorname{Tr}(E_{\gamma_0}U_N\cdots E_{\gamma_{m-1}}U_N)$ and complete signed autocorrelation $C_{U,m}(d)=\sum_\gamma f_{U,m}(\gamma)\overline{f_{U,m}(\gamma+d)}$ of TRACE-2057, and the same arrays for $V_N$, finite unnormalized Fourier transform and normalized Parseval give
$$
 \begin{split}
 \sum_\gamma|f_{U,m}(\gamma)-f_{V,m}(\gamma)|^2
     &=\mathbb E|\operatorname{Tr}Y_U-\operatorname{Tr}Y_V|^2,\\
 \sum_d|C_{U,m}(d)-C_{V,m}(d)|^2
     &=\mathbb E\left|\,|\operatorname{Tr}Y_U|^2-|\operatorname{Tr}Y_V|^2\,\right|^2 .
 \end{split}                                                       \tag{4}
$$
Thus the entire actual arrays, not just their marginal norms or individual entries, are asymptotically indistinguishable in counting-measure $\ell^2$. No random signs or approximation of the passive pin was inserted in (4). In particular (4) holds uniformly for all $aN\le m\le bN$, for any fixed $0<a<b$, whenever $\varepsilon_N=o(N^{-1/2})$. The same assumption preserves every fixed-degree constant exact-character norm gap (and hence all the exact-calendar estimates of TRACE-2057) with possibly weakened constants. For the individual autocorrelation coefficients the same-diagonal scalar contributions cancel exactly, leaving the stronger pointwise difference bound $2N\rho^m$ for some $\rho<1$; it does not follow that their coherently summed difference is small.

**Quantitative contradiction to Heisenberg tightness from this entire joint information.** For any fixed $1/2<\alpha<1$ and $0<\beta<(2\alpha-1)/3$, there are two nonnative comparison families $V_N^{\rm high},V_N^{\rm low}$, in the *same actual eigenbasis* as $U_N$, with the exact native determinant, simple eigenphases and no nonzero balanced integral angle relation, such that simultaneously
$$
 \begin{split}
 \|V_N^{\rm high}-U_N\|&=O(N^{-\alpha}),\\
 \|V_N^{\rm low}-U_N\|&=O(\log N/N),\\
 \sup_{1\le m\le N^\beta}|\operatorname{Tr}[(V_N^{\rm high})^m]-\operatorname{Tr}U_N^m|&=o(1),\\
 \sup_{1\le m\le N^\beta}|\operatorname{Tr}[(V_N^{\rm low})^m]-\operatorname{Tr}U_N^m|&=o(1).
 \end{split}                                                       \tag{5}
$$
Each family has all the joint marked convergence (3)--(4) with the actual native word, uniformly at positive Heisenberg clocks, and hence with each other by triangle inequality. Nevertheless for the original weight $w(t)=16(1-4|t-3/2|)_+^2$,
$$
 \begin{split}
 \boxed{\quad \mathcal V_N(V_N^{\rm high})\ge c_\alpha N^{1-\alpha}\to\infty,\quad
 \mathcal V_N(V_N^{\rm low})\longrightarrow 8/3.\quad}\\
 \mathcal V_N(B)=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}B^m|^2.
 \end{split}       \tag{6}
$$
The comparison does not assert that the true pin satisfies either limit. The prefix control is additive $o(1)$, **not exact equality** of the prefix or of any action identity. It preserves bounds on the actual short pressure prefix with fixed positive slack. The result uses the same eigenvectors, genuine finite unitaries, exact character decomposition and complete native-vs-comparator history coefficient arrays. It excludes proving even boundedness of the deterministic signed canonical residue solely from the fixed-degree robust gaps, all fixed common-mark moments, counting $\ell^2$ convergence of the complete histories, eigenvectors, and this short-clock accuracy.

## 1. Mixed common-mark transfer: the first-order drift vanishes identically

Fix total balanced degree $r$. On $(\mathbb C^N)^{\otimes r}\otimes(\overline{\mathbb C^N})^{\otimes r}$ let $R=U_N^{\otimes r}\otimes\bar U_N^{\otimes r}$. Let $\widetilde R$ denote the actual mixed tensor with $U_N$ or $V_N$ in each positive slot and its appropriate conjugate in each negative slot. Write $P=P_0^{(e,r)}$ for the exact character-zero projection of $Z_N^{\otimes r}\otimes\overline Z_N^{\otimes r}$. Its rank is $N^{2r-1}$ by the primitive simple root labels of $Z_N$. Independence of each chronological mark gives the ordinary trace for the mixed monomial as
$$
 \operatorname{Tr}[(P\widetilde R)^m]
       =\operatorname{Tr}_{\operatorname{ran}P}[(P\widetilde R P)^m].        \tag{7}
$$
The equality is valid even for $m=1$ by cyclic trace and idempotence; the inserted final projector removes the zero complement without extra factors. Tensor order is fixed throughout, and the same $a_j$ acts in every factor, not a separately sampled mark in each factor.

Let $\Pi$ denote the permutation-invariant projector of the native balanced representation: in vectorization the independent permutation matrices on $(\mathbb C^N)^{\otimes r}$ span it, of dimension $d_r=r!$ for $N\ge r$. Every such vector is fixed by simultaneous $S^{\otimes r}\otimes\bar S^{\otimes r}$ for every one-body unitary $S$, so $\Pi\le P$, $R\Pi=\Pi R=\Pi$. On $\operatorname{ran}P\ominus\operatorname{ran}\Pi$ the actual TRACE-2053 bound is $\|PRP\|\le\vartheta_r<1$ for large odd $N$. Put $B=P\widetilde R P$ on $\operatorname{ran}P$. It is a contraction. Finite tensor telescoping gives $\|B-PRP\|\le C_r\varepsilon_N$.

We now use information lost in the crude perturbation telescope. By (1), $\widetilde R=R\exp(iL)$ with $L$ the sum of the insertions of $D_N$ in changed positive slots and $-\bar D_N$ in changed negative slots. They commute because each lies in its own tensor slot. Thus $\|L\|\le C_r\varepsilon_N$. For any one insertion $D_N$ in a positive slot, simultaneous conjugation by $S^{\otimes r}\otimes\bar S^{\otimes r}$ replaces it by the insertion of $SD_NS^*$. Compression to $\Pi$ is unchanged by that conjugation because the full simultaneous unitary fixes every vector in $\operatorname{ran}\Pi$. The finite Weyl twirl averages $SD_NS^*$ to $(\operatorname{Tr}D_N/N)I=0$: expanding in the orthogonal Weyl basis, all nonzero Weyl characters sum to zero. The same argument for $-\bar D_N$ holds on a negative slot by conjugation. Therefore
$$
             \Pi L\Pi=0,\qquad
             \|\Pi B\Pi-\Pi\|\le C_r\varepsilon_N^2.                     \tag{8}
$$
The second bound uses $\Pi R=\Pi$, $\Pi P=\Pi$, and $\|e^{iL}-I-iL\|\le\|L\|^2/2$ for Hermitian $L$ by scalar Taylor remainder and functional calculus. No cancellation between separate changed slots is required after centering. If the monomial assigns equally many changed positive and negative slots, the scalar logarithm terms also cancel automatically, proving the claim about balanced-in-each-matrix intensity moments without (1).

Relative to $\operatorname{ran}\Pi\oplus(\operatorname{ran}P\ominus\operatorname{ran}\Pi)$ write
$$
 B=\begin{pmatrix} I+A&E\\F&C\end{pmatrix},\qquad
 \|A\|\le C_r\varepsilon_N^2,\quad\|E\|+\|F\|\le C_r\varepsilon_N,
 \quad \|C\|\le\vartheta_r+C_r\varepsilon_N .                         \tag{9}
$$
Take $\rho_r=(1+\vartheta_r)/2$ and $s=(1-\vartheta_r)/4$. The native block diagonal $PRP=\operatorname{diag}(I,C_0)$ has $\|C_0\|\le\vartheta_r$, so its resolvents on the circles $|z|=\rho_r$ and $|z-1|=s$ are uniformly bounded by the inverses of their distances from $1$ and from the norm disk $|z|\le\vartheta_r$. These circles are disjoint ($\rho_r+s<1$). The homotopy $PRP+t(B-PRP)$, $0\le t\le1$, has no spectrum on either circle for all sufficiently small $\varepsilon_N$ by a Neumann inverse with the uniform bound. The eigenvalue counts inside each circle are constant, e.g. by continuity of roots of the finite characteristic polynomial; the first contains exactly $N^{2r-1}-d_r$, the second exactly $d_r$, including multiplicities. These account for the entire spectrum of $B$.

For an eigenvalue $\lambda$ in $|\lambda-1|<s$, $|\lambda|>1-s>\vartheta_r+C_r\varepsilon_N$, hence $(\lambda-C)^{-1}$ exists with a dimension-independent bound. An eigenvector $(x,y)$ for it has $x\ne0$ and $y=(\lambda-C)^{-1}Fx$. The first block equation gives
$$
 |\lambda-1|\le\|A\|+\|E\|\|(\lambda-C)^{-1}\|\|F\|
                       \le C_r'\varepsilon_N^2 .                      \tag{10}
$$
All eigenvalues have modulus at most one by contraction, so $|\lambda^m-1|\le m|\lambda-1|$ for each of the $d_r$ near-one eigenvalues. The ordinary trace of $B^m$ is the sum of its eigenvalues raised to power $m$, with algebraic multiplicities, even in the presence of Jordan blocks, by finite triangularization. The other eigenvalues have modulus at most $\rho_r$. Combining their rank count, (10) and (7) proves (2). In particular this estimate does not multiply the small quadratic drift by ambient dimension.

For the first expression in (3), expand $(\operatorname{Tr}Y_U-\operatorname{Tr}Y_V)^q$ times its conjugate. Every term has total balanced degree $q$ and satisfies (2); the signed sum of the leading $q!$ terms is zero by $(1-1)^q=0$. For the real intensity difference to even power $2q$, all terms have balanced degree $2q$, leading $(2q)!$, with the same binomial cancellation. This proves (3), with total error bounded by the corresponding fixed number of errors in (2). Finite Fourier expansion of the rank-one spectral projectors of the exact $Z_N$ gives the marked trace as the unnormalized Fourier transform of $f$. Its intensity has Fourier coefficients $C$ up to the common sign convention, which does not affect the Parseval identity (4). The character-gap stability for separate $V_N$ uses the same unchanged invariant span and the tensor telescoping bound $2r\|V_N-U_N\|$: the compressed complement norm increases by at most this amount. At degree one the scalar overlap term is exactly one at all-zero calendar for each matrix, so subtract the two bounds (15) of TRACE-2057 with the enlarged common gap to obtain the pointwise difference estimate.

## 2. Unbiased spectral rounding that retains the polynomial short trace prefix

Write the exact native spectral resolution $U_N=S_N\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_N})S_N^*$. Let $T=\lfloor N^\alpha\rfloor$ and $M=\lfloor N^\beta\rfloor$. For each eigenangle in a real lift select one of its neighboring $2\pi/T$ lattice points, $\theta_i+\delta_i$, using probabilities linear in the two distances so that $\mathbb E\delta_i=0$. If it is already a lattice point, take $\delta_i=0$. Choices are independent over eigenangles; $|\delta_i|\le 2\pi/T$. The unitary $U^{\delta}$ in the same basis satisfies the exact clock recurrence $(U^{\delta})^T=I_N$ and $\|U^{\delta}-U_N\|\le2\pi/T$.

For $p_m=\operatorname{Tr}U_N^m$, let $X_m=\operatorname{Tr}[(U^{\delta})^m]-p_m=\sum_i e^{im\theta_i}(e^{im\delta_i}-1)$. Taylor's scalar bound for real $x$, $|e^{ix}-1-ix|\le x^2/2$, and the centered independent deviations give
$$
 |\mathbb E X_m|\le C N m^2/T^2,\qquad
 \mathbb E|X_m-\mathbb E X_m|^2\le C N m^2/T^2 .                       \tag{11}
$$
The variance sum uses independence of the centered complex variables and $|e^{ix}-1|\le|x|$. Consequently
$$
 \mathbb E\sum_{m=1}^M |X_m|^2\le C(NM^3/T^2+N^2 M^5/T^4),\qquad
 \mathbb E\,M^2\left|\sum_i\delta_i\right|^2\le C NM^2/T^2.             \tag{12}
$$
Both right sides tend to zero: $1+3\beta-2\alpha<0$, $2+5\beta-4\alpha<0$ (since $\beta<(2\alpha-1)/3$), and $1+2\beta-2\alpha<0$. Choose deterministic rounding outcomes at each N with the sum of the two nonnegative left-side random quantities at most twice its expectation. Thus the raw trace prefix error in supremum norm tends to zero, and $M|\sum_i\delta_i|=o(1)$.

Next add arbitrary individually small angle offsets $\eta_i$ with $\max_i|\eta_i|\le N^{-3}$, chosen to avoid the countable collection of hyperplanes specifying a nonzero balanced integral angle relation modulo $2\pi$. This is possible in any nonempty open box because each condition with a nonzero integer vector is a proper affine hyperplane of Lebesgue measure zero; simple spectrum is included in these exclusions. Finally subtract from every total perturbation $\delta_i+\eta_i$ its mean, obtaining angles $\theta_i+\delta_i+\eta_i-\overline{\delta+\eta}$. This preserves the exact original determinant and leaves balanced relations unaffected. The added tiny offsets change each prefix trace by at most $NmN^{-3}\le M/N^2=o(1)$; the common rephasing changes it by at most $m|\sum_i(\delta_i+\eta_i)|=o(1)$ uniformly to $M$, by the elementary bound on the magnitude of an N-dimensional trace. Thus the resulting $V_N^{\rm high}$ meets (5), and its centered logarithm in (1) is exactly the diagonal perturbation in the actual basis, of norm $O(1/T)$.

At **every** multiple $m=jT$ in the interior canonical band $11/8\le m/N\le13/8$, all original rounded phases to their m-th powers are one, while the perturbations $m\eta_i$ have magnitude $O(N^{-2})$. The common rephasing only rotates the trace. Therefore uniformly over those clocks $|\operatorname{Tr}[(V_N^{\rm high})^m]|\ge N(1-O(N^{-2}))$. Here $w(m/N)\ge4$. Since $T=o(N)$, the band contains at least $cN/T$ multiples for large N. Its nonnegative contribution alone proves the divergent lower bound in (6). In contrast to earlier Planck rounding (TRACE-1946), this super-Planck but $o(N^{-1/2})$ perturbation yields divergence, not just a finite lower bound exceeding $8/3$; unbiased adjacent rounding is what simultaneously retains the much longer short trace prefix in (5).

## 3. A low-energy comparator with the same precision and joint history arrays

Use the Gaussian jitter comparison method of TRACE-1347, with independent centered real Gaussian shifts $\delta_i$ of variance $v_N=C\log N/N^2$, where C is fixed sufficiently large. The union bound on Gaussian tails gives $\max_i|\delta_i|=O(\log N/N)$ with probability tending to one (with a sufficiently large fixed bound constant). Equations (11)--(12) hold for this comparator with $T^{-2}$ replaced by $v_N$ because the same Taylor and variance bounds require only the second moments, not bounded deviations. Since $\beta<1/3$, all three quantities $Nv_N M^3, N^2v_N^2 M^5,Nv_NM^2$ tend to zero. Thus with probability tending to one the prefix sup error and $M|\sum_i\delta_i|$ tend to zero (take thresholds tending to zero slowly using Markov). Rephase all angles by subtracting their common mean perturbation to preserve the determinant exactly. This does not change $\mathcal V_N$ and changes the prefix by at most $M|\sum_i\delta_i|=o(1)$. Genericity of all balanced integral relations before or after rephasing is almost sure by the same countably many proper hyperplanes.

For completeness the canonical concentration in TRACE-1347 follows directly here. Independence gives
$$
 \mathbb E|\operatorname{Tr}[(U^{\delta})^m]|^2
   =N+e^{-v_N m^2}(|p_m|^2-N).
$$
Uniformly on the original band $m\asymp N$ the multiplier is $O(N^{-A})$ for arbitrarily large fixed A by choosing C large. Thus the expected weighted statistic tends to $\int w=8/3$. For variance, subtract the deterministic diagonal term from the scalar square, expand the centered offdiagonal summands $e^{im(\theta_i-\theta_j+\delta_i-\delta_j)}$ ($i\ne j$), and use pairs of summands at clocks m,n conjugated in the covariance. Disjoint ordered index pairs give covariance zero. Pairs with exactly one shared index have two independent unique Gaussian variables with coefficient magnitudes m,n; each product expectation has modulus at most $e^{-v_N(m^2+n^2)/2}$ and the expectation-product term is no larger. There are $O(N^3)$ such index choices, $O(N^2)$ clock pairs, and the normalization is $N^{-4}$, so their total is $o(1)$ for C large. Identical and reversed ordered index pairs (at most $2N^2$ choices) have product expectation bounded by $e^{-v_N(m-n)^2}$ and negligible expectation-product terms. Using
$$
 \sum_{m,n\text{ in band}} e^{-v_N(m-n)^2}\le C' N(1+v_N^{-1/2})
                       =O(N^2/\sqrt{\log N})
$$
their normalized weighted variance is $O((\log N)^{-1/2})+o(1)$. Thus $\mathcal V_N\to8/3$ in probability. Choose deterministic outcomes in the intersection of this high-probability event (at vanishing tolerance), the norm and prefix events, and the probability-one genericity event. The rephased matrix $V_N^{\rm low}$ has (5)--(6) and centered logarithm norm $O(\log N/N)$. Both comparators satisfy $N\varepsilon_N^2\to0$, hence all the claimed coupled history estimates uniformly on the original Heisenberg band.

**Prior work and precise limitation.** TRACE-1946 preserved robust fixed-degree affine gaps under Planck spectral rounding and gave a finite non-CUE lower bound. TRACE-1347 gave conflicting finite canonical perturbation limits using jitter and a Pell recurrence rounding. TRACE-1511 gives a divergent nonnative comparator to other monitored information, not this same-eigenbasis complete common-mark coupling to the actual $U_N$. TRACE-2057 resolves the exact signed history identity and its exponential relative cancellation. The new quadratic drift proof (8)--(10) treats *mixed native/comparator factors under the same chronological marks*. It yields joint counting-$\ell^2$ closeness of these entire signed history arrays, while unbiased super-Planck rounding also keeps a polynomial deterministic trace prefix additively $o(1)$ and makes the full canonical energy diverge. Summation over every offset is not a uniformly bounded functional on these $\ell^2$ spaces, whose cardinalities grow with $N,m$. Any successful deterministic absolute signed estimate needs further phase-sensitive structure of the original kick, distinguishing the actual arrays from these extremely close coupled arrays in a stronger norm or in a complete signed pairing. The constructed matrices are not literal quantized Anosov maps; they need not preserve exact native action identities, exact Newton prefix coefficients, exact Galois arithmetic or the exact generator. Neither the actual signed residue, its boundedness, the value 8/3, nor Sine$_2$ is proved here.
