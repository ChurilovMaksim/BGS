# The whole Heisenberg energy, normalized pair collapse, and literal composite excess

Use the native odd-dimensional matrices \(U_N(t)=e^{iNtA_N}M_N\), normalized power traces \(p_m\), squared tent \(w(x)=16(1-4|x-3/2|)_+^2\), and original \(V_N=\sum_{m\ge1}w(m/N)|p_m|^2\).

* **Literal physical result:** for every odd \(N\le10^{40}\) divisible by at least four distinct primes, at \(t=10^{-80}\), the whole, unmasked \(V_N>4.30\). This includes **more than 17.2 percent of all odd dimensions** in \([10^{39},10^{40}]\). The lower bound grows like \(N/r\) for short bare period \(r\).
* **Density-one varying-coupling theorem:** there is one relative-density-one set of odd \(N\) on which, uniformly for \(|t_N|\le N^{-7/4}\), the entire physical Heisenberg clock-energy measure on any compact range is close in total variation, after the normalization below, to the bare energy on the same integer clocks. In macroscopic clock coordinates these normalized measures converge vaguely to Lebesgue measure. On the microscopic spectral side, the normalized full ordered pair-difference measure converges vaguely to one atom at zero, even after excluding identical labels. In particular
\[
 V_N=(8/3+o(1))D_N\longrightarrow\infty,\qquad
 D_N=N^{-1}\sum_{a=0}^{r-1} c_a^2,\quad r=\operatorname{ord}_N S,
\]
where \(c_a\) are the exact multiplicities of the bare rotated \(r\)-grid. The same holds for the coupling envelope multiplied by \(\exp((\log N)^\eta)\) for some \(\eta>0\). None of these asymptotic couplings is fixed. The native fixed-coupling sine limit and its unmasked signed cancellation remain open.

## 1. Transporting both the clock energy and the physical pair measure

Consider any \(N\) source points on a translate of the \(r\)-grid, with multiplicities \(c_a\), \(c_*=\max c_a\), \(D=N^{-1}\sum c_a^2\), \(R=r/N\). Move each point along a shortest oriented arc of length \(|d_j|\) in turns, allowing ties and seam crossings. Define \(\rho^2=N\sum d_j^2\) and let \(H\) be the sum of the signed arc indicators almost everywhere on the circle. Then
\[
 \int |H|^2\le c_*(3\rho+2R\rho^2)=:E_H.                    \tag{1}
\]
Indeed discard the nonpositive cross term between the two orientations and use the reversed circle for negative arcs. Two positive arcs of length at most one half meeting on a set of positive length have one start in the other's closed forward arc. This covers coincident start sites (assign the unordered pair to either arc in this case). The overlap of any pair assigned to arc \(j\) is at most \(|d_j|\), and its number of possible partners is at most \(c_*(1+r|d_j|)\), because the starts lie on the source mesh. Expanding the square, then summing both orientation classes gives (1) by \(\sum |d_j|\le\rho\). No target crowding hypothesis is used.

Writing \(p'_m,p_m^0\) for target/source normalized traces, integration on these same arcs gives \(p'_m-p_m^0=(2\pi i m/N)\int e^{2\pi imx}H(x)dx\). Consequently for every \(b>0\),
\[
 \sum_{1\le m\le bN}|p'_m-p_m^0|^2\le(2\pi b)^2 E_H.            \tag{2}
\]
The bare energies are \(r\)-periodic, with one full period-sum \(R D\) by finite Parseval. Hence their sum on the same range is at most \((b+R)D\). Cauchy--Schwarz and (2) give the full TV estimate
\[
 {1\over D}\sum_{1\le m\le bN}\big||p'_m|^2-|p_m^0|^2\big|
 \le 4\pi b\sqrt{(b+R)E_H/D}+(2\pi b)^2 E_H/D.                \tag{3}
\]
For \(R\to0\), the bare measure \(D^{-1}\sum_{m\ge1}|p_m^0|^2\delta_{m/N}\) converges vaguely to Lebesgue measure on \([0,\infty)\): for each residue the shifted Riemann sum with mesh \(R\) converges uniformly in the shift, and the nonnegative residue weights divided by \(R D\) sum to one. In particular no pointwise estimate summed over \(N\) errors enters (3).

For the microscopic statement write \(\nu'=N^{-1}\sum_{i,j,\ell}\delta_{N(\theta_i'-\theta_j'+\ell)}\), where \(\ell\in\mathbb Z\). Let \(C_L'(x),C_L^0(x)\) count points in \((x,x+L/N]\). Their difference is the difference of the flux at the two endpoints (up to sign). Thus its squared \(L^2(dx)\)-norm is at most \(4E_H\), and for fixed \(L>0\) and \(LR<1\), \(\|C_L^0\|_2^2=LD\) by disjoint sites. Therefore for \(E_H/D\to0\) and \(R\to0\),
\[
 D^{-1}\int(L-|u|)_+\,d\nu'(u)
 = D^{-1}\int |C_L'(x)|^2 dx\longrightarrow L .
\]
This triangular identity follows by integrating the intersection lengths of the window translates, including wraparound. It holds for every fixed \(L\) once \(2L<N\). These identities imply vague convergence of \(\nu'/D\) to \(\delta_0\): larger tents bound compact masses; the measures are even and continuous compactly supported even polygonal functions are linear combinations of centered tents, hence dense among even tests. If \(D\to\infty\), deleting the \(i=j\) pairs does not change the local limit: on any fixed compact their measure is exactly \(\delta_0/D\) eventually. More generally the normalized mixed second moment of any two fixed finite interval windows about the same uniform origin tends to their overlap length, via the same two \(L^2\) comparisons.

## 2. Applying the inequality to actual nonlinear spectra

Use the native odd-modulus Weil and orbital facts proved in [Fejér all-odd void](fejer_all_odd_void_20261129.md). Raw Weyl covariance makes \(M_N^r\) a scalar and \(|\operatorname{Tr}M_N^m|^2=\#\ker(S^m-I\bmod N)\). In the integer-quadratic-ring coordinates \(S^m-I\) acts by a scalar integer times a unit at every odd modulus: for \(E=1+\sqrt2\) use \(E^{2m}-1=E^m(E^m-E^{-m})\); \(2,\sqrt2,E\) are units there. In particular put \(g_m\) equal to the gcd of this integer coefficient with \(N\) (use \(g_0=N\)); then the trace modulus is \(g_m\), and for each \(d\mid N\), \(d\mid g_m\) exactly when \(r_d=\operatorname{ord}_d S\) divides \(m\), with \(r_1=1\). Finite Fourier inversion of the rotated-grid multiplicities gives
\[
 {r c_*\over N}\le {1\over N}\sum_{m=0}^{r-1}g_m
 ={1\over N}\sum_{d\mid N}\varphi(d)\,{r\over r_d}\le d(N)^2,       \tag{4}
\]
where \(d(N)\) denotes the divisor count. Indeed lifting through each existing prime power costs at most the added power of \(p\); adding a new power \(p^a\) costs at most \(p^{a-1}(p+1)\). Taking least common multiples thus gives \(r/r_d\le(N/d)\prod_{p\mid N/d}(1+1/p)\le(N/d)d(N)\). Sum \(\varphi(d)/d\le1\) over divisors. By Cauchy \(D\ge N/r\); consequently \(c_*/D\le d(N)^2\).

Let \(s=N|t_N|\), \(C=6/5\). The cited native Fejér filter gives an actual unitary conjugate of \(U_N(t_N)\) at normalized Hilbert--Schmidt distance \(\epsilon\) from \(M_N\), with
\[
 \epsilon\le C\sqrt{24}(s+Cs^2)\sqrt{B/r}
       +C^2\sqrt{12}\,s^2\sqrt{r/B},\qquad 1\le B\le r/2 .
\]
For \(s\to0\) and \(r\to\infty\) use \(B=\max(1,\lceil sr\rceil)\). Thus \(N\epsilon\ll N s/\sqrt r+N s^{3/2}\), including \(sr<1\). Spectral-overlap squared and the doubly stochastic matching argument give a permutation with mean-square chordal distance \(\le\epsilon^2\); in shortest turns \(4|d_j|\le2|\sin\pi d_j|\), so \(\rho\le N\epsilon/4\). These are the original nonlinear spectra.

The only order-growth theorem used externally is P. Kurlberg and Z. Rudnick, [On quantum ergodicity for linear maps of the torus](https://arxiv.org/abs/math/9910145), Commun. Math. Phys. 222 (2001), 201–227, §7 Theorem 17 ([author PDF p.26](https://people.kth.se/~kurlberg/eprints/catmap2.pdf#page=26)). For the fixed hyperbolic integer matrix \(S\) it gives \(r\gg\sqrt N\exp((\log N)^\delta)\) on a density-one set, for some \(\delta>0\); the density-one set is still relative density one within odds. Thus for \(0<\eta<\min(\delta,1)\) and \(|t_N|\le N^{-7/4}\exp((\log N)^\eta)\), \(\rho\) goes to zero faster than any reciprocal power of \(\log N\). Also \(d(N)\le(\log N)^2\) on a relative-density-one set: \(\sum_{n\le x}d(n)\le x(1+\log x)\) and Markov on dyadic blocks suffice. Equations (1) and (4) yield \(E_H/D=o(1)\) there because \(R\le4/3\).

Finally \(r/N\to0\) on a relative-density-one set, already a consequence of the native all-odd period results: if \(k=\omega(N)\), the even annihilating local periods \(p^{a-1}(p-\chi_p)\) give
\[
 R\le 2^{1-k}\prod_{p\mid N}(1+1/p)\le2(2/3)^k.                  \tag{5}
\]
Here \(\chi_p=(2/p)\); the actual local period need not itself be even. For completeness, \(k\to\infty\) in density: for finitely many odd primes, divisibility frequencies over odd integers are exactly the independent Bernoulli frequencies in the limiting complete residue system. The mean \(\sum1/p\) grows unboundedly over these finite sets and their variance is at most the mean; Chebyshev proves the assertion. Taking the intersection of these density-one sets (with diagonal selection for \(R\to0\)) proves the varying-coupling outcome by §1. The prior [all-dimension density-one empty law](all_dimensions_density_one_20261130.md) controls weak local probabilities; [resolved Pell energy](pell_resolved_trace_energy.md) uses special Pell dimensions. Neither weak emptiness nor the [bare fixed-prime-tower comb of TRACE1157](general_prime_tower_full_pair_comb.md) transfers second moments by itself.

## 3. Literal positive excess at a macroscopic population of composite dimensions

For \(N\le10^{39}\) direct comparison has \(N\epsilon\le C\,10^{-80}N^2\le.012\). For \(10^{39}<N\le10^{40}\), \(N^2\mid|\det(S^r-I)|<(3+2\sqrt2)^r<6^r\); since \(6^{100}<10^{78}\), \(r>100\). Use \(B=1\) with its sharper exact constant: the zero orbital average obeys \(\|A_0\|_2\le C\sqrt{12/r}\) because each of the 32 true Weyl labels has period at least \(r/12\). The same Fejér cohomological primitive has \(\|G\|_2\le C\sqrt{12r}/2\). For a direct Duhamel bound, write \(G'=MGM^*=G-A+A_0\); the curve \(Z(u)=e^{-iuG}e^{iuA}e^{iuG'}\) has \(Z(0)=I\). By differentiating and using unitary invariance,
\(\|Z'(u)\|_2\le\|A_0\|_2+|u|\|[A,G']\|_2\le\|A_0\|_2+2|u|C\|G\|_2\).
Indeed after multiplying on the left by \(e^{iuG}\) and on the right by \(e^{-iuG'}e^{-iuA}\) the derivative is \(i(-G+A+e^{iuA}G'e^{-iuA})\). Thus the conjugated one-step comparison obeys \(\epsilon\le s\|A_0\|_2+s^2 C\|G\|_2\). With \(Ns\le1\), \(s\le10^{-40}\), and \(r\le4N/3\), this gives \(N\epsilon<.416\).

For every exact scalar clock \(m=jr\) in the genuine band, telescoping yields
\[
 |p_{jr}|\ge1-\tfrac12(7N\epsilon/4)^2>0.735 .
\]
This uses \(2-2\mathop{\rm Re}\operatorname{tr}(\omega^{-j}U^{jr})=\|\omega^{-j}U^{jr}-I\|_2^2\), with \(M^r=\omega I\). Dropping other clocks is a lower bound for the original sum of nonnegative terms. If \(k\ge4\), (5) with the actual four smallest odd primes implies \(R\le(4/3)(6/5)(8/7)(12/11)/8<1/4\); each further factor only decreases the bound. The two consecutive scalar clocks bracketing the peak \(3/2\) (use the peak and its right neighbor if exact) have offsets \(x,R-x\). Convexity of \(z\mapsto16(1-4z)_+^2\) on \(z\ge0\) gives total weight at least \(32(1-2R)^2\ge8\). Therefore \(V_N>8(.735)^2>4.30\). Shifted lattice quadrature for this weight of total variation 32 gives also \(V_N\ge(.735)^2((8/3)/R-32)\), useful for short periods.

Here is a conservative count, not a prime-density or equidistribution conjecture. Let \(P\) be the 25,996 odd primes up to 300,000, \(W=(10^{40}-10^{39})/2\). In the indicated interval there are \(W\) odd integers; the count divisible by any product \(d\) of distinct primes from \(P\) differs from \(W/d\) by at most one. If \(b\) prime divisors from \(P\) occur, then
\[
 {\bf1}_{b\ge4}\ge\sum_{j=4}^9(-1)^{j-4}{j-1\choose3}{b\choose j}.
\]
Indeed differentiate the probability of at least four successes in \(b\) independent Bernoulli trials of parameter \(z\): its derivative is \(4{b\choose4}z^3(1-z)^{b-4}\). The degree-five Taylor truncation of the final power on \([0,1]\) is a lower bound by Taylor's remainder (exact if \(b-4\le5\)); integrate to 1. The claim is trivial for \(b<4\). The averaged right-hand side is at least \(\sum_{j=4}^9(-1)^{j-4}{j-1\choose3} e_j(1/p:p\in P)-W^{-1}\sum_{j=4}^9{j-1\choose3}{25996\choose j}>0.172\), by exact integer outward rounding in the companion replay. This concerns all odd integers, not just primes in the interval. Positivity on a finite population, however large, cannot be continued to infinitely many fixed-kick dimensions.

**Trust boundaries.** The divisor estimate and counting replay are finite controls. The Lean file checks finite rational margins and combinatorial algebra only, not the analytic transport theorem, the order-density input, the fixed-map limit, or the whole paper. The peak and density conclusions concern the original full observable, not an independently randomized ensemble.
