# A single causal intensity recovers every discrete complex amplitude up to phase, and every weak local multiplicity law

The input for the deterministic theorem is an arbitrary locally finite complex atomic signal \(\eta=\sum_{x\in S}z_x\delta_x\) on the real line. The sites are distinct and \(z_x\ne0\); the empty signal is allowed. No minimum gap, finite support, positivity, band limitation or generic phases of the weights are required. Fix a positive scale \(a\). Either of the following **one** filters works; no comparison between their outputs is required:
\[
 K(w)=(a+iw)^{-\alpha},\quad \alpha>1,\quad\alpha\notin\mathbb Z
 \qquad\text{or}\qquad
 K(w)=(a+iw)^{-2}\exp\!\big(1/(a+iw)\big).                           \tag{1}
\]
For the fractional filter the branch is positive at \(w=0\) and initially holomorphic on \(\Im w<a\); put \(p=\alpha\) there, and \(p=2\) for the other filter. Assume only \(\sum_x |z_x|(1+|x|)^{-p}<\infty\). Define \(F_\eta(t)=\sum_x z_xK(t-x)\). Then
\[
  \eta\pmod{U(1)}
       \ \longmapsto\ \bigl(|F_\eta(1/j)|^2\bigr)_{j\ge2}
       \quad\text{is injective}.                                     \tag{2}
\]
Thus one fixed measurement scale, one fixed filter, one accumulating real sequence and only intensities suffice for arbitrary complex discrete signals in this class. For example \(\alpha=3/2,a=1\) works; its strictly forward frequency weight is a constant times \(\sqrt{\xi}\,e^{-2\pi\xi}\). Formula (2) is an exact-data uniqueness theorem, not a numerically stable extrapolation algorithm. Compared with [Mallat–Waldspurger, *Phase retrieval for the Cauchy wavelet transform*, Theorem 2.1 and Corollary 2.2](https://arxiv.org/abs/1404.1183), the input class and the data are different: one scale here, arbitrary discrete complex measures, and a nonmeromorphic site singularity. Their multiple-line theorem for analytic signals is not used.

**Full weak point-law consequence.** Prescribe any passive deterministic unitaries \(U_N\) on \(N=41^n\), including the actual literal zero fibre, and one genuine short balanced design preparation \(Y_N\) per dimension. Use the same word for all forward clocks and all translations. Write \(\Xi_N^X=\sum_{j=1}^N\sum_{k\in\mathbb Z}\delta_{N\theta_j-X+kN}\), for just one uniform origin \(X\) on \([0,N)\). With the kernel and scale fixed once and for all, use the strictly forward weight \(f\) below and record
\[
 I_N(t)=\left|N^{-1/2}\sum_{h\ge1} f(h/N)e^{-2\pi i h(X+t)/N}
                           \operatorname{Tr}(U_N^hY_N)\right|^2.       \tag{3}
\]
For **every** stationary candidate point-process law \(\mathcal P\) of intensity at most one, possibly with unbounded and arbitrarily correlated random multiplicities, the following are equivalent almost surely as regards the chosen sequence of words:
* \(\mathcal L_X(\Xi_N^X)\Rightarrow\mathcal P\) in the weak point-process sense;
* the word-conditioned law over the same \(X\) of \((I_N(1/j))_{j\ge2}\) converges in all finite-dimensional distributions to the candidate intensity record from (2) with the mark construction (6) below.

This includes the Sine₂ law with no count-moment uniform integrability. Unlike the double-pole filter in 1c916af0, the converse here recovers the *entire joint multiplicity distribution*, not just the support, and requires neither saturation of unit intensity nor prior knowledge of simplicity. There is only one word per dimension; an independent word per mark, date or sample is not input. No claim is made that the physical limit of (3) is already known.

## 1. Identification from a nonmeromorphic singularity

The series for \(F=F_\eta\) converges normally on compact subsets of \(\Im z<a\), by the weighted summability. Write \(F^\#(z)=\overline{F(\overline z)}\); it is holomorphic throughout \(\Im z>-a\). The germ of \(J=FF^\#\) in \(|\Im z|<a\) is determined by the real samples by the identity theorem. At any real abscissa \(x\) approach \(b_x=x+ia\) from this strip. If \(x\notin S\), all summands extend holomorphically to a neighborhood of \(b_x\); if \(x\in S\), all do *except* \(z_xK(z-x)\). Indeed locally finite sites give a disk avoiding all neighboring site rays/points, and large-\(|y|\) terms are still normally summable there. In the fractional case choose each other summand's branch by continuation from below. The local form from within this disk is therefore
\[
             J(z)=K(z-x)\, z_x F^\#(z)+B_x(z),                       \tag{4}
\]
where \(B_x\) is holomorphic on the **whole** disk.

The essential observation is that if two holomorphic germs \(A,B\) on this disk satisfy \(K(z-x)A(z)=B(z)\) on its lower part, then \(A=B=0\). Otherwise \(B/A\) gives a single-valued meromorphic continuation of \(K\) through \(b_x\). In the essential case the Laurent expansion of \(s^{-2}e^{1/s}\), \(s=a+i(z-x)\), has infinitely many nonzero negative coefficients. In the fractional case the continuation of \(s^{-\alpha}\) about zero picks up \(e^{-2\pi i\alpha}\ne1\), whereas a meromorphic germ has trivial monodromy. Equivalently a nonzero meromorphic germ has integer order, incompatible with the noninteger exponent already along a ray. This proves uniqueness of the analytic multiplier \(z_x F^\#\) as a **germ**, not just one residue. Isolated zeros of \(F^\#\) of any finite order cannot erase that germ.

If \(\eta\ne0\), \(F\) is not identically zero: at any site its singular summand cannot be canceled by the regular others. Thus \(F^\#\) is not identically zero near any \(b_x\). Formula (4) has a nonholomorphic continuation obstruction exactly above each site. In particular a nonempty signal cannot have the empty record. Two nonempty signals with the same record first have equal \(J\) throughout the strip; comparing their local forms gives identical supports. At any one common site \(x\), uniqueness of the multipliers gives \(z_x F^\#=z'_x {F'}^\#\) on a neighborhood, thus throughout the connected common upper half-plane \(\Im z>-a\). Taking the reflection gives \(F'=c F\) on \(\Im z<a\) for a single nonzero constant \(c\); equality of intensities on the real line forces \(|c|=1\). Comparing the nonregular terms of \(F'\) and \(cF\) at each site then gives \(z'_y=c z_y\) for every \(y\). This proves (2). In the fractional case dividing the monodromy increment of \(J\) by \((e^{-2\pi i\alpha}-1)K\) directly isolates the analytic multiplier in (4), without locating any zeros of \(F\).

Exact uniqueness does not imply uniform stability in strong signal norms. For \(\eta_\pm=\delta_0\pm\delta_R\) the two records differ by at most \(4\sup_t|K(t)K(t-R)|=O_a(R^{-p})\), even over the full real line, whereas their minimum total-variation distance modulo a global phase is 2. Indeed at least one of the two arguments has magnitude \(\ge R/2\), and \(|1-u|+|1+u|\ge2\) for \(|u|=1\), with equality at \(u=1\). Likewise \(\delta_0-\delta_\epsilon\) has norm 2 while its response amplitude tends uniformly to zero as \(\epsilon\downarrow0\). The theorem claims no finite precision or fixed finite-sample sufficiency for this unbounded signal class.

## 2. Strictly forward implementation

In \(K(w)=\int_0^\infty f(\xi)e^{-2\pi i\xi w}\,d\xi\), elementary Laplace integration gives
\[
 f(\xi)=\frac{(2\pi)^\alpha}{\Gamma(\alpha)}
      \xi^{\alpha-1}e^{-2\pi a\xi}
 \quad\text{or}\quad
 f(\xi)=4\pi^2 \xi e^{-2\pi a\xi}
       \sum_{\ell=0}^\infty\frac{(2\pi\xi)^\ell}{\ell!(\ell+1)!},
 \qquad \xi>0.                                                       \tag{5}
\]
Both are positive and tend to zero at zero. In the second expression the series is bounded by \(\exp(2\sqrt{2\pi\xi})\), by comparison to \((\sum_\ell(\sqrt{2\pi\xi})^\ell/\ell!)^2\); absolute convergence justifies termwise Laplace inversion. For either filter the square-tail Riemann sum \(N^{-1}\sum_{h>HN}|f(h/N)|^2\) is \(O_{a,p}(e^{-c_a H})\) for \(H\ge1\). The periodized spatial kernel has the Fourier series \(N^{-1}\sum_{h\ge1}f(h/N)e^{-2\pi i h(t-x)/N}\): its coefficients follow by absolute spatial integrability, and its Fourier series converges absolutely by (5). This proves (3) is precisely the squared magnitude of \(F\) for the periodic complex atomic signal with weights \(\sqrt N\langle u_j,Y_Nu_j\rangle\) at the translated locations, combined at coincident sites. At finite \(N\) formula (2) therefore even gives exact algebraic identifiability of the nonzero aggregate blocks up to global phase from exact infinite data. A zero block is invisible; no assertion that a particular deterministic native finite pulse has no invisible blocks is made.

Averaging over the one origin annihilates unequal dates and the balanced degree-one comparison bounds \(\mathbb E|\operatorname{Tr}(U_N^hY_N)|^2\) uniformly. Consequently the joint pulse-origin mean-square amplitude error in cutting off (3) at \(HN\) is \(O_{a,p}(e^{-c_a H})\). The intensity has an exponentially small mean absolute error too by Cauchy–Schwarz. This is a joint-law tail bound and an iterated large-\(H\) approximation, not an exact fixed finite-band microscope.

## 3. Recovering arbitrary correlated latent point multiplicities in law

At every local subsequential limit \(\Xi=\sum_{x\in S} m_x\delta_x\), the actual record in (3) has in the limit the law of (2) for
\[
             z_x=\sqrt{m_x}\,G_x,\qquad
             (G_x)_{x\in S}\text{ independent standard circular
             Gaussians conditionally on }\Xi.                          \tag{6}
\]
For clarity, this uses the balanced design of all fixed moments, not the assertion that all \(N\) diagonal entries of a native word are jointly independent. It follows directly from the word-conditioned characteristic calibration (6) in 1c916af0: use its countable finite rational complex linear combinations of translated kernels \(g(y)=\sum_j c_j K(t_j-y)\). They belong to \(L^1\cap L^2\), with decay \(O_g((1+|y|)^{-p})\), \(p>1\). In the periodization-overlap bound the same two-region estimate now gives \(O_g(\sum_{k\ne0}(|k|N)^{-p})=O_g(N^{-p})\); the two-origin inner-product bound remains \(\|g\|_1\|h\|_1/N\). The good-origin norm cutoff, balanced quadratic and mixed polynomial estimates, summable tower variance, Bessel squeeze and joint projected characteristic identification of that source are unchanged. A common proof-phase is invisible in all intensities. Conditional words can be coupled arbitrarily across dimensions. In ordinary nonsummable dimensions satisfying the same fixed-design hypothesis, the joint experiment and in-probability word version follow without Borel–Cantelli. Haar pulses always satisfy the premise. The Gaussian-marked limit satisfies the weighted summability for (2) almost surely: \(\sqrt m\le m\), and the stationary first moment times \(\int(1+|t|)^{-p}dt\) is finite. Thus every local limit, regardless of high-count tails, really is in the inverse class.

If two candidate point laws give the same intensity record law, couple their marked configurations by drawing the common record and then their respective conditional laws, as in 1c916af0. These are standard Borel variables (enumerate ordered sites in the successive bounded integer intervals). By the deterministic result their supports and all squared mark moduli agree in this coupling. Conditional on the common support \(S\), write \(D_x=|z_x|^2\) and retain any finite set of measurably enumerated sites, restricting to the event that the selected sites exist. Then for \(t_j>0\),
\[
 E\!\left[\exp(-\textstyle\sum_j t_jD_{x_j})\mid S\right]
    = E\!\left[\prod_j(1+t_j m_{x_j})^{-1}\mid S\right].              \tag{7}
\]
Actually this follows from conditional independence of the *Gaussian marks given all multiplicities*, not from independence of the multiplicities given the support. Equality of record laws gives equality of the conditional left sides for a countable dense set of \(t_j\), hence for all by bounded continuity, including \(t_j=0\). This joint transform uniquely identifies the full conditional law of \((m_{x_j})\) without any positive-order multiplicity moment. To see it concretely, put \(q_j=1/m_{x_j}\in(0,1]\). For \(t_j>1\), expand each selected factor as
\[
 (1+t_jm_{x_j})^{-1}
 =\sum_{\ell\ge1}(-1)^{\ell-1}q_j^\ell/t_j^\ell .
\]
The bounded multivariate power series coefficients yield all mixed moments of the \(q_j\) with strictly positive powers; omit coordinates by setting their \(t_j=0\) to obtain the remaining moments. Polynomials on the compact cube determine its probability law. Inverting \(q\mapsto1/q\) on \((0,1]\) then gives the full joint conditional multiplicity law. Equality for all finite sublists gives equality of the entire point-process law, including correlations among infinitely many sites. One sample of \(D_x\) is still not an exact integer multiplicity at one site; the last step is identifiability **in law**, not pointwise removal of Gaussian randomness.

Finally, exact unit intensity makes the physical common-origin point-process laws tight; each subsequential limit is stationary with intensity at most one. Under convergence of the record distributions, every such limit has the candidate record by the direct convergence argument, hence equals the candidate by (7). This proves the claimed weak equivalence. No density estimates, high moments, reflection symmetry or artificial changes to the deterministic propagator enter the conclusion. In particular this gives an exact independent target for the actual unproved weak Sine₂ statement, not an evaluation of that target or of its unbounded signed two-point statistic.
