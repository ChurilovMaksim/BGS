# Two exact obstructions to transferring conditional-compatible data to the pin

**Companion to BGS-TRACE-1761.** Corroborating exact deck-law and finite-band bounded-real-axis weak-cocycle proof; section 1 is already stronger in TRACE-1740; section 2 complements TRACE-1761, no duplicate registration.

**Scope.** These statements specify what cannot follow merely from compatible-deck moment data. The first is a finite exact indistinguishability within translated native symbols. The second constructs an analytic, cover-equivariant, uniformly small-real-axis-kick comparison family with arbitrarily accurate agreement with the actual native conditional degree-two Haar law but with a bare pinned spectrum. Neither is a counterexample to the literal unchanged fixed Fourier symbol BGS problem. The latter family has \(N\)-dependent generators with no uniform bound on their analytic strip, derivatives or Fourier support. These qualifications are essential.

## 1. Exact translation leaves every deck law invariant but changes native pinned trace

Let \(p=41,N\) odd, and use the exact true common-cover native family
\[
  B(x)=e^{i\beta A(x)}M_N,\quad
  A(x)=\sum_v g_v e(v\cdot x)W_v,\quad
  R=T^t=\begin{pmatrix}3&4\\2&3\end{pmatrix},
\]
with its actual Fourier table. Let \(y=(1/2,0)\), a nonzero fixed point of \(R\) on the base torus, since \(Ry=(3/2,1)\equiv y\). Define the translated symbol and cocycle
\[
   \widetilde A(x)=A(x+y),\qquad \widetilde B(x)=B(x+y).
\]
The translated symbol differs from the native table by the fixed signs \((-1)^{v_1}\) and is still a fixed finite trigonometric symbol. Its cover equivariance has the same transport and deck maps. Exactly for every \(m\),
\(\widetilde B_m(x)=B_m(x+y)\), because \(R^j y=y\) on the torus. And since \((R^m-I)y=0\pmod1\), translation by y permutes **each** affine fibre
\[
                       (R^m-I)x=h/N
\]
itself, without changing h. The true closing matrix \(W_{Jh}\) is unchanged. Therefore equality holds even at the full physical matrix-distribution level in the same gauge:
\[
  \frac1{\Delta_m}\sum_{D_m x=h/N}\delta_{\widetilde B_m(x)W_{Jh}}
      =\frac1{\Delta_m}\sum_{D_m x=h/N}\delta_{B_m(x)W_{Jh}} .
\]
This covers all observables of those return matrices, at all m,h, not just some trace powers or an asymptotic. The pin, on the other hand, is changed from \(B(0)\) to \(B(y)\).

Here is a completely explicit check that these pinned spectra really can differ for the *actual* native coefficients, without a genericity assumption. Take \(N=41\). Work for the following algebra in the consistent modular-half Weyl convention \(T_v\), related to the actual ordinary unreduced Weyls by the standard scalar signs (on horizontal labels \((k,0)\) they agree, and all other coefficient magnitudes are unchanged). The cat covariance is exact in this rephasing since \(T\equiv I\bmod2\). \(I-T\) has determinant \(-4\), invertible modulo 41. For any v put \(u=(I-T)^{-1}v\). The exact conjugation identity
\[
        T_u M_N T_u^*
                 =T_u T_{-Tu}M_N=\xi_v T_v M_N,\qquad
             \xi_v=e_N(\pm[u,-Tu]/2)
\]
for a unit scalar phase gives \(\operatorname{Tr}(T_vM_N)/\operatorname{Tr}M_N=\xi_v^{-1}\). The denominator is nonzero: if it were zero, the covariance would force every Weyl trace of \(M_N\) to vanish, contradicting Weyl-basis completeness. In fact all these traces have the same modulus; by Weyl orthogonality their squared moduli sum to \(N\operatorname{Tr}(M_N^*M_N)=N^2\), so \(|\operatorname{Tr}M_N|=1\). For \(v=(k,0)\) one has \(u=(k/2,-k)\), \(Tu=(-k/2,-k)\), and \([u,Tu]=-k^2\). Thus at \(v=\pm(7,0)\) the trace ratio is the same phase \(e_{41}(\pm49/2)=e_{41}(\pm4)\); its imaginary part in absolute value is \(\sin(8\pi/41)>1/2\) by \(1/6<8/41<1/2\). Possible sign convention reversals have no effect on the following modulus comparison.

The true native coefficient pair at \(v=\pm(7,0)\) is \(g_v=.45\) each. Both modes are odd in the first coordinate and hence flip under the translation y. The sum of coefficient moduli of all other modes is at most \(.27\) by the exact earlier score bound \(\sum_v|g_v|\le1.17\). All Weyl traces of \(M_N\), including the other ordinary-phase-labelled Weyls, have modulus one. Consequently
\[
 \left|\Im\left(\frac{\operatorname{Tr}((A(0)-A(y))M_N)}
                              {\operatorname{Tr}M_N}\right)\right|
 = 2\left|\Im\sum_{v_1\ {\rm odd}}g_v
                   \frac{\operatorname{Tr}(W_v M_N)}{\operatorname{Tr}M_N}\right|
 >2(.9\cdot.5-.27)=.36 .
\]
This uses no information about the phases of the smaller remainder terms.

Set \(f(\beta)=|\operatorname{Tr}(e^{i\beta A(0)}M_N)|^2-
                     |\operatorname{Tr}(e^{i\beta A(y)}M_N)|^2\), real \(\beta\).
Then \(f(0)=0\), \(|f'(0)|>.72\), by differentiating the trace and using \(|\operatorname{Tr}M_N|=1\). The native symbol has operator norm \(<2\) uniformly. For each of the two squared traces at any real β, its second derivative in modulus is bounded by \(2|\operatorname{Tr}U'|^2+2|\operatorname{Tr}U||\operatorname{Tr}U''|\le16N^2\), since \(U=e^{i\beta A}M_N\) is unitary and \(\|A\|<2\). Thus \(|f''|\le32N^2\), and the elementary Taylor estimate gives
\[
                            |f(\beta)|>.72|\beta|-16N^2\beta^2.
\]
In particular for \(N=41\) and the literal \(\beta=41\cdot10^{-80}\) it is strictly positive. This proves an exact finite difference in a pinned spectral trace statistic while the *entire* deck data across all returns are identical. Global scalar phase alone could not explain the difference in squared trace modulus.

The translated symbol is a very special explicit comparison, but it is not the literal native coefficients. The conclusion is an identifiability obstruction from data alone: even all exact fibre distributions at all clocks do not distinguish these two pinned choices. It is not a proof that their infinite pinned \(V_N\) limits differ, or that no argument using additional fixed native dynamics could establish the BGS law.

## 2. Analytic equivariant weak-kick comparison preserving Heisenberg conditional Haar-2 but failing pinned \(V_N\)

We now give an asymptotic countermodel to a stronger **logical inference** from good complete conditional moments and finite-dimensional analyticity/equivariance. Let \(N=41^n\to\infty\), choose the actual weak family \(\beta_N=N^{-1/3}\), and retain the same bare \(M_N\) and native \(A(x)\). By the established F6/F7 weak results, the genuine degree-two conditional complete channel is uniformly Haar in unnormalized superoperator trace norm at every compatible deck and every integer canonical clock
\[
                         \mathcal I_N=[5N/4,7N/4]\cap\mathbb Z .
\]
We will construct a different real-analytic Hermitian generator \(A'_N(x)\) with uniformly bounded **real-torus operator norm**, respecting exactly the same deck equivariance, such that \(B'_N(x)=e^{i\beta_N A'_N(x)}M_N\) has the same conditional channels up to an exponentially small error, yet \(B'_N(0)=M_N\) exactly. No uniformity of analytic continuation bounds or Fourier complexity is claimed.

Let
\[
 S_N=\bigcup_{m\in\mathcal I_N,\ h\bmod N}\{x\in\mathbb T^2:(R^m-I)x=h/N\},
 \qquad K_N=\{a/N:a\bmod N\}.
\]
The set \(S_N\) is finite. It contains \(K_N\), is invariant under the deck translations \(x\mapsto x+a/N\), and is invariant under R and \(R^{-1}\): R commutes with \(R^m-I\) and permutes the deck indices, and is invertible as an integral torus automorphism. The grid \(K_N\) is itself invariant under both. The genuine projective covariance of the cover is
\[
  \operatorname{Ad}B(x+a/N)
     =G_a\,\operatorname{Ad} B(x)\,G_{Ra}^{-1},\qquad G_a=\operatorname{Ad} W_{Ja},
\]
and the Hamiltonian \(A(x+a/N)=G_a A(x)\), from the exact ordinary integral Fourier representation. The maps \(G_a\) form a genuine finite abelian unitary action on matrices (all central Weyl factors disappear under conjugation).

Prescribe Hermitian values \(H_N\) on the finite set \(S_N\) by
\[
 H_N(a/N)=-\beta_N G_a A(0)\quad(a\bmod N),\qquad
 H_N(x)=0\quad(x\in S_N\setminus K_N).
\]
These prescriptions are consistent and deck equivariant, since both sets are deck invariant. Their norms are at most \(1.17\beta_N\). Here is a bounded real-analytic interpolation on the entire real torus. Enumerate the distinct finite points \(x_i\) in \(S_N\). Define
\[
 d(x,x_j)^2=\sum_{l=1}^2 |e^{2\pi i x_l}-e^{2\pi i x_{j,l}}|^2,\quad
 f_i(x)=\prod_{j\ne i}d(x,x_j)^2,\quad
 p_i(x)=\frac{f_i(x)}{\sum_j f_j(x)}.
\]
The squared chords are actual real trigonometric polynomials, not just formal absolute values at complex x. Every \(f_i\ge0\), the denominator is strictly positive for every real x (if x is a listed point then its own f is positive, otherwise all are positive), \(\sum_i p_i=1\), and \(p_i(x_j)=\mathbf1_{i=j}\). Each \(p_i\) is real analytic on the compact torus and extends to some complex neighborhood for each fixed N, with no uniform lower bound on that neighborhood as N increases. Interpolate by \(\widetilde H_N(x)=\sum_i p_i(x)H_N(x_i)\), a Hermitian function of uniform real-axis norm \(\le1.17\beta_N\). Enforce covariance by the finite deck average
\[
        H_N^{\rm cov}(x)=N^{-2}\sum_a G_a^{-1}\widetilde H_N(x+a/N).
\]
Reindexing the sum proves \(H_N^{\rm cov}(x+b/N)=G_b H_N^{\rm cov}(x)\), and the interpolated values on \(S_N\) are unchanged because the prescriptions were already consistent. Its uniform real-axis norm and analyticity are retained.

Put
\[
 B'_N(x)=e^{i H_N^{\rm cov}(x)} e^{i\beta_N A(x)} M_N .
\]
It is unitary at real x and the additional left multiplier is exactly equivariant, so the cover covariance of the original transfer is preserved. Also \(B'_N(0)=e^{-i\beta_N A(0)}e^{i\beta_N A(0)}M_N=M_N\). The single-kick description asserted above is legitimate: at each real x
\[
 \|e^{iH_N^{\rm cov}(x)}e^{i\beta_N A(x)}-I\|
            \le\|H_N^{\rm cov}(x)\|+\beta_N\|A(x)\|\le2.34\beta_N .
\]
For large N this is \(<1/2\). The principal power-series matrix logarithm therefore exists, is anti-Hermitian on the real torus by spectral calculus for a unitary, is real analytic there (and extends into a sufficiently small complex strip at that finite N), has norm at most twice the last bound, and transforms equivariantly by conjugation. Set
\[
  A'_N(x)=(i\beta_N)^{-1}
            \log(e^{i H_N^{\rm cov}(x)}e^{i\beta_N A(x)}).
\]
This is the promised single analytic Hermitian generator, with uniform real norm \(\|A'_N\|\le4.68\), and \(A'_N(0)=0\). Its strip size and Fourier degree are not controlled uniformly as N grows.

For a fibre in \(S_N\), if \(x\notin K_N\) then \(R^j x\notin K_N\) for all j and remains in \(S_N\). Hence \(H_N^{\rm cov}(R^j x)=0\) at every factor of the compatible product, and \(B'_m(x)W_{Jh}=B_m(x)W_{Jh}\) **exactly** at that lift. Only the at most \(N^2\) conditional lifts belonging to \(K_N\) can be changed. Each fibre has exactly
\[
      \Delta_m=|\det(R^m-I)|=\lambda^m+\lambda^{-m}-2\ge\tfrac12\lambda^m,\quad
      \lambda=3+2\sqrt2,
\]
for \(m\ge1\). For any integer r≥1 its complete balanced conditional operators obey
\[
 \begin{split}
 \sup_h\|\mathcal M_{h,m}^{\prime(r)}-\mathcal M_{h,m}^{(r)}\|_{2\to2}
       &\le2N^2/\Delta_m,\\
 \sup_h\|\mathcal M_{h,m}^{\prime(r)}-\mathcal M_{h,m}^{(r)}\|_1
       &\le2N^{2r+2}/\Delta_m .
 \end{split}
\]
Indeed each balanced representation is unitary on the \(N^{2r}\)-dimensional normalized Hilbert--Schmidt space; bound a difference in operator norm by two, divide by the fibre cardinality, and then use the exact dimension factor for trace norm. These bounds are exponentially small on the entire canonical band for every fixed r (even for \(r=o(N/\log N)\)). Thus the previously established degree-two complete strong Haar limit for the original weak family transfers to this modified family. For higher degrees this propagates whatever conditional properties the original family has; it is not an assertion that the original higher-degree Haar law is already proved.

At the pin the modified spectrum is the bare metaplectic spectrum. On this tower \(M_N^{5N/41}\) is scalar. At the single admissible clock \(m=60N/41=12(5N/41)\) one therefore has \(|\operatorname{Tr}(B'_N(0)^m)|^2=N^2\). This clock is in the open support of the canonical nonnegative weight \(w(t)=16(1-4|t-3/2|)_+^2\), and
\[
      V_N'=\frac1{N^2}\sum_m w(m/N)|\operatorname{Tr}(B'_N(0)^m)|^2
             \ \ge\ w(60/41)=\frac{19600}{1681}>\frac83 .
\]
Thus the modified pin fails the canonical BGS statistic, even though its actual entire compatible conditional degree-two channel is exponentially close to that of a family with established Heisenberg Haar-2 convergence. It retains analyticity at each finite N, exact cover covariance and uniform bounded weak-kick generator on the real torus. The logical transfer cannot rely solely on these facts or on the strength of the compatible moment convergence. To rule this construction out one needs genuine additional control such as uniform analytic/derivative/Fourier complexity, precise fixed-symbol dynamics, or some pointwise pin estimate. This is precisely why it is not itself a counterexample to the literal native fixed score.

## 3. Source and audit boundary

The exact cover covariance and affine endpoint formula are as in [TRACE-522](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md) and [TRACE-1613](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_literal_heisenberg_uniform_deck_conditional_energy.md). The bare scalar period and native Fourier table are in [TRACE-1609](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_coherent_magnetic_deck_factor_finite_floor.md). The actual weak same-return Haar-2 input is the independently audited F6/F7 result (and its later uniform refinements). This note adds pin-identifiability and analytic-equivariant surgery obstructions, not a reconstruction of missing predecessor notes. Independent finite interpolation controls and Lean kernels could check these statements' elementary parts, but should not be represented as proof of the analytic theorem or literal original model.
