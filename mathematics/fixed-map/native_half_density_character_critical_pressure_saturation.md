# Actual half-density first angular character saturates the critical pressure in every N-clock Heisenberg-or-later window

**Scope.** Keep the literal fixed native odd tower N=41^n, zero characteristic, tau=10^-80, actual physical monodromies T_{gamma,N}, without a new averaging parameter. Write p_m=Tr U_N^m, beta_gamma=Tr T_{gamma,N}, d_gamma=least period, B_m=m sum_{d_gamma=m}|beta_gamma|, and the actual normalized half-density angular character

  chi_{N,m}= [m sum_{d_gamma=m} beta_gamma]/B_m.

This is exactly the first circular harmonic of the genuine positive primitive-root law at tilt (1,0) in `native_true_w6_all_polynomial_intensity_measurements.md`; it is not the squared-modulus tilt (2,0), a uniform orbit sample, or an extra random physical phase. Let P=P_F(-log J^u F/2)>0. Then for every fixed a0>0, uniformly in integer M>=a0 N,

  P-O(N^-2+log N/M) <= min_{M<=m<M+N} [-log|chi_{N,m}|/m]
       <= P+O_{a0}(log log N/log N).                                    (1)

Interpret -log 0=+infinity. In particular every full N-clock proportional window contains an actual primitive first angular character of size at least exp[-(P+o(1))m], despite the enormously fast subexponential normalized angular mixing established earlier. The bound also holds in every arbitrarily late N-clock window with the same error. Any proposed uniform estimate |chi_{N,m}|<=poly(N) exp[-(P+epsilon)m] for fixed epsilon>0 fails in each such window once N is large, even if it is claimed only over one fixed proportional N-length band, and even if physical nonlocal integrability is proved. The rate P is the exact threshold, not 0. This is a new dimension-uniform sliding-window pressure saturation consequence of actual TRACE113 and TRACE1237. It does NOT determine |p_m| on the sqrt N scale, does not lower-bound the prescribed canonical band of length N/2, and does not prove signed J2 -> -4/3.

## 1. Quantitative backwards recurrence from the actual logarithmic-time trace bound

A general lemma: for any unitary N by N matrix with p_l=Tr U^l and any r in (0,1), let

  H_r=sum_{l>=1}|p_l| r^l/l,
  E_M=max_{M<=m<M+N}|p_m|.

Then for every M>=1,

  E_M >= N^-1 exp(-2H_r) r^{M+N-1}.                                    (2)

Indeed put K=M+N-1 and q_j=p_{K-j} for all j>=0, where negative powers are legitimate because U is unitary. Let its eigenvalues, with multiplicity, be z_1,...,z_N and put D_-(x)=prod_i(1-z_i^-1 x)=sum_{j=0}^N c_j x^j. For |x|<1,

  Q(x)=sum_{j>=0}q_j x^j=sum_i z_i^K/(1-z_i^-1 x)=A(x)/D_-(x),
  deg A<=N-1.

No Vandermonde inverse or lower separation is used; repeated eigenvalues are allowed. The normalized analytic logarithm of D_- is -sum_l overline(p_l) x^l/l, so on |x|=r, both |D_-| and |D_-^-1| are at most exp(H_r), even for highly crowded spectra. Cauchy yields |c_j|<=exp(H_r) r^-j and if 1/D_-=sum_{l>=0}h_l x^l, |h_l|<=exp(H_r) r^-l. The coefficients a_j of A, for 0<=j<N, satisfy a_j=sum_{i=0}^j c_i q_{j-i}; since all the involved q are in the measured window,

  |a_j| <= (j+1) E_M exp(H_r) r^-j <= N E_M exp(H_r) r^-j.

Consequently

  N=|q_K|=|sum_{j=0}^{N-1}a_j h_{K-j}| <= N² E_M exp(2H_r) r^-K,

proving (2). The generic binomial numerator/denominator bound would instead lose exp(O(N)) at M asymp N, too much to transfer through the actual primitive error. The use of *both* coefficient bounds on the same slowly approaching radius is essential; no inverse determinant bound at the Planck radius is assumed.

Now TRACE113 (`fixed_kick_uniform_trace_bound.md`) proves constants C,A>0 with 1<A<sqrt(3+2sqrt2) and |p_l|<=CA^l simultaneously for all l>=1 and large odd N. Also |p_l|<=N exactly. Set L=floor(log N/(2 log A)), eta=2 log log N, r=exp(-eta/L), for large N. Then

  H_r <= C sum_{l<=L} A^l/l + N sum_{l>L} r^l/l
      <= C' sqrt N + N r^(L+1)/[(L+1)(1-r)]
      <= C' sqrt N + C'' N/[(log N)^2 log log N] =: H_N.

Here L asymp log N, eta/L -> 0, and 1-exp(-eta/L)>=eta/(2L) for large N. In particular H_N=o(N). Equation (2) gives the explicit bound

  E_M >= exp[-log N -2H_N -(eta/L)(M+N-1)].                             (3)

For all M>=a0 N, the right side is at least exp[-epsilon_N M], epsilon_N=O_{a0}(log log N/log N). At M asymp N this is exp(-o(N)), a considerable improvement over an unstructured Turan-type bound. The proof uses the actual uniform trace theorem but not eigenvalue spacing, BGS, any probabilistic law, nor any determinant bound at a microscopic radius. More generally the o(N) conclusion on proportional windows follows already from normalized fixed-clock traces tending to zero, by first fixing r<1, using dominated convergence on H_r/N, and then taking r arbitrarily close to one; the quantitative uniform exponent here comes from the actual TRACE113.

## 2. Transfer to actual half-density angular character and exact lower exponent

TRACE1237 (`native_exact_pure_primitive_zero_divisor_sharp_count.md`) proves, uniformly in all m>=1 and large N,

  |p_m - m sum_{d_gamma=m} beta_gamma|<= C min(1,N exp(-c m)).          (4)

This is the actual signed repeat estimate, including the delicate double lap, not a phase-averaged or absolute repeat bound. Select m in [M,M+N-1] attaining E_M. Since M>=a0 N, (3) and (4) yield, for all large N uniformly in M,

  |m sum_{d_gamma=m} beta_gamma| >= (1/2) exp(-epsilon_N M).

The proof is the direct comparison C N exp(-c m)/exp(-epsilon_N M)<= C N exp[-(c-epsilon_N)M] ->0. Native ground comparison of TRACE1223 together with the half-potential pressure partition gives fixed C'>0 (uniform sufficiently large m,N)

  C'^-1 exp(Pm-C'm/N²)<=B_m<=C' exp(Pm+C'm/N²).                        (5)

To check the lower bound in (5), the classical proper-repeat total rooted weight is O(1), so the genuine primitive-root half-weight sum is comparable to exp(Pm); the W6 ground eigenvalue has the two-sided exp(±Cm/N²) comparison, and transverse trace is at most its size times C (.175)^m, so cannot cancel it for large m. This argument is valid also at clocks far later than N, since the modulus comparison retains m/N² rather than assuming it tends to zero.

At the selected m, (5) gives

  -log|chi_{N,m}|/m <= P+C'/N²+epsilon_N M/m+log(2C')/m,

while at every m in the window, (4) and |p_m|<=N give -log|chi_{N,m}|/m >= P-C'/N²-log[C'(N+C)]/m. This proves (1), including zero values and all late windows. A full N-clock band cannot be enlarged in logical scope to a shorter (N/2-clock) band: for the uniform N-clock spectrum, p_m=0 whenever N does not divide m, including the complete canonical (5N/4,7N/4) band. This comparator also meets the strongest possible fixed-clock prefix and has simple spectrum. It is not the native map. The length-N requirement is sharp for this inference even on uniform-macroscopic spectra.

## 3. Why high-frequency transfer cancellation does not yet solve the canonical signed complement

The prior actual physical angular/real roof theorem `native_true_w6_all_polynomial_intensity_measurements.md`, equation (2), uses the four-leg physical temporal map, phase winding from symplectic area, almost-Lipschitz physical roofs, and a normalized Gibbs transfer estimate. At the literal half-density tilt (1,0), frequency B=2pi N and m~N, its bound has the form C exp[-c m/(2+B)^kappa], e.g. kappa=10^-52 with the stated strict margin. This is a strong normalized result but B_m~exp(Pm) makes it insufficient for actual trace size sqrt N. Equation (1) now proves a complementary sharp saturation necessary for *any* improvement to a uniformly exponential angular character bound: rate strictly larger than P is impossible even at finite proportional clocks of width N. In particular a generic uniform contraction theorem for high-frequency transfer, even if applicable to the physical action with its nontrivial line-bundle connection, would have to work at the correct pressure normalization. The leading physical scalar action cannot silently be treated as a globally real roof: the earlier physical theorem uses a Markov trivialization and curvature-induced rectangle area; the present argument requires only its exact angular character readout.

At the critical exponent P, the still missing polynomial-scale prefactor and its cross-clock distribution are exactly what is needed for the signed pair statistic. TRACE1237 and TRACE2279 imply the full canonical energy is, with exponentially small trace-family error,

  V_N=N^-2 sum_m w(m/N) B_m² |chi_{N,m}|² + o(1),  J_{2,N}=V_N-4+o(1).

Thus the required 8/3 limit corresponds to the weighted aggregate of the characters on their critical exponential scale, not simply positive angular equidistribution. Our pressure saturation does not estimate this aggregate or J2. The exact trace-family zero-divisor assertion of TRACE1237 already obstructs overcritical damping as m tends to infinity at one fixed N. The additional result here is the dimension-uniform bound in *every* N-consecutive window down to any fixed positive multiple of N, obtained by combining short-time physical trace bounds and two-sided fixed-radius determinant controls before any Planck-radius claim.

Primary contextual source: F. Faure and M. Tsujii, *Prequantum transfer operator for symplectic Anosov diffeomorphism*, Astérisque 375 (2015), arXiv:1206.0282, Theorems 1.35, 1.38, 1.69, §§11–12, already checked in native TRACE765. Their outer spectral band is separated from inner resonances and is the quantum operator in their quantization. It is not a cancellation theorem for the literal fixed midpoint quantization at the local eigenangle-spacing scale. This work does not transfer their distinct quantization or assume that a symbolic norm estimate is a trace estimate at its physical dimension. The finite rational recurrence argument proves the critical ceiling directly from the actual native trace formula.
