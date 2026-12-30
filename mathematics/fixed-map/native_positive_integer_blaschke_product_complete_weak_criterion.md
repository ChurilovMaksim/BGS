# No fractional powers are needed: finite products of shifted genuine inner functions determine the full weak law

**Literal and general scope.** Let $U_N$ be the original fixed-strength odd-dimensional quantum map, and retain the same one common origin and $r=e^{-a/N}$ at one arbitrary fixed $a>0$. Use $B_N(z)=D_r^*(z)/D_r(z)$ from `native_single_radius_blaschke_fourier_full_weak_criterion_and_schur_shape.md` (SHA-256 `e2d92edeb8109765ce5e48a3cfab8a19f19e52704edc99bf9d0821bcfc065ac9`, independently reviewed). For every finite list of rational shifts $s_1,\ldots,s_b$, **allowing repeats**, form the ordinary finite inner product
\[
 I_{N,a,s}(z)=\prod_{j=1}^b B_N(e(s_j/N)z)=\sum_{k\ge0}d_{N,s,k}z^k,
 \qquad \nu_{N,a,s}=\sum_{k\ge0}|d_{N,s,k}|^2\delta_{k/N}.                  \tag{1}
\]
There are no fractional powers, signed powers, lift choices or nonperiodic functions here. It is the product of $b$ actual scalar rational inner functions, of degree exactly $bN$, and its Fourier measure is a probability on the positive half-line. This is a more restricted, algebraically direct test family than the fractional criterion, yet remains complete.

**Theorem.** For any sequence of dimensions $N\to\infty$, the original unfolded common-origin point-process laws converge weakly to a specified stationary finite-intensity process $\Xi$ if and only if, using just this one fixed $a>0$,
\[
 \nu_{N,a,s}\Longrightarrow\nu_{\Xi,a,s}
            \quad\text{for every finite list of rational shifts }s_j,        \tag{2}
\]
where the reference probability is given by the characteristic function
\[
 \int e(ty)\nu_{\Xi,a,s}(dy)=\mathbb E\,e\left(\sum_{j=1}^b\int_0^t R_{\Xi,a}(s_j+v)dv\right),
 \qquad R_{\Xi,a}(u)=\int\frac{2a}{a^2+4\pi^2(y+u)^2}\,\Xi(dy).              \tag{3}
\]
Assume the candidate intensity is at most one, as is true of any weak subsequential limit of the original unit-intensity processes. It even suffices to compare (3) at rational $t$ for each list. The data in (2) are **only ordinary positive powers**, repeated shifts supplying nonnegative integral weights. No uniformity as the number of copies grows is required: that list is fixed before $N\to\infty$. In particular the entire BGS weak Sine₂ target is equivalent to convergence of these genuine rational-function Fourier probabilities, without any UI or assumed CUE trace moments. It remains mathematically open to estimate the full literal long-clock data needed for (2).

For each finite test there is an exact native positive moment budget:
\[
 \int y\,\nu_{N,a,s}(dy)=b,\qquad
 \operatorname{Var}_{\nu_{N,a,s}}Y=\frac2{N^2}\sum_{m\ge1}e^{-2am/N}|p_m|^2\left|\sum_{j=1}^b e(ms_j/N)\right|^2 .     \tag{4}
\]
In particular the positive probability tail above $M$ is bounded by $b/M$ uniformly with no square moment assumption, and under any weak microscopic limit of intensity $\rho$ its limit mean is exactly $b\rho$. At the ordinary single shift the explicit Sine reference law is (1) of `native_explicit_sine_blaschke_fourier_profile_and_true_clock_band.md` (companion source). This theorem extends the existing positive fractional-probe criterion to a simpler class of ordinary determinant-ratio polynomials, not a proof of native long-time universality. No novelty is claimed for character identities or standard analytic/measure uniqueness.

## 1. Exact ratio polynomial, measured probabilities, and finite budgets

Let $D(z)=\det(I-zU_N)$, $c_N=[z^N]D(z)$, so $|c_N|=1$. The algebraic self-inversive symmetry gives the exact analytic identity
\[
 I_{N,a,s}(z)=\overline{c_N}^{\,b}r^{Nb}\prod_{j=1}^b\frac{D(r^{-1}e(s_j/N)z)}{D(re(s_j/N)z)}.                \tag{5}
\]
Its numerators and denominators are finite determinants of the original, **same** physical matrix. Denominator zeros are strictly outside the unit disk; the product is analytic beyond its boundary. Hence the Fourier coefficients in (1) are exactly its nonnegative Taylor coefficients. Its norm on the circle is one because every factor is inner. Ordinary Parseval gives the total probability one. For clarity another exact version of its characteristic function, with $D_r(z)=D(rz)$ and $x=-X$ uniform, is
\[
 \begin{split}
 \int e(ty)\nu_{N,a,s}(dy)
 &=\int_0^1 I_{N,a,s}(e(x+t/N))\overline{I_{N,a,s}(e(x))}\,dx\\
 &=e(bt)\int_0^1\prod_{j=1}^b
 \frac{D_r(e(x+s_j/N))\overline{D_r(e(x+(s_j+t)/N))}}
 {D_r(e(x+(s_j+t)/N))\overline{D_r(e(x+s_j/N))}}\,dx .                    \tag{6}
 \end{split}
\]
The scalar phase $e(bt)$ follows from the factor $e(Nx)$ in one Blaschke boundary value and its conjugate at the other point. Equations (5)–(6) involve only ordinary ratios of genuine finite determinants, a direct input for the existing exact periodic-orbit determinant constructions. In contrast with a Taylor expansion of a fractional phase, no choice of branch or time-uniform high-degree approximation is required. The exact phase derivative identity (10)–(12) of the preceding single-width criterion, now without any weight rounding, identifies (6) exactly with the corresponding finite expectation in (3) with $R_{\Xi_N,a}$. That derivation retains all shifts at the **same origin**; distinct numerator/denominator origins are not averaged separately.

For the finite moment formula, the product has phase lift the sum of the $b$ ordinary lifts. Its derivative in turns is $\sum_{j=1}^b\sum_{l=1}^N P_r(x+s_j/N+\theta_l)$, with integral $bN$ and positive-frequency Fourier coefficient $r^m p_m\sum_j e(ms_j/N)$. Differentiating the boundary inner function itself and applying Parseval exactly as in the preceding theorem, with the factor $2\pi i$ removed, identifies its first and second Fourier moments with the circle integrals of this derivative and its square. Division by $N$ and $N^2$, respectively, gives (4), including the exact mean. Markov supplies the positive tail bound. Under any weak point-process limit the field expectation in (3) converges from (12) of the preceding criterion using only Cauchy tails and intensity, so (1) converges weakly to the stated reference probability supported on $[0,\infty)$. Its mean is finite and at most $b$ by the exact mean $b$. Differentiating its characteristic function at zero then gives the exact mean $b\rho$ from the right side of (3): each normalized short integrated field tends in $L^1$ to its value at the respective shift, with expectation $\rho$, by translation continuity of the Cauchy kernel in $L^1$. This uses the same elementary derivative argument as in §3 of the preceding theorem.

## 2. Why nonnegative integer repetitions suffice to recover every joint field characteristic function

Necessity of (2) already follows from the positive-kernel weak passage in the preceding theorem. For sufficiency, take any weak microscopic subsequential limit $\Xi'$ (tightness from unit intensity). Under (2) the joint integrated phase expectations in (3), for both $\Xi$ and $\Xi'$, agree for every fixed rational list $s$ and rational time $t$ (also for real $t$ if the full measures were compared). Fix a finite list $s_1,\ldots,s_b$ of spatial evaluation points and nonnegative real characteristic parameters $\xi_1,\ldots,\xi_b$. Choose positive rational $t_l\downarrow0$, and integers $k_{j,l}\ge0$ such that $k_{j,l}t_l\to\xi_j$. For each **fixed** $l$ apply (3) to the list where $s_j$ is repeated $k_{j,l}$ times. The known equality gives identical expectations
\[
 \mathbb E\,e\Big(\sum_j k_{j,l}\int_0^{t_l} R_a(s_j+v)\,dv\Big)             \tag{7}
\]
for both processes. The smoothed fields are almost surely continuous, so as $l\to\infty$ the exponent tends pointwise to $\sum_j\xi_jR_a(s_j)$. The functions have modulus one, so bounded convergence proves equality for **all** nonnegative real coefficient lists. This uses a genuine iterated limit: (2) with the fixed list (however long) before the shrinking time construction; no estimate uniform in a list of growing length at finite $N$ is introduced.

To remove the apparent restriction to one Fourier orthant, exploit that every component of the vector $R_a(s_j)$ is nonnegative. For any nonnegative finite random vector $Y\in[0,\infty)^b$ and fixed real coefficients other than coordinate $j$, the map of $z$ in the $j$-th coordinate
\[
 z\longmapsto\mathbb E\,e\left(zY_j+\sum_{l\ne j}\xi_lY_l\right)             \tag{8}
\]
is bounded holomorphic in $\Im z>0$, continuous to the entire real line. Holomorphicity follows because the differentiated factors $Y_j^ke^{-2\pi(\Im z)Y_j}$ are uniformly bounded on compact subdomains, and boundary continuity follows by bounded convergence. Thus for two laws whose characteristic functions agree on the nonnegative orthant, hold all other coordinates strictly positive and take the difference in one coordinate: its continuous boundary values vanish on the open positive real half-line. Schwarz reflection across any positive real interval (zero is a real boundary value) gives a holomorphic continuation of the difference by conjugate reflection, vanishing on that interval. By the identity theorem it vanishes throughout the upper half-plane, hence on the entire real line by continuity. Now that coordinate can be arbitrary real, and the same argument applies one coordinate at a time to the remaining ones. This proves equality of full characteristic functions on $\mathbb R^b$, and so equality of the joint laws. No moment differentiability at the boundary was assumed. The argument even works if an individual $Y_j$ has infinite expectation; here it is finite anyway by stationarity.

Combining (7)–(8), for all rational spatial evaluation lists the full finite-dimensional laws of $R_{\Xi',a}$ and $R_{\Xi,a}$ coincide. Their continuous fields then have identical compact-open laws, and §2 of the preceding single-width criterion recovers their full point-process laws from this one width (Cauchy semigroup to higher widths, analytic Taylor continuation to lower widths, then the approximate identity). Thus $\Xi'=\Xi$, proving (2) by tightness. The case $b=0$ is trivial and does not add a test.

## 3. Relation to the remaining actual native bands

The direct finite-band error estimates in `native_explicit_sine_blaschke_fourier_profile_and_true_clock_band.md`, §§2–3, apply with $\gamma_j=1$ identically and no rounding: in (6) subtract the original short trace prefix $m\le c\log N$ at $O_{b,t}(N^{-1+c\log a_*})$ supremum phase cost by TRACE-113, and truncate the remote microscopic Fourier tail $m>(M+1)N$ via a smooth cutoff at $O_{a,b,t}(e^{-aM})$ common-origin $L^1$ cost. Thus it is precisely the true determinant ratios (5)–(6) in the remaining long band that require evaluation, not nonperiodic fractional powers or a limiting double-logarithmic phase. If the preceding explicit Sine ordinary reference profile converged together with second-moment UI at every width, the pair consequence would follow; for the full weak law one needs the finite product family (2). The native determinant-ratio response is still open, and no comparator is substituted into it. These are exact alternative positive target observables, not a claim that the established native measured-word dephasing alone determines them.

**Verification scope.** The finite replay checks repeated-shift integer products, exact positive support and first/second Fourier moments, both equivalent determinant-ratio evaluations, short-time integer phase approximation on bounded fields and finite orthant tests. Lean checks bounded multiplicative/phase and moment algebra only, not the analytic identity theorem, single-width inversion or microscopic universality. The older fractional criterion is still correct but not necessary if one chooses the ordinary finite product observables proved complete here.
