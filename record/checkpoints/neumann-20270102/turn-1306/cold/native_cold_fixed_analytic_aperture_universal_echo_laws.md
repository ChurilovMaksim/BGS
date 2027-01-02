# A fixed cold angular sensor has universal origin profiles on physical dimension echoes, robust at every passive port

Consider the literal odd-dimensional closed maps \(U_N=e^{iN10^{-80}A_N}M_N\). Write their \(N\) eigenangles in turns as \(x_{N,j}\), \(p_m(N)=\sum_j e(mx_{N,j})\), \(e(t)=\exp(2\pi i t)\). A real sensor \(f:\mathbb T\to\mathbb R\) is fixed once, not retuned with \(N\). At one common uniform origin \(X\) its centered, unnormalized angular signal is
\[
 Y_{N,f}(X)=\sum_{j=1}^N f(X+x_{N,j})-N\int f
     =2\Re\sum_{m\ge1}\widehat f(m)p_m(N)e(mX).                                      \tag{1}
\]
This is a statistic of the actual unmarked spectrum. The finite-sample matrix and all its phases are unchanged. This work concerns **macroscopic smooth linear fluctuations**, not the mean empirical measure, weak local Sine₂, or the post-Heisenberg \(V_N,J_{2,N}\).

**Explicit physical conclusion.** There is an explicit single strictly positive even real-analytic \(f\) for which \(|Y_{N,f}(X)|\) tends to infinity **in probability**, uniformly over the actual return dimensions in arbitrarily large blocks containing \(B^{1-o(1)}\) such dimensions up to \(B\). After explicit normalization and one rotation of its periodic argument the entire angular profile converges uniformly to a cosine. At CUE the same unnormalized sensor is tight. This is stronger for this sensor than a divergence of radial moments possibly produced by rare origins. It does *not* show non-tightness of the specific log-determinant observable at a single fixed radius, or yield a positive proportion of all dimensions.

**Generic physical conclusion.** In each analytic Wiener norm of strip weight \(0<s<\log R\) specified below, Baire-generically a single \(f\) realizes *every* real zero-mean trigonometric waveform on such blocks; the same is true in the smooth Fréchet topology by a separate argument. The sensor can be required to be strictly between zero and one and its first finitely many Fourier coefficients can be prescribed in any nonempty such slice. The assignment is made to an individual fixed \(f\); there is no randomization of the detector with the dimension. The fluctuations are stable for all simultaneous adaptive passive apertures of a genuinely growing rank, in their **own complex open eigenvalues**, not merely after a spectral inversion.

## 1. Exact native input and blocks

The maintained [physical dimension-rotation result](https://github.com/ChurilovMaksim/BGS/blob/fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e/mathematics/fixed-map/native_dimension_rotation_secular_compactification_and_fixed_radius_explosion.md), Theorem B and (8)–(10), supplies a fixed complex \(L\) with \(1+38\tau<R=|L|<5/4\), \(\tau=10^{-80}\). For every fixed \(8\mid D\) and \(0<\beta<1\) it gives a deterministic set \(E\subset\{N\equiv1\bmod D\}\). For every sufficiently large \(B\),
\[
 \#(E\cap[\sqrt B,B])\ge B\exp[-C(\log B)^\beta].
\]
Put \(\lambda=3+2\sqrt2,\ H_N=2\lfloor\beta\log\log N/(2\log\lambda)\rfloor\). For all \(N\in E\) tending to infinity,
\[
 \max_{1\le m\le H_N}|p_m(N)-L^m-b_m|\le\epsilon_N\to0,\qquad
 |b_m|\le C\kappa^m,\quad\kappa=.54.                                                     \tag{2}
\]
The amplifier is the genuine level-one principal transfer of the kicked orbit sum, not the physical matrix \(U_1\). The source uses its genuine periodic actions and their half-signs, matching across dimensions, and uniform short-clock trace approximation. No assumption of fresh phases or independence is needed. The [complete Schur echo proof](https://github.com/ChurilovMaksim/BGS/blob/fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e/mathematics/fixed-map/native_dimension_echo_full_schur_partition_condensation.md) records the same input but addresses a law on diagrams. In particular neither Schur condensation nor divergence of determinant moments by itself proves the assertion about probabilities for a fixed scalar sensor.

For integers \(d,M\ge1\) choose a finite ceiling and a whole block
\[
 B_{d,M}=\left\lceil \exp\exp\!\left[\frac{\log\lambda}{\beta}(dM+4)\right]\right\rceil,\qquad
 \mathcal B_{d,M}=E\cap[\sqrt{B_{d,M}},B_{d,M}].
\]
On every sufficiently large such block \(H_N\ge dM\): taking \(N\ge \sqrt B\) loses at most \(\beta\log 2/\log\lambda<1\) before the even floor. Uniformly there
\(\log\log N=dM\log\lambda/\beta+O_{\lambda,\beta}(1)\).
The counting estimate is always with respect to the upper endpoint \(B_{d,M}\); no local density near each \(N\), prime-power restriction, or all-dimension convergence is asserted.

## 2. A positive fixed sensor not fitted to the unknown phase of the amplifier

Put \(r=1-19\tau,\ c=(1-r)/8,\ M_1=2,\ M_{j+1}=2^{\,2^{M_j^2}}\). Use
\[
 f_*(x)=\tfrac12+c\sum_{j\ge1}r^{M_j}\cos(2\pi M_j x).
\]
Since \(\sum r^{M_j}\le r/(1-r)\), its values are in \((3/8,5/8)\). It is holomorphic on the strip \(2\pi|\Im x|<-\log r\); for instance \(r e^\tau<1\). All coefficients and powers are specified without the phase or measured value of \(L\). The true amplification \(rR>1\) follows from \((1-19\tau)(1+38\tau)>1\). Put \(A_j=c(rR)^{M_j}\). On the *whole* block \(\mathcal B_{1,M_j}\),
\[
 \sup_{N\in\mathcal B_{1,M_j}}\sup_x
 \left|Y_{N,f_*}(x)/A_j
       -\cos\!\big(2\pi M_jx+M_j\arg L\big)\right|\longrightarrow0.                    \tag{3}
\]
Indeed (2) bounds the earlier packets by \(Cj(rR)^{M_{j-1}}\) plus a constant: the geometric sum of \(r^{M_i}\) bounds all \(b_{M_i}\) and the uniform errors. These contributions divided by \((rR)^{M_j}\) vanish, since \(\log(rR)>0\) is fixed. The \(M_j\)-th nonprincipal part is \(o(A_j)\) by (2). Every later power, however large, obeys the actual unitary bound \(|p_m|\le N\) rather than (2). Thus its entire tail costs at most \(cB_{1,M_j}r^{M_{j+1}}/(1-r)=o(1)\), since \(\log B_{1,M_j}=\exp(O_{\lambda,\beta}(M_j))\) and \(M_{j+1}\) grows faster than this. This last estimate is essential; replacing uncontrolled actual high modes by \(L^m\) would not be justified. The waveform in (3) has the arcsine law on \([-1,1]\). If the uniform error is \(\delta_j\), then for every fixed \(K>0\),
\[
 \sup_{N\in\mathcal B_{1,M_j}}\Pr_X(|Y_{N,f_*}|\le K)
 \le (2/\pi)\arcsin\!\big(\min(1,K/A_j+\delta_j)\big)\longrightarrow0 .
\]
In particular this is a bounded-probability distinction, not a second-moment extrapolation. Uniformly on the block \(A_j\asymp(\log N)^{\beta\log(rR)/\log\lambda}\), with fixed nonzero but extremely small exponent. Ranges of applicability are asymptotic and can be enormous.

## 3. Generic synthesis of every waveform by a single strictly passive detector

Write \(A_s^\mathbb R=\{f_{-m}=\overline{f_m},\,\|f\|_s=\sum_{m\in\mathbb Z} e^{s|m|}|f_m|<\infty\}\), \(0<s<\log R\), a real Banach space; \(\widehat f(m)=f_m\). Polynomials are dense by truncation. For a residual set of \(f\), for every target real trigonometric polynomial \(G(y)=2\Re\sum_{k=1}^d g_ke(ky)\) with no constant term and every fixed rational \(0<\eta<\log R-s\), there is a strictly increasing sequence \(M\to\infty\) on which
\[
 \sup_{N\in\mathcal B_{d,M}}\sup_{x\in\mathbb T}
 \big|e^{-\eta M}Y_{N,f}(x)-G(Mx)\big|\ \longrightarrow0.                              \tag{4}
\]
This realizes the entire profile in one common angular coordinate, not just its variance. Supremum uniformity also compares the joint processes at any offsets \(x+t/M\) with \(G(Mx+t)\). Blocks and subsequences may depend on \(f,G,\eta\); a single sequence is not asserted for different targets.

For fixed target with rational real and imaginary coefficients, \(d,\eta\), tolerance \(1/h\), and floor \(M_0\), take the union over \(M\ge M_0\) of the strict \(<1/h\) inequalities in (4), restricted to nonempty blocks. These are open since every block is finite and \(f\mapsto Y_{N,f}\) is continuous into the supremum norm, with bound \(2N\|f\|_\infty\). They are dense: approximate any center by a fixed real trigonometric polynomial \(P\), then add just the positive-frequency coefficients and their conjugates
\[
       u_{kM}=e^{\eta M} g_k L^{-kM},\quad 1\le k\le d.
\]
For \(M>\deg P\), \(\|u\|_s\le2e^{\eta M}\sum_{k\le d}|g_k|(e^s/R)^{kM}\to0\), while \(\sup_{N\in\mathcal B_{d,M},x}|Y_{N,P}(x)|=O_P(1)\) by (2) for the finitely many fixed frequencies. After normalization the total waveform error from these newly inserted frequencies is at most \(2\sum_{k\le d}|g_k|R^{-kM}(C\kappa^{kM}+\sup_{N\in\mathcal B}\epsilon_N)=o(1)\). This proves density. Countable Baire intersection over the displayed data proves (4) for all rational targets and positive rational \(\eta\) in the allowed range. Approximate a general fixed \(G\) by rational targets of the same degree bound \(d\) and take a diagonal sequence with increasing \(M\). Prescribing finitely many low coefficients restricts the argument to a closed nonempty affine slice: truncations keep the prescribed coefficients, and \(M\) can be taken larger than their largest frequency. Positivity \(0<f<1\) on the real circle is an open nonempty condition where compatible; the proof restricts to that open subset. For a usual smooth Fréchet space or its corresponding slice the same construction applies with \(0<\eta<\log R\) rational: in each fixed derivative seminorm of order \(j\) the Fourier cost is \(O_{d,j}(M^j e^{(\eta-\log R)M})\), and smooth Fourier truncations converge in every fixed seminorm. Residual means topologically generic, not a probability on sensors or a description of every analytic detector. In particular finitely supported trigonometric sensors do not have this escape.

For each nonzero target, its value at a uniform argument has no atom at zero (its zero set is finite for a nonzero trigonometric polynomial); (4) gives escape in probability of the unscaled signal along the indicated blocks. More generally the same \(f\), along selections of such blocks and positive rescalings, has as subsequential *weak* laws **every probability law on the real line**. Indeed laws of mean-zero trigonometric polynomials at a uniform argument are weakly dense. Approximate a given law first by a bounded finitely supported law and realize that law by a step function on the circle. Change the step function on a set of arbitrarily small positive measure to a single compensating value that makes the integral zero. Fejér convolution gives real trigonometric polynomials of exact mean zero converging in \(L^1\) to this bounded modified function. Use (4) and diagonal selection with growing floors and prespecified bounded-Lipschitz tolerances. This is **weak** law density, not convergence in moments for arbitrary target laws with nonzero mean, and no exponent uniform in the degree of a varying target is implied.

## 4. Every actual passive port sees it without tomography

If \(T_N\) is any contraction in the same \(N\)-dimensional space, define its centered complex-spectrum readout by harmonic extension
\[
 Y_{T_N,f}(x)=2\Re\sum_{m\ge1}f_m \operatorname{Tr}(T_N^m)e(mx).
\]
For a real sensor on the unit circle its harmonic extension at \(z\) is \(f_0+2\Re\sum_{m\ge1}f_m z^m\); hence this readout is obtained by summing that extension at the rotated actual complex eigenvalues and subtracting the constant per eigenvalue. This uses no diagonalizability; a zero eigenvalue contributes zero after centering. Trace-norm telescoping gives the pointwise uniform bound
\[
 \|Y_{T_N,f}-Y_{N,f}\|_\infty\le 2\left(\sum_{m\ge1}m|f_m|\right)\|T_N-U_N\|_1 .     \tag{5}
\]
Here \(\|\cdot\|_1\) is the unnormalized nuclear norm; multiplication by arbitrary contractions costs at most one. For the actual passive compression \(P U_N P\) by an orthogonal projector of codimension \(q\), this norm is at most \(2q\), using \(U-PUP=(I-P)U+PU(I-P)\). Its nonzero eigenvalues are exactly the nonzero compression eigenvalues on \(\mathrm{ran}\,P\), with all zeros harmless. Thus the original divergent readout survives for **every** orientation, even adaptively chosen; every unitary rank-\(q\) phase modification also costs at most \(2q\). In (3) permit any \(q=o(A_j)\) uniformly on the block, for instance \(q\le(\log N)^\gamma\) for every fixed \(\gamma<\beta\log(rR)/\log\lambda\) with \(\gamma>0\). In (4) for a fixed target degree \(d\) the corresponding sufficient exponent is \(\gamma<\beta\eta/(d\log\lambda)\). This is forward stability for actual complex resonance statistics, not an inverse or a random-port conditional theorem.

For Haar \(C_N\), \(\mathbb E[\operatorname{Tr}C_N^m\,\overline{\operatorname{Tr}C_N^n}]=\delta_{mn}\min(m,N)\); [Diaconis–Evans, Theorem 2.1(b)](https://statistics.berkeley.edu/sites/default/files/tech-reports/577.pdf). Orthogonality in the common origin then gives \(\mathbb E_{C_N,X}Y_{C_N,f}^2\le2\sum_{m\ge1}m|f_m|^2<\infty\). The same statistic is therefore tight for closed CUE and every bounded-rank port, with no reference noise in the native calculation. With growing rank \(o(A)\) any such CUE passive readout divided by \(A\) tends to zero in probability by (5), even when the aperture is chosen based on the input. For comparison, (3) and (4) retain the nonzero native waveforms at exactly this normalization. This separates actual closed and opened laws by bounded statistics of their unmarked complex spectra on the stated dimension blocks.

## Scope of the obstruction

Uniform tightness or a CUE central limit for arbitrary fixed smooth angular sensors cannot be assumed on all odd dimensions, even after removing a fixed or sufficiently slowly growing number of channels. The obstruction is supplied by the actual cold trace dynamics at the deterministic fixed coupling and cannot be deduced from unconditional Haar concentration or from mere exact algebraic nonvanishing. The clocks used in (2) are at most \(O(\log\log N)\), the detector wavelength is not a fixed number of unfolded spacings, the selected dimensions need not contain infinitely many \(41^n\), and the scale \(A_j\) is not of order \(N\). Nothing here disproves (or proves) original microscopic weak Sine₂, the native value \(8/3\), \(J_2=-4/3\), input pair uniform integrability, or any of the unadmitted Half claims. The distribution of a single specific non-lacunary radial detector remains distinct from this generic or explicit-sensor result.
