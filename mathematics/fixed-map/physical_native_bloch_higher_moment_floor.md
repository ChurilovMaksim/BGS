# Higher moments of native compatible returns: a clock-averaged lower bound, and surviving deck power

**BGS-TRACE-522 (scoped).**

Let the native odd dimension be \(N\ge3\), \(T=S^T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(R=T^T\), and \(\tau=10^{-80}\). Use the [true compatible return](physical_native_bloch_near_grid_energy.md) at \(\theta\in\Theta_m=\ker(R^m-I:\mathbb T^2\to\mathbb T^2)\), implemented by \(V_{\theta,m}\) up to scalar. Define
\[
        a_r(m)=|\Theta_m|^{-1}\sum_{\theta\in\Theta_m}|\operatorname{Tr}V_{\theta,m}|^{2r}.
\]
All matrix traces here are **unnormalized**. Only this average with the clock's own *full compatible grid* is meant; it is not the pinned \(|\operatorname{Tr}U_N^m|^{2r}\), an average over independent matrices, or an eigenphase statistic.

**Uniform result.** For every integer \(1\le r\le N\), positive integers \(Q,M\), and fixed \(A\ge1\), put \(X=QMN+2\). There is an aperture \(K\le C_{r,A}(1+|\tau|N+\log X)\) with
\[
 \frac2M\sum_{j=1}^{M}\Big(1-\frac{j}{M+1}\Big)a_r(Qj)
 \ \ge\ \frac{M+1}{M}r! -\frac{(2K+1)^2 N^{2r-2}}{M}-X^{-A}.                 \tag{1}
\]
The weights on the left sum to one. In particular at fixed \(r\) the lower limit is at least \(r!\) when \(N^{2r-2}(1+|\tau|N+\log X)^2=o(M)\). For \(Q=1\) and literal fixed \(\tau\), \(M=\lceil N^{2r+\epsilon}\rceil\) suffices for every fixed \(\epsilon>0\). This is a polynomially **longer** averaging horizon than the Heisenberg clock, not a bound at a particular clock. Integer clock decimation \(Q\) is allowed, but an arbitrary translated time interval is not asserted. The constant \(r!\) is the Haar-unitary trace moment in this range ([Diaconis–Shahshahani](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/on-the-eigenvalues-of-random-matrices/EC5E11265679F60B726244B1DF9B35A4)); (1) is one-sided, **not** a Haar law.

**Actual surviving deck power.** For \(r=2,Q=1,M=\lceil N^{4+\epsilon}\rceil\), use the signed identity-removed native deck coefficients \(C^\perp_{[w]}\), the radius \(r_*(v)=\max(|v_1+v_2/\sqrt2|,|v_1-v_2/\sqrt2|)\), and the class group \(\mathcal D_m=\mathbb Z^2/(T^m-I)\mathbb Z^2\). With \(H_m\) the subset of classes **without** a representative satisfying \(r_*(Nw)\le e^{4m/5}\), one has
\[
 \liminf_{N\to\infty\text{ odd}}
  \frac2M\sum_{m=N}^M\Big(1-\frac m{M+1}\Big)\sum_{[w]\in H_m}|C^\perp_{[w]}|^2\ \ge\ 1.     \tag{2}
\]
Thus in this long-clock average the positive squared amplitudes *outside* the exponentially many removed native deck classes cannot all vanish. This is not a lower bound for their coherent signed sum, and does not place the surviving mass specifically in \([N,2N]\).

**Ordered clock limit.** At each fixed \(N,r\), the ordinary untapered Cesàro mean of \(a_r(m)\) as \(m\to\infty\) exists and is an integer at least \(r!\) for \(N\ge r\). Its exact value, any limit independent of clock at fixed \(N\), and uniform convergence rates for this ordinary mean are not asserted. The [finite-heisenberg arithmetic comparison](physical_native_bloch_adjacent_moment_contrast.md) gives literal examples where the fourth moment of one clock is very close to one, not two.

## Genuine finite equivariant cover

Write \(e(x)=e^{2\pi i x}\), \(x\in\mathbb T^2\), \(J(h_1,h_2)=(-h_2,h_1)\). For the noncommutative-torus ordinary Weyl carriers of the pinned map set
\[
 \pi_{Nx}(E_v)=e(x\cdot v)W_v,\qquad A(x)=\sum_n\widehat g_n e(n\cdot x)W_n,\qquad
 B(x)=e^{iN\tau A(x)}M_N.
\]
The one-step algebra identity is \(\pi_{Nx}\mathfrak A=\operatorname{Ad} B(x)\,\pi_{NRx}\). If \(h\in (\mathbb Z/N)^2\), \(G_h=\operatorname{Ad}W_{Jh}\) carries \(\pi_{Nx}\) to \(\pi_{N(x+h/N)}\); the scalar alias in the unitary implementer disappears in the adjoint. Indeed \(-\sigma(Jh,v)=h\cdot v\). Since \(TJR=J\), the one-step map over a translated lift obeys \(\operatorname{Ad}B(x+h/N)=G_h(\operatorname{Ad}B(x))G_{Rh}^{-1}\).

Let \(D=(\operatorname{End}\mathbb C^N)^{\otimes r}\) with Hilbert–Schmidt inner product, \(d=N^{2r}\), and \(C(x)=(\operatorname{Ad} B(x))^{\otimes r}\), \(G_h^{(r)}=G_h^{\otimes r}\). On \(L^2(\mathbb T^2;D)\) define
\[
 (Lf)(x)=C(x)f(Rx),\quad
 \mathcal H=\{f(x+h/N)=G_h^{(r)}f(x)\},\quad
 \Pi=\frac1{N^2}\sum_h(G_h^{(r)})^{-1}f(\,\cdot+h/N),
\]
where the last displayed expression gives \(\Pi f\). This is the orthogonal projection onto \(\mathcal H\). Its range reduces the unitary \(L\): equivariance gives invariance for both \(L\) and its inverse, since \(R\) permutes the deck translations. Let \(P_K\) cut the ordinary Fourier index to \(\|v\|_\infty\le K\). It commutes with \(\Pi\); on \(\mathcal H\) its rank is **exactly**
\[
                 D_K=(2K+1)^2N^{2r-2}.                                             \tag{3}
\]
In fact the character of \(G_h^{(r)}\) on \(W_{v_1}\otimes\cdots\otimes W_{v_r}\) is \(e(h\cdot\sum v_i/N)\): for each \(v\), prescribing \(\sum v_i=v\bmod N\) leaves \(N^{2r-2}\) choices. This step avoids losing a factor \(N^2\) in the clock condition.

For clarity we derive the exterior (periodic) trace even when \(N\) divides \(|\Theta_m|\). Write \(D_m=R^m-I\) only in this paragraph; let \(C_m(x)=C(x)C(Rx)\cdots C(R^{m-1}x)\). The trace of \(P_K L^m\Pi P_K\) can be computed instead with \(\Pi L^m\) or \(L^m\Pi\). In the latter replace \(h\) by \(-h\) in the sum defining \(\Pi\). The resulting kernel uses \(C_m(x)G_h^{(r)} f(R^mx-h/N)\), and its Fourier-diagonal sum is
\[
 \frac{1}{N^2}\sum_h\int_{\mathbb T^2}\!\operatorname{tr}_D(C_m(x)G_h^{(r)})
  \sum_{\|v\|_\infty\le K} e\big(v\cdot(D_m x-h/N)\big)\,dx .                         \tag{4}
\]
For any trigonometric-polynomial step multiplier the frequency sum, with no cutoff, has only finitely many nonzero diagonal terms at each fixed \(m\). Its value equals
\[
 \frac{1}{N^2|\Theta_m|}\sum_h\sum_{D_m x=h/N}\operatorname{tr}_D(C_m(x)G_h^{(r)}).       \tag{5}
\]
This is just Fourier orthogonality for the finite covering \(D_m\): the mean of \(e(k\cdot x)\) on \(D_m x=h/N\) is zero unless \(k=D_m^T q\), when it is \(e(q\cdot h/N)\). The same formula holds in the \(K\to\infty\) limit for the true analytic multiplier, by absolute convergence for fixed \(N,r,m\).

In (5) put \(\theta=Nx\). Every compatible \(\theta\) has **exactly \(N^2\)** lifts across the whole double sum, even when multiplication by \(N\) on \(\Theta_m\) is not onto. A lift \(x+a/N\) changes \(h\) to \(h+D_m a\), while \(C_m(x)G_h^{(r)}\) changes by conjugation by \(G_a^{(r)}\). At each such point the native return, including its endpoint correction, is the conjugation by \(B(x)\cdots B(R^{m-1}x)W_{Jh}\) on one factor. Consequently (5) is precisely \(a_r(m)\). Using just the periodic points of the unprojected \(x\)-torus would sample only \(N\Theta_m\) and is in general wrong.

## One finite aperture works simultaneously through the whole horizon

The (tensor) step multiplier is \(C(x)=\exp(iN\tau\sum_{j=1}^r\operatorname{ad}(A(x))^{[j]})\,(\operatorname{Ad}M_N)^{\otimes r}\), with \(\operatorname{ad}(A)Z=[A,Z]\). The norm of its exponential argument on real \(x\) is \(\le4r|\tau|N=:\Lambda\), using \(\sum|\widehat g_n|\le117/100\) from the [native Fourier guard](../../computations/verification/replay_native_anisotropic_force.py). Taylor truncation of this single exponential at degree \(J\) gives a trigonometric polynomial multiplier \(C^{[J]}\) of Fourier radius at most \(9J\); conjugation covariance survives the truncation. For \(J+1\ge6\Lambda\), the sup-norm remainder is \(\delta\le2^{-J}\): the first term of the tail is at most \((e\Lambda/(J+1))^{J+1}\), and its subsequent ratios are at most \(1/6\). The truncated step norm is \(\le1+\delta\). Telescoping costs at most \(m\delta(1+\delta)^{m-1}\), **both** in the one-particle base Hilbert-space operator norm and in the pointwise product of fiber multipliers on every twisted periodic point.

In the polynomial product a diagonal Fourier history must solve \(v_{j+1}=Tv_j+n_j,\ \|n_j\|_\infty\le9J,\ v_m=v_0\). The endpoint deck gauge multiplies by a Fourier-diagonal matrix and does not alter this recurrence. With \(u(v)=v_1+v_2/\sqrt2,\ s(v)=v_1-v_2/\sqrt2,\ \lambda=3+2\sqrt2\), one has \(|u(n_j)|,|s(n_j)|\le16J\). By a backward periodic sum in \(u\) and a forward periodic sum in \(s\), every such history obeys
\[
 |u(v_j)|\le16J/(\lambda-1)<4J,\qquad |s(v_j)|\le16J/(1-\lambda^{-1})<20J.
\]
Thus \(\|v_j\|_\infty\le20J\) even if the clock is arbitrarily long. For \(K=20J\), (4) equals (5) **exactly for the truncated product**. Sandwich the true operator and the true sampled periodic products around it to obtain
\[
 \big|\operatorname{Tr}_{\mathcal H}(P_K L^m P_K)-a_r(m)\big|
             \le (D_K+d) m\delta(1+\delta)^{m-1}.                                     \tag{6}
\]
This avoids any norm or derivative bound growing like \(\lambda^m\). To make (6) at most \(X^{-A}\) for \(m\le QM\), take, for integer \(A\ge1\), the even integer
\[
 J=2\max\{8,\lceil12r|\tau|N\rceil,(A+2r+1)\lceil\log_2 X\rceil+12\}.
\]
Increasing \(A\) to its ceiling handles noninteger exponents. Indeed \(m2^{-J}\ll1\), \(J^2\le2^{J/2}\) at even \(J\ge16\), \(D_K+d\le1682 J^2N^{2r}\), and \(3364\,QM N^{2r}2^{-J/2}\le X^{-A}\). These constants do not require a quantified onset for a semiclassical approximation.

## Positive time sum and the high-deck conclusion

Identify \(D\) with \(\operatorname{End}((\mathbb C^N)^{\otimes r})\). Each permutation of the \(r\) tensor factors is a **constant** fixed vector of both \(L\) and every deck translation and lies in the cutoff \(P_K\). The \(r!\) permutations are linearly independent for \(N\ge r\), since on \(e_1\otimes\cdots\otimes e_r\) they give distinct basis vectors. Orthonormalize their span. On \(\mathcal H\) the operator
\[
  \mathcal F_M(L^Q)=\frac1{M+1}\Big(\sum_{j=0}^M L^{Qj}\Big)^*\Big(\sum_{j=0}^M L^{Qj}\Big)
\]
is positive and equals \(M+1\) on that span. Hence \(\operatorname{Tr}(P_K\mathcal F_M(L^Q)P_K)\ge (M+1)r!\). Expanding powers, the zero-clock trace costs exactly \(D_K\), and a pair of positive/negative clocks gives twice the real part. Using (6) proves (1); it is full powers \(P_K L^{Qj}P_K\) in this Fejér argument, **not** powers of a compression.

The [actual finite character identity](physical_native_bloch_near_grid_energy.md) gives by Parseval on \(\Theta_m\)
\[
     \sum_{[w]\in\mathcal D_m}|C^\perp_{[w]}|^2=a_2(m)-2a_1(m)+1.
\]
The true null-deck bound gives \(a_1(m)=1+O(e^{-22m})\) uniformly in \(N\) (the empty scalar carrier was counted separately). The nonnegative energies are at most \(N^2\), so \(a_2(m)\le N^2 a_1(m)\); the \(m<N\) contribution to the time-averaged variance is \(O(N^3/M)\). For \(m\ge N\), the [large-radius native theorem](physical_native_weyl_deck_eighty_percent.md) makes the sum of absolute low-deck coefficients \(O(e^{-m/20})\), hence their squared sum \(O(e^{-m/10})\). Remove both parts from (1) at \(r=2\) to get (2).

## Why the ordinary time-average exists when dimension is fixed

Here all constants may depend on \(N,r\); this paragraph supplies no simultaneous clock rate. For any fixed \(a>0\) take the Fourier Hilbert space with weight \(w(v)=\exp(a(|s(v)|-|u(v)|))\), i.e. norm \(\sum_v w(v)^2\|f_v\|^2\) under a square root. Pullback by \(R\) is a weighted permutation whose singular values are \(w(Tv)/w(v)=\exp(-a[(\lambda-1)|u(v)|+(1-\lambda^{-1})|s(v)|])\); the sum is finite. Multiplication by the entire matrix function \(C\) is bounded since its Fourier coefficients are summable with any fixed exponential weight, and one shift \(n\) changes weights by a factor at most \(\exp(a(|s(n)|+|u(n)|))\). Thus \(L\) is trace class, also on the invariant equivariant subspace. This explicit construction is in the spirit of [Faure–Roy's analytic torus transfer](https://arxiv.org/abs/nlin/0601010). It requires no assumption that the unitary group extension mixes. Its trace at power \(m\) is precisely \(a_r(m)\): the diagonal on a weighted Fourier orthonormal basis is unchanged by the scalar weight at the identical input and output frequency, so the trace-class diagonals and (4)–(5) agree.

For completeness use the compact spectral decomposition at any circle avoiding the spectrum: there are finitely many exterior eigenvalues counted with algebraic multiplicity, and the complementary trace at power \(m\) is \(O(\rho^m)\) for any \(\rho\) above its spectral radius, by the spectral radius formula on the first \(m-1\) factors and the trace norm on the last. No eigenvalue can have modulus larger than one: otherwise dividing the bounded \(a_r(m)\le N^{2r}\) by the top modulus to power \(m\) would force a finite sum of unit exponentials with positive integer multiplicities to tend to zero; its Cesàro squared modulus tends to the strictly positive sum of squared multiplicities after equal phases are merged. Compactness gives a gap below the unit circle at fixed \(N,r\). Consequently the ordinary Cesàro mean is exactly the algebraic multiplicity at \(1\): all other peripheral phases vanish after averaging and all inner contributions decay. This multiplicity is at least \(r!\) by the constant sections. For \(r=1\) the native null bound identifies multiplicity one, but nothing here identifies the higher multiplicities at the literal kick.

[Finite cover and twisted-trace controls](../../computations/verification/replay_native_equivariant_cocycle_trace.py); [aperture/Fejér controls](../../computations/verification/replay_native_adaptive_cutoff.py). Finite tests guard the interfaces, not the general trace-class or long-clock result.
