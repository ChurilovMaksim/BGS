# A single positive Planck aperture return characterizes full free Haar propagation

Let \(N\to\infty\) through the odd dimensions for the ordinary torus Weyl matrices. Let \(U_N\) be **any deterministic sequence of unitaries**, not necessarily a quantization or hyperbolic, and \(H_N\) the one real Hermitian frozen Gaussian Planck comb observable of 0dbb27fc and 31159233. It is centered, with scalar Weyl coefficient removed, and has the atomless one-date limiting law \(\mu\) with all exponential moments. Use normalized trace \(\tau=\operatorname{Tr}/N\) and write \(V=U_N^m, H_m=VHV^*\); no randomness is introduced into \(U_N\). For a nonnegative function of the integer clock, convergence of its mean on **every** deterministic translated interval \([A_N+1,A_N+T_N]\), \(T_N\to\infty\), is understood jointly in \(N,T_N\). Let
\[
 \Phi_N(e)=\sum_{z\in\mathbb Z^2}e^{-\pi|e+Nz|^2/(2N)},\qquad
 S_N(V)= \frac1N\sum_{d,e\bmod N}\Phi_N(d)\Phi_N(e)
           |\tau(W_e^*VW_dV^*)|^2.
\]
The weight is a positive symmetric Gaussian envelope, not the exact signed covariance multiplier.

**Equivalence of four conditions.**
1. The mean of the single positive return \(S_N(U_N^m)\) tends to zero on every such calendar.
2. For an independent initially frozen copy \(H'_N\) of the same Gaussian field, the absolute value of the annealed scalar \(\mathbb E\tau(H H'_m H H'_m)\) tends to zero in calendar mean.
3. For the **same single** frozen field, both \(\tau(HVH V^*)\) and \(\tau(HH_mHH_m)\) tend to zero in calendar mean absolute value, in probability. Equivalently replace each by its annealed expectation before taking the absolute value.
4. For every fixed noncommutative star polynomial, all joint normalized trace moments of \((H,U^m)\) converge in calendar mean absolute value in probability to the law of \((h,v)\), where \(h=h^*\sim\mu\) and \(v\) is a freely independent Haar unitary. In addition every finite family \(H_i(m)=U_N^{r_i m+a_{i,N}}H_NU_N^{-r_i m-a_{i,N}}\) with distinct fixed integer slopes \(r_i\) and arbitrary deterministic integer offsets \(a_{i,N}\) is jointly free with law \(\mu\). The latter statement is included because it is stronger than the zero-offset affine family implicit in the first assertion.

In conditions 3–4 the conclusions also hold almost surely along any sequence with \(\sum_N N^{-c}<\infty\) for some \(0<c<1/2\), in particular the physical tower, regardless of interdimension coupling. For fixed polynomial horizons the same probability modes hold simultaneously on their intervals of length at least \(T_N\), even selected after observing the field. This is a characterization of the tracial free-propagator law at long calendars, not pointwise time, strong freeness, or the microscopic unweighted eigenphase laws.

## 1. Exact finite moment identities and necessity

In ordinary Weyl coordinates the covariance of the real Hermitian field gives the contraction
\[
  \mathcal T(Z)=\mathbb E H Z H=N^{-1}\sum_d q_d W_dZW_d^*,\quad
  \mathcal T(W_e)=b_e W_e,
\]
where \(q_0=0\), and the actual Gaussian theta estimates of 0dbb27fc give
\[
  q_d\ge0,\qquad q_d=\sum_z e^{-2\pi|d+Nz|^2/N}-\mathbf1_{d=0}+O(e^{-cN}),
 \qquad b_e=\tfrac12\Phi_N(e)-N^{-1}+O(e^{-cN}).
\]
The errors are uniform in the finite label cell (a polynomial factor can be absorbed in the exponent). Consequently \(q_d\le C\Phi_N(d)\) globally and for every fixed \(D\) one has \(q_d\ge c_D\Phi_N(d)\) on \(0<|d|_*\le D\sqrt N\), for all sufficiently large \(N\). Both \(N^{-1}\sum\Phi_N(d)\) and \(N^{-1}\sum q_d\) are uniformly bounded. These facts are independent of \(U_N\); the scalar subtraction is not discarded at finite size.

Set
\[
  C(V)=\sum_e\Phi_N(e)|\tau(W_e^* V)|^2,\quad
  A(V)=\mathbb E\tau(H V H V^*)=\tau(\mathcal T(V)V^*),\quad
  F(V)=\|\mathcal T(V)\|_{2,\tau}^2 .
\]
Parseval gives \(\sum_e|\tau(W_e^*V)|^2=1\). Thus
\[
  A(V)=\tfrac12C(V)-N^{-1}+O(e^{-cN}),\qquad
  F(V)=\sum_e b_e^2|\tau(W_e^*V)|^2\le C_0(C(V)+N^{-2}).
\tag{1}
\]
Here \(A(V)\) is real but not assumed nonnegative. Let \(L_V(e,d)=\tau(W_e^*V W_d V^*)\), the unitary Weyl matrix of conjugation. Two independent field copies, and the three genuine Wick pairings of the same frozen field (06a448b2), give exactly
\[
 \begin{split}
 D(V)&=\mathbb E\tau(H H'_m H H'_m)=N^{-1}\sum_{d,e}q_d b_e |L_V(e,d)|^2,\\
 B(V)&=\mathbb E\tau(HH_mHH_m)=D(V)+2\Re\tau[(\mathcal T(V)V^*)^2],\\
 |B(V)-D(V)|&\le2F(V).
 \end{split}\tag{2}
\]
Define the positive narrower input return \(E(V)=N^{-1}\sum q_d\Phi_N(e)|L_V(e,d)|^2\). Since each column has squared norm one,
\[
  D(V)=\tfrac12E(V)-O(N^{-1})+O(e^{-cN}),\quad
  E(V)\le C S_N(V),\quad
  S_N(V)\le C_D E(V)+ C/N + C e^{-c'D^2}.
\tag{3}
\]
The middle inequality is the global Gaussian domination. For the last, retain \(0<|d|_*\le D\sqrt N\) and compare the input Gaussian lower bound with \(q_d\); the omitted zero column contributes only \(\Phi_N(0)^2/N\), since \(L_V(e,0)=\mathbf1_{e=0}\). The other omitted columns cost \(C N^{-1}\sum_{|d|_*>D\sqrt N}\Phi_N(d)\le Ce^{-c'D^2}\) for fixed \(D\ge1\) and all sufficiently large \(N\), by column sums and periodized Gaussian tails. In the first line the explicit signed term is \(-N^{-2}\sum_d q_d\), uniformly \(O(N^{-1})\). Consequently (1)–(3) give 2 iff 1 and 3 implies 1, sending the fixed tail threshold \(D\) to infinity only after the calendar limit.

For random trace tests there is no need to assume uniform integrability of operator norm. A real normalized-HS orthonormal Hermitian coordinate system diagonalizes the field covariance with eigenvalues bounded by \(C/N\). For a fixed trace polynomial in the field and deterministic unitaries, differentiate in each Gaussian coordinate, cyclically combine each marked derivative into a normalized HS inner product, and sum by Parseval: its squared gradient is bounded by \(C_P/N\) times the sum of squared HS norms of products with one mark removed. Normalized Schatten Hölder and the Wick moment bound \(\mathbb E\tau |H|^{2k}\le(2k-1)!! C^k\) imply expectation \(O_P(1/N)\) uniformly in all unitaries. Gaussian Poincaré (or the direct Wick proof in 06a448b2 §2) gives variance \(O_P(1/N)\). Therefore the difference of the mean absolute deviation of each test and the corresponding mean of absolute annealed deviations is at most the random mean absolute centered fluctuation, with expectation \(O_P(N^{-1/2})\); this tends to zero in probability, and on the stated sparse dimension sequences almost surely by Markov and summability. This proves the annealed equivalence in condition 3. Fixed even higher moments of the centered trace polynomial obey \(C_{p,P}N^{-p/2}\) by the finite Wick-chaos argument of 06a448b2 §4, giving all polynomial-horizon maximum statements, also for affine dates with unbounded deterministic offsets.

## 2. A single aperture already controls the other smoothing

Use the positive two-ended Weyl aperture \(S(A,B)\) of ab222a07 §1. Its exact finite symplectic Gaussian Fourier representation proves for arbitrary unitaries
\[
   S(V,I)\le \sqrt{S_N(V) S_N(I)},\qquad S_N(I)=N^{-1}\sum_d\Phi_N(d)^2=O(1).
\tag{4}
\]
There is also a simple exact left-multiplication identity in Weyl coordinates:
\[
 S(V,I)= \sum_k |\tau(W_k^*V)|^2\,c_N(k),
 \qquad c_N(k)=N^{-1}\sum_d\Phi_N(d)\Phi_N(d+k).
\tag{5}
\]
Indeed expand \(V\) in the Weyl basis, so \(V W_d\) has the shifted coefficient vector up to unit phases. For \(|k|_*\le D\sqrt N\), sum over \(d\) in a fixed Planck square about zero, of cardinality \(\asymp N\); both Gaussian factors have a fixed positive lower bound depending on \(D\). Thus \(c_N(k)\ge c_D'>0\) uniformly there. By (4)–(5),
\[
 \sum_{|k|_*\le D\sqrt N}|\tau(W_k^*V)|^2\le C_D\sqrt{S_N(V)}.
\tag{6}
\]
On the complement, \(\sup_{|k|_*>D\sqrt N}\Phi_N(k)\le Ce^{-cD^2}\) for fixed \(D\) at large \(N\); Parseval controls the mass. Hence condition 1 implies calendar mean of \(C(V)\) and \(F(V)\) tends to zero. Equation (2) also gives 1 implies 3.

For every fixed smooth compact, possibly complex \(\nu:\mathbb R^2\to\mathbb C\), set
\[
  \mathcal C_\nu(V)=N^{-1}\sum_{d\in\mathbb Z^2}\nu(d/\sqrt N)W_d V W_d^*.
\]
Its Weyl multiplier is bounded uniformly; outside the fixed Planck square its modulus is at most \(\epsilon_{\nu,D}\to0\) by periodized Poisson summation. From (6),
\[
     \|\mathcal C_\nu(V)\|_{2,\tau}^2\le C_{\nu,D}\sqrt{S_N(V)}+\epsilon_{\nu,D}^2 .
\tag{7}
\]
The argument does not use a signed one-mark trace or semiclassical expansion at **any** time. It is a pointwise finite comparison of positive apertures, followed by normalized mean and two-step tail removal. It works for any deterministic unitary, including highly degenerate spectra.

## 3. Full free shift reduction, including recovery of the original propagator

The proof of ab222a07 §§1–4 now applies on exactly these hypotheses, not just on the original quantized map. To be explicit about its imported interface: only (i) vanishing mean of the two-ended Gaussian aperture \(S_N(U^k)\) and (ii) vanishing mean squared norm of all compact smooth conjugation smoothings \(\mathcal C_\nu(U^k)\) on arbitrary translated intervals are used for dynamical input. We have (i) by condition 1 and (ii) by (7). For any fixed nonzero integer slope and any offset, a progression inside an interval of length \(O(T_N)\) inherits both positive bounds. The exact mixed Gaussian Fourier Cauchy comparison gives the d=2 case of a cyclic shortest-component Wick interval; the Gram purity \(\operatorname{Tr}_{HS}\rho^2\le C S_N(B^*A)/N\), aperture rank \(O(N)\) and exterior compensation of two adjacent free divergences handle every gap d≥3. The d=1 gap uses (7). None require an original map, spectral simplicity or time stationarity of the unitary sequence. The fixed-degree Wick graph, integer Gaussian lattice coordinates, normalized compact-product approximations, and field-moment convergence are distributional properties of the actual same Planck observable, independent of U. Recenter the cyclic seam if first/last colors agree. This gives the full affine-clock free laws in condition 4. For net nonzero powers of V the exact remote-involution trace identity (ab222a07 (9)) and disjoint remote shifts of the atomless half-mass field identify the entire original mixed Haar propagator law. The deterministic estimates are uniform in each interval location, since any contrary intervals form an excluded sequence in condition 1. Quenched polynomial-horizon uniformity and the prescribed-interval almost-sure mode follow through the variance/high-moment argument above. Conversely the free Haar law in condition 4 evaluates both centered moments in condition 3 as zero. This completes the equivalence.

The independent replica version may also be taken as a typical two-field statistic rather than its expectation: the same derivative estimate applies in the direct sum of the two Gaussian coordinate spaces. This is a distinct additional observable, not an independence approximation to the single frozen-field law.

## 4. Necessity of controlling a genuinely two-ended aperture

A sharp counterexample to using only the first test \(A\) is the original finite Weyl translation sequence \(U_N=W_{(a_N,0)}\) with \(a_N=\lfloor\sqrt N\rfloor\), along the same odd dimensions. Up to scalar, \(U_N^m=W_{(m a_N,0)}\). For a fixed Planck width \(D\sqrt N\), lift the first coordinate progression to the line. In a translated interval of \(T\) dates it meets at most \(Ta_N/N+2\) period-cell strips of radius \(D\sqrt N\) about multiples of \(N\); each meets at most \(2D\sqrt N/a_N+2=O_D(1)\) indices. Thus its normalized fraction of short labels is \(O_D(T^{-1}+N^{-1/2})\), uniformly in starting date. Gaussian tails and (1) imply \(A(U_N^m)\) tends to zero in mean absolute on every diverging interval. Nevertheless conjugation by a Weyl translation is diagonal in the entire Weyl basis, so \(S_N(U_N^m)=S_N(I)\) for **every** m; Riemann sums give \(S_N(I)\to\int_{\mathbb R^2} e^{-\pi |x|^2}dx=1\). Equation (2) and the true Gaussian theta profile then give \(B\) tending to \(1/5\), not zero, in mean absolute (since \(D=N^{-1}\sum_d q_d b_d\to\tfrac12\int e^{-5\pi |x|^2/2}dx=1/5\) and \(F\) has vanishing mean). First-order operator decorrelation, even with its actual unitary mixed moment, is insufficient.

For the literal BGS map the independently proven true two-ended Planck return of ed030a9a/06a448b2 supplies condition 1 directly. Thus this universal criterion reduces the whole free-propagation *tracial* conclusion to a single positive geometry/dynamics return, with no premise of random matrix theory. This is independent of the still open N-scaled microscopic eigenphase universality and unheated signed J2. The external literature proposing asymptotic freeness as a quantum-chaos diagnostic is contextual (primary checked note free_shift_primary_context.md); no exhaustive novelty assertion is made.

**Direct sources.** Exact same Planck covariance and one-date law 0dbb27fc, 31159233; 06a448b2 §§2–4 finite Wick/variance; ab222a07 finite mixed aperture and full graph/remote-shift argument (only dynamical inputs as explicitly discharged here). No fresh external theorem other than elementary Gaussian Poincaré already used in that source. This extends the theorem to arbitrary deterministic unitaries using one return and proves a converse.
