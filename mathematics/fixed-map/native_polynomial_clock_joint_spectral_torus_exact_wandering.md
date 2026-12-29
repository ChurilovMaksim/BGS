# Actual polynomial-clock joint spectral torus equidistribution and exact multi-time wandering by a single reweighting

## Scope and theorem

The operator is the original fixed nonlinear cat `U_N` at literal `tau=10^-80` on the explicit tower $N=41^n$ (the dimension scope of TRACE1380). Write `(e_i)_{i=1}^N` for any orthonormal eigenbasis of the actual generator `A_N` and $\sigma_i$ for the scalar spectral probability of $U_N$ in $e_i$, so $\phi_i(n)=\int z^n d\sigma_i(z)$. No randomization of eigenphases, coupling or eigenbasis is made. TRACE1380 (native_quantitative_all_clock_energy_diagonal_arc_escape_logarithmic_marker_rate.md) gives, with fixed positive constants, an integer horizon $L\asymp\log N$ and
\[
 \sum_{n=1}^{L}a_n\le C_0,\qquad a_n=N^{-1}\sum_i|\phi_i(n)|^2.
\]
All conclusions below extend to any finite normal unitary system satisfying precisely this input, including other odd dimensions if the same prefix estimate is separately proved, even when the dimension and $L$ are unrelated. The polynomial schedule theorem is not a local unmarked spacing theorem. It is an actual high-time statement, uniformly in the initial clock, with simultaneous joint rather than individual power observations.

Fix integers $s,D\ge1$, and $0\le\beta<1$. For each $N$ allow integer-coefficient polynomials $P_1,\ldots,P_s$ of degree at most $D$, subject to the following two conditions: every nonzero $h\in\mathbb Z^s$ has a nonconstant combination $P_h=\sum_j h_jP_j$; and its nonzero leading coefficient obeys $|\operatorname{lc} P_h|\le C L^\beta\|h\|_\infty$. These conditions certainly hold for any fixed family linearly independent modulo constants; they also allow fixed distinct degrees with bounded growing leading coefficients and arbitrary huge lower coefficients, and any common integer translation of the clock. Let $I$ be ANY contiguous integer interval of length $B\ge L$ (including arbitrarily late or negative starts), and let $d$ be uniform on $I$, independently of a uniform row $i$. There exists $\kappa>0$ depending only on $D,\beta$, such that setting $M=\lfloor L^{\kappa/(4s)}\rfloor$ yields
\[
 \mathbb E_{d,i}\sum_{0<\|h\|_\infty\le 2M}|\phi_i(P_h(d))|=O(L^{-\kappa/4}).                 \tag{1}
\]
Constants can depend on fixed $s,D,C,C_0,\beta$, not on the interval or the lower polynomial coefficients. In particular with probability tending to one the same entire collection of true clock differences has vanishing absolute Fourier sum. For every such good $(d,i)$:

* The joint spectral measure $\nu_{i,d}=(z\mapsto(z^{P_1(d)},\ldots,z^{P_s(d)}))_*\sigma_i$ has a positive product-Fejér smoothing of order $M$ converging to Haar in $L^2$. Its **unsmoothed** cube histogram at $K=\lfloor\sqrt M\rfloor$ equal bins in each coordinate has vanishing chi-square divergence, uniformly over independent rotations of the grids. The same holds for relative entropy and TV of that histogram. This is not TV of the original singular joint measure.
* There is a single positive trigonometric polynomial density $g$ on this joint torus, with $\|g-1\|_\infty=o(1)$ and $\int g\,d\nu_{i,d}=1$, making every nonzero joint Fourier moment on $[-M,M]^s$ exactly zero. Define $w=\sqrt{g}(U_N^{P_1(d)},\ldots,U_N^{P_s(d)})e_i$. Then $\|w-e_i\|=o(1)$ and the entire family $\{U_N^{P_h(d)}w:0\le h_j\le M\}$ is exactly orthonormal, of size $(M+1)^s$. Here use the commuting spectral calculus of the **original** operator, even if some times are negative. Moreover its synthesis operator differs in operator norm by $o(1)$ from the original orbit dictionary with $e_i$ in place of $w$.

The conclusions hold in probability over row and nonlinear clock, and yield a density-one set of clocks with density-one good rows (by a second Markov inequality). No common good set for every possible polynomial schedule is asserted. For $P_1(d)=d,P_2(d)=d^2,\ldots$ one can take $I=[\lceil aN\rceil,\lfloor bN\rfloor]$, giving exactly repaired registers at the actual Heisenberg, super-Heisenberg and mixed signed clocks simultaneously. No change of generator, noise, projective phase or closed map is involved.

## 1. Positive return measure and uniform microscopic concentration

Let $\mu=N^{-1}\sum_i\sigma_i*\check\sigma_i$, where reflection is inversion on the circle. It is a probability with Fourier coefficients $a_n\in[0,1]$ and $a_{-n}=a_n$. The mean-one Fejér kernel $F_{L+1}$ has Fourier coefficients $(1-|n|/(L+1))_+$. At all centers $x$,
\[
 0\le\int F_{L+1}(x-y)d\mu(y)\le 1+2C_0.
\]
The upper bound follows from the Fourier series and nonnegativity (or absolute sums). For circular distance $|x-y|\le1/(2(L+1))$, the kernel is at least $4(L+1)/\pi^2$: combine $|\sin \pi(L+1)t|\ge 2(L+1)|t|$ with $|\sin\pi t|\le\pi|t|$, also at zero by continuity. Cover any circular arc of length $\ell$ by at most $2+(L+1)\ell$ such equal length arcs. Thus for an absolute $C_1$ depending only on $C_0$,
\[
 \mu(J)\le C_1\bigl(|J|+L^{-1}\bigr)                                   \tag{2}
\]
for every arc, including point masses by enclosure. This is uniform in centers; it does not assert an absolutely continuous spectral measure.

## 2. A non-linear sampling theorem uniform in lower coefficients

The sole external number-theoretic input is Green--Tao, *The quantitative behaviour of polynomial orbits on nilmanifolds*, Ann. Math. 175 (2012), 465--540, Lemma 4.4 (Weyl's exponential sum estimate), printed pp.488--489 (PDF pages 24--25), author PDF https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n2-p02-p.pdf ; arXiv:0709.3562. We use its **one-parameter leading-coefficient conclusion** only, not the multiparameter theorem addressed in their 2014 erratum. If a length-$B$ average of $e(g(n))$, $e(t)=e^{2\pi it}$, for a real polynomial of degree $r\in[1,D]$ has absolute value at least $\delta\in(0,1/2)$, there is an integer $1\le q\le Q$, with $\|q\operatorname{lc}(g)\|_{\mathbb R/\mathbb Z}\le Q/B^r$, where $Q=\lceil C_D\delta^{-C_D}\rceil$. Enlarge the single fixed $C_D\ge1$ to dominate all finitely many degrees and the constants in the lemma. Translation of the starting index preserves the leading coefficient; no bound on any lower coefficient is required.

Let $P$ be an arbitrary nonconstant integer polynomial of degree $r\le D$ and nonzero leading coefficient $A$ (use $|A|$ for signs). Write $S_I(\theta)=B^{-1}\sum_{d\in I}e(P(d)\theta)$. The exceptional set $|S_I|\ge\delta$ is contained in the union, for $1\le q\le Q$, of the arcs $\|qA\theta\|\le Q/B^r$. Whenever $Q/B^r\le1/2$, the $q$-set consists of at most $q|A|$ circular arcs, each of length $2Q/(q|A|B^r)$. By (2) its mass is at most
\[
 C_1\left(2Q/B^r+q|A|/L\right).
\]
Summing, integrating $|S_I|\le1$ on the union and $|S_I|<\delta$ on its complement, we obtain the general estimate
\[
 0\le \frac1B\sum_{d\in I}a_{P(d)}\le\int |S_I|d\mu\le
 \delta+C_2 Q^2\left(B^{-r}+\frac{|A|}{L}\right).                  \tag{3}
\]
The lower bound uses the real nonnegative Fourier coefficients. If $Q/B^r>1/2$ the trivial bound one suffices; in the asymptotic parameters below the displayed hypothesis is automatic. This estimate covers shifts and polynomial schedules beyond linear progressions with no requirements on largest clock size. It crucially uses the genuine positive return measure and the uniform cap rather than a pointwise large-time trace assertion.

Take $\kappa=(1-\beta)/(8(C_D+1))$, $\delta=L^{-\kappa}$ and $\|h\|_\infty\le2M$. Then $Q^2 |A_h|/L=O(L^{-1+\beta+2C_D\kappa+\kappa/(4s)})=O(L^{-\kappa})$ and $Q^2/B^r=O(L^{-\kappa})$. Therefore (3) implies $\mathbb E_{d,i}|\phi_i(P_h(d))|^2=O(L^{-\kappa})$. Cauchy--Schwarz followed by summing the at most $(4M+1)^s-1=O_s(L^{\kappa/4})$ nonzero modes proves (1). At this point nothing has assumed independence of $d$ and spectral angles, nor independence among the polynomial powers. With $\varepsilon_{i,d}=\sum_{0<\|h\|_\infty\le2M}|\phi_i(P_h(d))|$, Markov gives, for example, bad-pair fraction $O(L^{-\kappa/8})$ at threshold $L^{-\kappa/8}$. For a fraction $1-O(L^{-\kappa/16})$ of clocks the bad-row fraction is $O(L^{-\kappa/16})$.

## 3. Unsmoothing the histogram in growing dimension of the register, fixed number of clock axes

On a good pair write $\varepsilon=\varepsilon_{i,d}$, and $f$ for the product Fejér smoothing of degree $M$ of $\nu$. Parseval gives $\|f-1\|_2^2\le\sum_{0<\|h\|_\infty\le M}|\phi_i(P_h(d))|^2\le\varepsilon^2$. Partition the torus into $K^s$ rotated equal cubes $Q_b$. Let $p_b=\nu(Q_b)$ and let each enlargement $Q_b^+$ increase every coordinate by $t=(MK)^{-1/2}$. The product kernel shift leaves the sup-norm $t$-ball with probability $\eta=O_s((Mt)^{-1})$ by the scalar Fejér tail and the union bound. Therefore $(1-\eta)p_b\le\int_{Q_b^+}f$. For large $M$, $tK\to0$ and the enlarged boxes have overlap multiplicity at most $3^s$. Set $x_b=K^sp_b-1$. The constant part of that integral produces at most $O_s(\eta+Kt)$ in each $x_b$. For the fluctuation part Cauchy gives
\[
 K^s\sum_b\left(\int_{Q_b^+}|f-1|\right)^2\le3^s(1+2Kt)^s\|f-1\|_2^2.
\]
Thus $K^{-s}\sum_b(x_b)_+^2=o(1)$ uniformly in rotations. Since $\sum_b x_b=0$ and $0\le(x_b)_-\le1$, the mean negative square is bounded by the mean positive first moment, and hence by the square root of the mean positive square. This proves chi-square convergence. Relative entropy and TV follow from $\log u\le u-1$ and Cauchy. It is a true discontinuous bin result; the spectral measure itself remains supported on finitely many joint points.

## 4. Exact positive multivariate reweighting and orbit dictionary

For $h,u\in[-M,M]^s\cap\mathbb Z^s$ write $c_h=\int z^h,d\nu(z)$ and $T_{h,u}=c_{h-u}$. Every column sum of $|T-I|$ is at most $\varepsilon$, as its distinct differences lie in $[-2M,2M]^s$. Solve $Ty=e_0$ with the Neumann inverse, so $\|y-e_0\|_1\le\varepsilon/(1-\varepsilon)$. Conjugate reflection $y_u\mapsto\bar y_{-u}$ preserves the equation; uniqueness gives the symmetry. Then $g(z)=\sum_u y_u z^{-u}$ is real on the torus with $\|g-1\|_\infty\le\varepsilon/(1-\varepsilon)$ and strictly positive when $\varepsilon<1/2$. Exactly $\int z^hg(z)d\nu(z)=1_{h=0}$ for $h\in[-M,M]^s$. This argument uses a single change of the input vector via the existing commuting spectral calculus. All original clock powers are unchanged. For the uncorrected dictionary $W$ the Gram matrix over $[0,M]^s$ likewise has norm at most $1+\varepsilon$. The corrected isometry $\widetilde W$ satisfies $\widetilde W=\sqrt{g}(U^{P_1(d)},\ldots,U^{P_s(d)})W$, hence $\|\widetilde W-W\|\le\|\sqrt g-1\|_\infty\sqrt{1+\varepsilon}$. The dimension condition follows automatically for good pairs from existence of the isometry; in the native application $(M+1)^s\ll N$. This is an all-superposition norm statement, not only pairwise approximate orthogonality.

## 5. Boundaries and sharp obstruction to coefficient-free generality

If $P_2=2P_1+b$ modulo constants, then the joint measure has $|c_{(2,-1)}|=|\phi_i(-b)|$; when $b=0$ it is one for every row and clock. Thus a nonconstant independence hypothesis cannot simply be dropped. A different obstruction concerns the coefficient threshold: choose $P>L$ with $P/L\to1$, put $N$ simple eigenvalues within $N^{-4(D+2)}$ of the $P$-th roots distributed as evenly as possible, and use a flat Fourier eigenbasis relative to the observation rows. This nonnative model has $|\phi_i(n)|\le P/N+2\pi |n|N^{-4(D+2)}$ for $1\le n\le L$. Nevertheless on $d\in[N,2N]$ the polynomial $P_1(d)=P d^r$, $1\le r\le D$, has $|\phi_i(Pd^r)|\to1$ uniformly by the tiny splitting. Thus an unrestricted leading coefficient of order $L$ cannot be allowed using the short-prefix hypothesis alone. Neither comparison is a counterexample to the literal nonlinear cat. The one-variable linear subcase has the stronger near-logarithmic divisor result of the simultaneous independently audited stride theorem (separate source); our contribution is nonlinear multi-time and joint actual orbit recovery. None evaluates the physical signed $-4/3$ or proves full Sine-two BGS.
