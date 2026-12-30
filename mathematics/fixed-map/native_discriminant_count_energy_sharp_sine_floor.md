# A sharp necessary discriminant density for the weak Sine₂ law, with an exact positive scale decomposition and native Pell energy witnesses

For the unmodified odd-dimensional fixed pin and more generally any deterministic circular spectrum, write the unfolded circumference as $N$, let $C_L$ be its count in a window of length $L$ from a single uniform origin, and set
\[
 D_N=N\log N-\log\left|\operatorname{Disc}\det(zI-U_N)\right|
\]
with value $+\infty$ at multiplicities. Weak convergence always means the full point-process law for this one origin. No prelimit variance convergence or uniform integrability of counts is assumed.

**Results.** Write $k_N(L)=(\pi/N)^2\csc^2(\pi L/N)$. Then
\[
 \frac{D_N}{N}=\int_0^{N/2} k_N(L)q_N(L)\,dL,\qquad
 q_N(L)=\operatorname{Var} C_L-\{L\}(1-\{L\})\ \ge0.               \tag{1}
\]
If the actual common-origin laws converge weakly to the intensity-one sine-kernel process, necessarily
\[
 \boxed{\liminf D_N/N\ \ge\ 1-\gamma=0.422784335\ldots .}          \tag{2}
\]
This is optimal among all such deterministic sequences, including along odd dimensions, and is a direct obstruction to the **weak** law, not just a sufficient condition for failure of an unbounded statistic. No reverse implication is claimed. More generally the lower bound for any stationary intensity-one weak limit $P$ is the corresponding nonnegative integral $\int_0^\infty [\operatorname{Var}_P C_L-\{L\}(1-\{L\})]L^{-2}\,dL$, possibly infinite. In particular any Poisson local law costs divergent discriminant per particle. Any positive linear slope from below in the window variance at large $L$ forces the same divergence. The sine constant is not a new random-matrix energy evaluation: compare Borodin and Serfaty, *Renormalized energy concentration in random matrices*, arXiv:1201.2853. Our normalization is independently computed below; we use no external energy-identification or DLR uniqueness theorem.

**Actual unsubstituted numerical scale.** At the literal Pell dimensions $N=h_R$, $(1+\sqrt2)^R=h_R+v_R\sqrt2$, the actual pinned discriminant satisfies $D_N/N>2.36\cdot10^{76}$ for $R=207$, and $D_N/N>7.32\cdot10^{67}$ for $R=209$. These huge *finite lower bounds*, which survive the second level’s much smaller return, are consequences of the full already-certified physical trace discs (TRACE643), not the discriminant of the bare cat. Large energy does **not** refute weak Sine; (2) is a lower, not an upper barrier.

### Exact positive scale identity

Let $0\le x_j<N$ be the unfolded points. For $i\ne j$ let $d_{ij}=x_j-x_i\pmod N\in(0,N)$, initially assuming simplicity. For $0<L<N$, the origin arcs of these two points overlap over length $(L-d_{ij})_++(L-(N-d_{ij}))_+$. Summation gives
\[
 F_N(L)=\mathbb E[C_L(C_L-1)]=\frac2N\sum_{i\ne j}(L-d_{ij})_+ .
\]
The equally spaced clock has the same mean $L$ and variance $\{L\}(1-\{L\})$, hence $q_N=F_N-F_N^{\rm clock}$. In particular $q_N=\mathbb E[(C_L-b)(C_L-b-1)]\ge0, b=\lfloor L\rfloor$, by integer counts. The complement count is $N-C_L$, so $q_N(L)=q_N(N-L)$. For fixed simple spectra, $q_N=0$ near both endpoints. In distributions on the open interval, $q_N''=(2/N)\sum_{i\ne j}(\delta_{d_{ij}}-\delta_{d^0_{ij}})$, superscript $0$ denoting the clock. Integrate $f_N(L)=-\log(2\sin(\pi L/N))$ by parts twice. The sum of $f_N(d_{ij})-f_N(d^0_{ij})$ over ordered distinct pairs is exactly $D_N$, since the clock discriminant has modulus $N^N$; $f_N''=k_N$. Reflection now proves (1), with no redundant pair or half-circle factor. At multiplicities, each small window hits at most one distinct site and $q_N(L)=(L/N)\sum_z n_z(n_z-1)$ for small $L$; the integral diverges. This also covers the convention for repeated eigenvalues.

### Weak-law lower bound and determination of the constant

A stationary unit-intensity law has no point at a prescribed endpoint. Thus $C_L$ converges in law at every fixed $L>0$. The nonnegative discrete observable $(C_L-b)(C_L-b-1)$ is lower semicontinuous in expectation under this convergence (truncate first); the unit mean-density of the limit lets us identify its expectation with the variance excess. Extend the integrand in (1) by zero beyond its range, apply Fatou and $k_N(L)\to L^{-2}$. For Poisson the excess is $L-\{L\}(1-\{L\})$, giving the stated divergence. This proof never upper-bounds a physical count tail.

Use CUE *only* to evaluate the known sine-kernel integral and establish sharpness. Its joint density is the normalized squared Fourier Vandermonde; integrating out coordinates by determinant multilinearity gives the projection kernel of the first $N$ Fourier modes. Hence $\mathbb E|\operatorname{Tr}U^m|^2=\min(m,N)$ for $m>0$, by direct integration of $1-|K_N|^2$ in intensity-one unfolded normalization. Radially regularizing $-\log|1-e^{i\theta}|$ by $-\log|1-r e^{i\theta}|$, subtracting the finite clock, and letting $r\uparrow1$ gives
\[
 \mathbb E_{\rm CUE}D_N/N=1+\log N-H_N,\qquad H_N=\sum_{j=1}^N1/j .
\]
Indeed before passage to the limit the series divided by $N$ is $N^{-1}\sum_{m=1}^Nr^m+\log((1-r^N)/(1-r))-\sum_{m=1}^Nr^m/m$. The radial kernel is bounded below, and for $r\ge1/2$ its positive part is bounded by the positive part of the unregularized logarithm plus a constant because $|1-rz|^2=(1-r)^2+r|1-z|^2$; the CUE pair intensity is bounded and the log singularity integrable.

Write $v_N(L)$ for the *ensemble mean of the origin variance*. For $L<1$ its clock excess is at most $L^2$ by the bounded factorial density. On $1\le L\le N/2$, $v_N(L)\le C\log(2+L)$ with absolute $C$: by the projection identity it is the integral of the squared unfolded kernel over $I\times I^c$; at signed separation $u\in[-N/2,N/2]$ that kernel is at most $\min(1,(2|u|)^{-2})$ in squared modulus, and the number (Lebesgue length) of departing starting points is at most $\min(L,|u|)$. The kernel $k_N\le (\pi/2)^2/L^2$ on this half-circle. These give integrable bounds at both ends, while local convergence of the explicit finite kernel gives $v_N(L)\to v_{\rm Sine}(L)$. Dominated convergence and the preceding harmonic-number equality evaluate the infinite integral as $1-\gamma$.

**Sharpness for deterministic spectra.** For a nonnegative compactly supported continuous test $f$, average $e^{-\langle f,\xi\rangle}$ over origins of one CUE sample. Its ensemble variance tends to zero: for translated tests with disjoint supports the covariance is nonpositive, since their joint Laplace determinant is a positive block determinant bounded by the product of its diagonal-block determinants (Hadamard–Fischer). In finite rank this is also seen by compressing the positive multiplication-weighted Fourier kernel to the union of the two supports; finite rank Fredholm determinants follow by finite-dimensional approximation. Pairs of overlapping translates have fraction $O_f(1/N)$. The ensemble expectation converges to the sine determinant by the bounded local kernel and dominated Fredholm expansion. Thus with probability tending to one finitely many requested Laplace tests are approximated. Markov's inequality and the exact nonnegative expected energy give a strictly positive lower probability for $D_N/N\le 1-\gamma+\varepsilon$ at every fixed $\varepsilon>0$ and large $N$. Choose realizations in the intersection and diagonalize over a countable convergence-determining family with $\varepsilon\downarrow0$; local tightness follows from unit intensity. Equation (2) supplies the opposite inequality. No randomization is added to the native map.

**Scale-resolved saturation.** When the limiting stationary $P$ has finite integral $I_P$ and $D_N/N\to I_P$, the extended nonnegative scale densities from (1) converge in $L^1(0,\infty)$ to the limiting density: their negative deviations from the limit converge to zero in $L^1$ by the pointwise liminf and domination by the limit; the total integrals agree asymptotically. In particular no positive defect budget can escape through extremely short gaps or very long waves. On every compact interval in $L>0$ the factorial curves $F_N$ are convex, so their local $L^1$ convergence implies locally uniform convergence $secant bounds$, to the continuous limiting factorial curve whenever finite. This is a saturation property, not an assertion that the true pin realizes the lower bound.

### A second positive representation and the physical certificates

For $0<r<1$ put $p_m=\operatorname{Tr}U^m$. Define the radially regularized discriminant difference $D(r)=\sum_{m>0}r^m(|p_m|^2-N^2\mathbf1_{N\mid m})/m$. The derivative with respect to $\log r$ is nonnegative by the exact Abel clock floor (BGS-TRACE-007 or the independent Hardy-space proof TRACE1138), including multiplicities. Therefore $D_N=D(1^-)\ge D(r)$, directly also at multiplicities by radial divergence. In particular for every selected finite set of positive clocks $J$,
\[
 D_N/N\ge N^{-1}\sum_{m\in J}r^m|p_m|^2/m +\log(1-r^N).         \tag{3}
\]
At $r=e^{-1/N}$ use $r^m\ge1-m/N$ and $\log(1-e^{-1})>-1$. For $R=207$, TRACE643 (C2) supplies $|p_R|/N>.7300, |p_{2R}|/N>.2747$; at $R=209$, $|p_R|/N>.0000175$. Substitute these lower bounds, then the integer recurrence $h_0=1,v_0=0,(h_{j+1},v_{j+1})=(h_j+2v_j,h_j+v_j)$. Exact rational arithmetic gives the strict thresholds in the statement. In particular (3) prices **all** the unresolved energy nonnegatively after a known clock subtraction; it does not pretend a truncated logarithmic power sum equals the discriminant.

The spatial clock comparison from TRACE795, the native short trace certificates, the projection-kernel identities and the sine renormalized-energy constant are not claimed as new. Formula (1) removes the need to identify an infimum over auxiliary electric fields for this particular sharp weak-law obstruction. Neither the necessary condition nor any of the finite cost evaluations prove or disproves the actual all-odd Sine₂ limit.
