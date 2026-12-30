# Actual operator escape of the whole critical relative code, and the sole invariant return budgets at all thermal apertures

This is not a trace-amplitude restatement. Let Q=U_N tensor conjugate U_M for the literal fixed map at any two original odd N≥M→∞, D=NM. Let E≥0 be the **untwirled** relative Gaussian observable of the all-level thermal ladder and coherence theorem (exact source 51685946213bd244b3b3f17c5fce53fcb67cf81f191d6e8410fec720d3fa67c0), for any γ>0 with γ≥π(N−M)/(2NM). Write
\[
  Y(m)=\frac{\mathrm{Tr}(E Q^m E Q^{-m})}{\mathrm{Tr}(E^2)},\qquad
  B=\frac{(\mathrm{Tr}E)^2}{D\,\mathrm{Tr}E^2}
       +{\bf1}_{N=M}\frac{(1-\mathrm{Tr}E/D)^2}
           {(1-1/D)\mathrm{Tr}E^2}.
\]
The two terms are the squared normalized Hilbert--Schmidt projections of E onto the scalar operator and, only at equality, the centered invariant Bell projector. Always 0≤Y(m)≤1 (squared overlap of two positive apertures, via their square roots). For **all** dimension and aperture sequences and T→∞,
\[
   \sup_{A\in\mathbb Z}\ \frac1T\sum_{m=A+1}^{A+T}|Y(m)-B|^2\ \longrightarrow 0. \tag{1}
\]
The corresponding spectral measure of unitary Ad Q on the vector E/||E||HS, after removing the exact submeasure Bδ₀, has vanishing maximal mass on shrinking arcs. No identification of every exact invariant of Ad Q is claimed: (1) is about its *weight on this actual observable*.

**Physical code consequence.** At unequal levels, K=N−M, take the exact critical range projection P (rank K at all large levels). Then
\[
 \sup_A\frac1T\sum_{m=A+1}^{A+T}\frac{\|P Q^m P\|_{\rm HS}^2}{K}\ \to 0.
 \tag{2}
\]
There are no intra-code phase cancellations in this positive return. If K→∞ the left side is O(1/min(T,log(2+min(K,M)))) (in addition to an exponentially small projection replacement error). At bounded K its limit still vanishes; in particular each of the finitely many singular values vanishes in density on arbitrary long translated intervals. For growing rank, (2) bounds the *fraction* of retained singular directions, not necessarily the worst one. Across the equal-level Planck aperture γ=c/N or any γ→0 with γN²→∞, (1) in fact gives vanishing first moment of the full unmeasured soft-aperture return itself; no intermediate measurements or random kicks. This excludes a persistent positive fraction of coherent aperture modes in this experiment, not the native V_N value or the whole complementary transfer gap. No uniformization is claimed for (1)–(2).

## 1. Reciprocal-scale tangent transfer for the actual unmeasured single-level Weyl matrix

For any odd n write W_d for ordinary Weyls of the zero fibre; choose J a symplectic quarter-turn so conjugation by W_t translates symbols by Jt/n. Let
\[
 M_m(e,d)=\operatorname{tr}_n(W_e^* U_n^m W_d U_n^{-m}),\quad
 a(x)=e^{-\pi |x|^2/2},\quad
 H_{n,r}(m)=r^{-2}\sum_{d,e\in\mathbb Z^2} a(d/r)a(e/r)|M_m(e,d)|^2 .
\]
This is a nonnegative Gaussian-weighted overlap of the actual unitary matrix on the full HS space, with aliases retained. If r→∞, s=n/r→∞, with no side of sqrt(n) excluded, then for every fixed m
\[
 H_{n,r}(m)-\int_{\mathbb T^2}\frac{2}{\lambda_m(x)+\lambda_m(x)^{-1}}\,dx \longrightarrow 0.
 \tag{3}
\]
Here λ_m is the larger singular value of the physical m-step derivative in the ordinary canonical torus axes (use the inverse pullback if required by the Heisenberg convention; its integral is identical by area preservation). The convergence error is O((min(r,s))^{-c}) uniformly for |m|≤c' log(min(r,s)), for some positive map-dependent c,c'. The integral is O(exp(−c₁|m|)) by the actual uniform hyperbolicity, since a unit vector in the unstable cone expands ≥cλ^{|m|}; for inverse time use area preservation/inversion. Thus (3) is a positive, genuinely unmeasured double-ended return input through a logarithmic corridor, **not** decay under a repeatedly monitored path.

Here are details around the potentially singular reciprocal scales. The one-character HS Egorov estimate with cubic frequency cost is already proved in TRACE2484 §1 (f1cff891090c7c940b6b898d8784211a9755c5afaf48642e29647883a2c07667); we give the norm check for clarity rather than claim this ingredient as new. Its Planck-weighted one-ended matrix elements are not the two-ended tangent overlap (3). For every fixed B≥1 and |d|≤B sqrt(n), ordinary Weyl Egorov in normalized HS gives
\[
 \|\operatorname{Ad}_{U_n^m} W_d-\operatorname{Op}_n(e(d\cdot g_m(x)))\|_{2,n}
 \le C(1+B)^C e^{C|m|}n^{-1/2},\qquad e(u)=\exp(2\pi i u).
 \tag{4}
\]
The area-preserving map g_m is the actual pullback in the ordinary-symbol gauge of TRACE2218. To justify the improved growing-symbol exponent without using a fixed-symbol operator-norm estimate outside its scope, note that primitive adjoint and inverse bare steps implement ordinary metaplectic relabeling exactly. For a symbol v, normalized Weyl orthogonality and Cauchy--Schwarz **inside each alias class** give for fixed integer b>2
\[
 \|\operatorname{Op}_n v\|_{2,n}\le C_b(\|v\|_2+n^{-b}\|v\|_{H^b}).
\]
Indeed sum the inverse weights (1+|k|/n)^{-2b} over k in one residue; they are uniformly summable. During the kick with finite corrected Fourier support, the difference between the finite Weyl commutator generator and the classical generator on Fourier k, after the fixed-frequency shift by a, has coefficient bounded by C n^{-2}|a|³ |k|³ using |sin z−z|≤C|z|³, with the ordinary half phases before aliasing. Thus the remainder in normalized HS is bounded by C n^{-2}(||v||H³+n^{-b}||v||H^{3+b}). This is the same literal normalization/actual symbol as the fixed-test proof in TRACE2218 §2. Along finite forward or inverse classical prefixes, the pullback of a single e_d has each fixed Sobolev norm of order j bounded by C_j exp(C_j|m|)(1+|d|)^j, by smoothness of the maps on a compact torus and iteration of a fixed C^j norm bound on composition; this includes intermediate times inside one kick. Duhamel using unitary invariance of normalized HS and telescoping gives (4), for negative and positive m; n^{-b}(1+|d|)^b is harmless for the stated scale with its polynomial B loss. This estimates the *shorter* of two dual observations, never a semiclassical commutator of two independently high-frequency symbols.

The exact DFT of the periodized e-Gaussian is
\[
 \sum_{z\in\mathbb Z²} a((e+nz)/r)
   =\sum_{t\in\mathbb Z²} 2s^{-2} e^{-2\pi |t/s|^2} e(\omega(t,e)/n).
\]
Here the letter e in the argument on the right denotes the exponential, the integer vector in ω is its index. The formula is ordinary two-dimensional Gaussian Poisson summation, unaffected by the quarter-turn. Parseval for actual Weyl coefficients now gives H as r^{-2} times the sum over d,t of a(d/r)·2s^{-2}exp(−2π|t/s|²) times the normalized trace
\[
 Z(d,t)=\mathrm{tr}_n[V^* W_t V W_t^*],\qquad V=U_n^m W_d U_n^{-m}.
 \tag{5}
\]
Conjugating (5) or reversing the symplectic orientation does not change the Gaussian sum. Its absolute value is ≤1. Restrict |d|≤Br, |t|≤Bs; outside this box the loss is O(exp(−cB²)) uniformly for r,s≥1, by the Gaussian grid bounds.

If r≤s then |d|≤B sqrt(n); replace V by the single symbol in (4). The other V is conjugated by W_t, so it is replaced by the exact translate of the *same* symbol, not a second high-complexity composition. Trace products have o(1) alias error uniformly: after truncating at |k|<n/3 the normalized tracial inner product agrees exactly with classical integration, and each high-frequency tail in HS or L² costs C n^{-b}||v||H^b≤C(1+B)^C e^{C|m|} n^{-b/2} by the preceding alias bound. The translate has identical Sobolev norms. The HS approximation error for the product costs at most 2ε+ε² by Cauchy--Schwarz since the exact V is unitary. Consequently (5) is, up to O((1+B)^C e^{C|m|}n^{-1/2}), the classical average of e(d·[g_m(x+Jt/n)−g_m(x)]). Taylor on local lifts changes this by O((1+B)^C e^{C|m|}/r) into the average of e((d/r)·Dg_m(x)J(t/s)). One may use the global periodic lift with its linear part; the second derivative has an exponential bound. If s≤r instead conjugate the whole trace by U_n^{-m} and cycle it: (5) becomes the complex conjugate of tr[(V')* W_d V' W_d*], V'=U_n^{-m}W_t U_n^{m}. Now |t|≤B sqrt(n), and the identical argument gives the phase −(t/s)·Dg_{−m}(y)J(d/r), error O((1+B)^C e^{C|m|}(n^{-1/2}+s^{-1})). This is the same integrated phase after y=g_m(x), since for a real det-one 2×2 matrix A one has A^{-1}J=JA^T. Reciprocal exchange is necessary when r≫sqrt(n); simply applying a high-frequency Egorov estimate to d throughout would not be justified.

The remaining grid sums in d/r,t/s converge to the integrals with meshes 1/r,1/s. On the bounded cutoff box the Riemann error (including its edges) is at most C(1+B)^C e^{C|m|}(r^{-1}+s^{-1}), by the first derivatives and the fixed dimension; first truncating in centered squares or smoothing their edges gives the same estimate, and Gaussian tails remain O(exp(−cB²)). Integrate the normalized Fourier Gaussian 2exp(−2π|y|²) in y first. Its transform at J^T Dg_m(x)^T z is exp(−π|Dg_m(x)^T z|²/2). The remaining z-Gaussian integral is 2/sqrt(det(I+Dg_m Dg_m^T))=2/(λ+λ^{-1}). This proves (3). Taking B a sufficiently large multiple of sqrt(log(2+min(r,s))) and |m|≤c'log(min(r,s)) proves the asserted power error after choosing c' small. In particular the sum of H_{n,r}(m) on that corridor is bounded by a constant independent of r,n; bounded scales may be absorbed into the constants.

## 2. Transfer to physical operator returns

In the Weyl basis the Fourier weights of E are a(d/r)/C_γ with r=sqrt(π/(2γ)). By ordinary factorization of the two physical traces, changing e to −e if needed, Cauchy--Schwarz gives
\[
  0\le Y(m)\le
   \frac{D\,r^2}{C_γ^2\ \mathrm{Tr}E^2}
        \sqrt{ H_{N,r}(m) H_{M,r}(m)} . \tag{6}
\]
No comparison of the two signed sums term by term is used. Assume first γ→0 and γM²→∞, so r→∞ and M/r→∞. In the exact HS norm of E, T_d and T_e have zero overlap unless d≡e modulo L=lcm(N,M), and on the same residue T_d=T_e: the signed multiplication change by a period is a unit half-phase with integer exponent κ=K/gcd(N,M) even (equal-level conjugation has no sign). Consequently
\[
 \mathrm{Tr}E^2= D C_γ^{-2}\sum_{d,e\equiv d\,(L)}a(d/r)a(e/r)
               =(1+o(1))D r²/C_γ² .
\]
Indeed unaliased terms sum to r²(1+O(exp(−c r²))) by Poisson summation; each nonzero offset Lz costs ≤C r² exp(−c L²|z|²/r²) by completing squares, with L≥M≫r. Simpler still, the exact positive diagonal terms alone give D r²/(C_γ² Tr E²)≤C when r≥1; the asymptotic is needed only for discussing B. Similarly Tr E=(1+o(1))D/C_γ, and C_γ∼2r². Hence B→0, including the Bell term at equality since D/r²→∞.

Taking H a sufficiently small constant times log(min(r,M/r)), (3) and (6) show sum_{|k|≤H}Y(k)≤C. For σ the spectral measure of the unit HS observable E/||E||HS under Ad Q, its kth coefficient is exactly Y(k). Since Y(k)≥0 for every clock, the shifted Fejér argument applies directly to **first** moments: twice the Fejér weights of order 2T majorize indicators on the desired interval, and the kernel is positive after removing the e(Ax) phase. Its integral is O(T/min(T,H)) by the arc bound from short Fourier coefficients of σ and the usual summable inverse-square Fejér tails (see the scalar theorem §3). Thus uniformly in A,
\[
 \frac1T\sum_{m=A+1}^{A+T} Y(m)
     \le \frac C{\min(T,\,1+\log(\min(r,M/r)))} . \tag{7}
\]
This proves (1) in this regime because 0≤Y≤1 and B→0. It also gives the shrinking-arc conclusion. At growing K and γ=γ_* one has r²=D/K≥M and (M/r)²=KM/(M+K)≥min(M,K)/2, proving the claimed rate in (2), after the replacement described below.

For completeness here are the other two regimes, essential for (1).

* Broad γ bounded below. Pass to any subsequence with γ→γ₀∈(0,∞] (at infinity only d=0 survives). E has uniformly summable normalized Fourier coefficients with tails vanishing uniformly, Tr E²/D is bounded below, and fixed distinct T_d are eventually trace-orthonormal. The scalar projection term in B has limit 1/(sum_d exp(−2γ₀|d|²)); the Bell term, when present, vanishes in this regime. At each fixed m, the two normalized physical traces tr_n(W_e^* U_n^m W_d U_n^{-m}) at the two levels both tend to the same classical ordinary Fourier transfer matrix entry ∫conj(e_e(x)) e_d(g_m(x))dx by fixed-time Egorov and orthogonality. Therefore Y(m) has the limit of their squared moduli averaged with weights proportional to exp(−γ₀(|d|²+|e|²)), denominator sum exp(−2γ₀|d|²); no squaring of a signed angular average is being asserted. The d=e=0 term is precisely the scalar fraction just stated. For any nonzero d or e the classical coefficient tends to zero as |m|→∞ by area mixing, with exact zero if just one index is zero. Dominated convergence proves decay after subtracting the scalar term. Hence every limiting spectral measure with the B atom removed is atomless.

* γ→0 and γM² bounded. At unequal levels this forces K to be fixed along a further subsequence, since KM/(M+K)≤2γM²/π. Also θ=γ/γ_* belongs to a compact interval [1,Θ]. The exact thermal columns in 51685946 §4 are finite selections of smoothly sampled sections, with polynomial-in-shell norm bounds and geometrically small trace-norm tails. For any fixed pair of columns the matrix element of Q^m converges at fixed m after the single common phase rotation to the corresponding matrix element of the fixed-degree prequantum unitary P_K, by the previously checked noncoprime extension of TRACE2481. Squared moduli are independent of this phase. In the exact numerator of Y(m) expand both E by (5) of that source: all terms are positive coefficients times |<w_i,Q^m w_j>|². Along a subsequence θ→θ₀, their finite/l¹ truncation gives the analogous continuum squared coefficients divided by their value at m=0. The denominator stays bounded below because the ground Gram is nonsingular and its positive coefficient is bounded away from zero. The limiting nonzero-degree prequantum smooth coefficients decay exponentially in |m| for each fixed pair, as proved in TRACE2481, and all tails are summably dominated by the polynomial shell estimates, so the resulting limiting spectral measure is atomless. B→0, since the total trace is bounded, Tr E² bounded below and D→∞. In particular a finite nonzero-K code cannot retain a fixed positive mean return.

  At N=M use instead the exact positive eigenbasis expansion E=sum_v e_v |W_v><W_v| (unit HS Weyls), with e_0=1 and for bounded γN² the centered e_v converging in l¹ to a_v=exp(−π²|v|²/t) along t=lim γN², including the delta at t=0. Expand both E as before. Fixed m yields the classical mixture of squared matrix coefficients for the constant/nonconstant Weyl characters, denominator sum a_v². The v=w=0 term is 1/sum a_v², the limiting B since the scalar fraction vanishes; mixed terms with exactly one zero are zero even at finite N by unitality. All other terms tend to zero as |m|→∞ by mixing, with summable domination. Therefore the remaining limiting measure has no atoms. At t=0 the centered residual measure has mass tending to zero.

In each regime positivity of σ−Bδ₀ follows from the indicated exact orthogonal invariant HS directions, so atomlessness of its subsequential weak limits gives the uniform shrinking-arc and arbitrary-start squared-average assertions as in the scalar theorem §3. These three cases exhaust all possible sequences by subsequence extraction. Finally, at critical unequal levels E=(1/2)P+O(exp(−cD/K))P in operator norm by the uniform rank and Gram theorem; Cauchy--Schwarz in HS against the two K-rank tests gives uniformly in m
\[
 \big|Y(m)-K^{-1}\|P Q^m P\|_{\rm HS}^2\big| \le C e^{-cD/K}.
\]
For bounded K, (1) and B→0 suffice for (2) by Cauchy--Schwarz. This result rules out positive *mean code survival*, not merely scalar phase alignment, but does not estimate an unselected native signed pair sum, pointwise Heisenberg survival, or an arbitrary initial code chosen after seeing Q.

**Dependencies and boundaries.** 51685946 for the all-gcd exact relative spectral algebra, thermal column sampling and Fejér lemma; TRACE2479, TRACE2481 as specified therein for the subcases/prequantum dynamics. TRACE2218 (ordinary exact calculus, genuine Hamiltonian kick and hyperbolic derivative); TRACE2484 §1 (actual growing-frequency HS sine estimate; not the reciprocal exchange or whole-code survival), and the existing actual area-mixing contract as previously used in TRACE2334/2336. Formula (3) is a new smoothed two-ended physical overlap on the whole mesoscopic corridor; TRACE1100 and TRACE1262's shrinking annular one-step statements are related context, not the all-scales two-ended transfer or its code-return consequence. No general gap for unitary conjugation on its full traceless HS space is possible or asserted.
