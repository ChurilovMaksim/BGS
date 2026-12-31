# Scrambling of a single frozen Planck observable on every translated long calendar

Use the original closed zero-character map \(U=U_N\) at its unchanged physical coupling, in the common scope of the genuine Planck and signed trace results below, in particular \(N=41^n\). Let \(H=H_N\) be the actual traceless real Hermitian Gabor Gaussian of 0dbb27fc and 31159233, sampled **once**, \(H_m=U^mHU^{-m}\), \(\tau=N^{-1}\operatorname{Tr}\). No random perturbations of \(U\), new field at a later time, intervening measurements or random choices of clock are made. Let \(\mu\) be the non-Gaussian, non-Wigner one-date spectral limit of 31159233, with moments \(m_1=0,\ m_2=1/2,\ m_4=7/10\). An interval of dates is \(m=A+1,\dots,A+T\) with \(A\in\mathbb Z\).

**All two-block observables, even sharp.** For any fixed complex polynomials \(f,g\), with probability \(1-O_{f,g}(N^{-\eta})\), simultaneously for all \(T\ge1\),
\[
 \sup_{A\in\mathbb Z}\ \frac1T\sum_{m=A+1}^{A+T}
  |\tau(f(H)g(H_m))-\tau f(H)\,\tau g(H)|^2
       \le \frac{C_{f,g}}{\min(T,1+\log N)} .                       \tag{1}
\]
The unconstrained shift in this bound may be selected *after* observing the field. For \(T=T_N\to\infty\), the analogous vanishing limit holds for fixed bounded functions whose discontinuities have zero \(\mu\)-mass. In particular with \(\Pi_I={\bf1}_I(H)\), uniformly over all real intervals (and in the stronger order of average/supremum below),
\[
 \sup_A \frac1T\sum_{m=A+1}^{A+T}
 \sup_{I,J}\big|\tau(\Pi_I U^m\Pi_JU^{-m})-\mu(I)\mu(J)\big|^2
 \longrightarrow0                                                     \tag{2}
\]
in probability and almost surely along the tower under arbitrary interdimension couplings. These are absolute errors, not relative errors for small-probability energy intervals. Thus two true projective energy readings of the same frozen observable become independent in this averaged sense under the *original* unitary evolution.

**The alternating fourth moment and the physical commutator.** For every \(T_N\to\infty\) and every deterministic translate sequence \(A_N\), including arbitrary Heisenberg or super-Heisenberg starting clocks, the means of the *absolute* deviations in the following three statements tend to zero in probability, almost surely on the tower:
\[
 \tau(H^2 H_m^2)\longrightarrow \tfrac14,\qquad
 \tau(H H_m H H_m)\longrightarrow0,\qquad
 \tau([H,H_m]^*[H,H_m])\longrightarrow\tfrac12 .                     \tag{3}
\]
Moreover for each finite \(D>0\) they hold **simultaneously** on all intervals contained in \([-N^D,N^D]\) of length at least any prescribed \(T_N\to\infty\), with the same probability and tower statements. For the alternating moment we prove quantitatively
\[
 \sup_A\frac1T\sum_{m=A+1}^{A+T}
      |\mathbb E\tau(H H_m H H_m)|\le C/\min(T,1+\log N).             \tag{4}
\]
For a single deterministic interval the absolute-error addition from sampling is \(O(N^{-1/2})\) in expectation; on any fixed polynomial horizon the maximum additional error is \(\le N^{-1/4}\) outside an event of arbitrarily high prescribed inverse-polynomial decay. A supremum over **all unbounded shifts after sampling** is not asserted for the alternating fourth moment, in contrast to (1).

Together these conclusions describe all mixed moments of total degree at most four as those of two freely independent copies of the actual law \(\mu\), in the clock-average absolute-error sense of (3): up to cyclic order all terms except the alternating fourth are one- or two-block moments. This is **fourth-order moment matching only**, not all-degree or operator-norm freeness. There is also a resolved signed finite-delay profile: uniformly through a sufficiently small logarithmic clock corridor, \(1\le |m|\le c\log N\),
\[
 \mathbb E\tau(H H_m H H_m)
   =\int_{\mathbb T^2}\frac{dx}{\sqrt{17+4(\lambda_m(x)^2+\lambda_m(x)^{-2})}}
        +O(N^{-\eta'}),                                             \tag{5}
\]
where \(\lambda_m(x)\) is the larger singular value of the *actual* classical derivative in ordinary symplectic axes. Its inverse-map convention has the identical integral. At \(m=0\) one instead has \(\mathbb E\tau H^4\to7/10\); neither Wick cross term can be discarded there. The conversion from short estimates to the long-window claims uses spectral positivity, not extrapolated pointwise Egorov at Heisenberg time. None of the assertions evaluates the unweighted eigenphase form factor or the original BGS/Sine point process.

## 1. Positive arc concentration and shifted windows

For a unitary \(Q\), vector \(v\), and spectral resolution \(E_Q\), write \(d\sigma_v=\langle v,dE_Q v\rangle\ge0\). We use two elementary finite spectral estimates. For a finite positive measure \(\sigma\), if \(\sum_{|k|\le H}|\widehat\sigma(k)|\le C\) at \(H=\lfloor c\log N\rfloor\), then every arc of radius \(c'/J\) has mass \(O_C(1/J)\) for \(1\le J\le H\). Indeed the nonnegative normalized Fejér kernel \(F_J(x)=J^{-1}|\sum_{j=0}^{J-1}e^{ijx}|^2\) is \(\ge cJ\) on such an arc about its center, while its integral against any translate of \(\sigma\) is at most the short absolute coefficient sum. Cover larger arcs by adjacent such arcs. Write \(s=\min(T,H)\).

If a finite complex measure has \(|\nu|\le \sigma\) and \(\sigma\) has bounded total mass and that arc bound, then uniformly in the integer shift
\[
 T^{-1}\sum_{A<m\le A+T}|\widehat\nu(m)|^2\le C'/s .                  \tag{6}
\]
To see this dominate the interval indicators by twice the triangular Fejér weights of order \(2T+2\) centered in the interval. Integrate their Fourier transform against \(d\nu(x)d\bar\nu(y)\); the shifted phase has modulus one. After the \(T\)-normalization, the kernel is bounded by \(C(1+T\,\mathrm{dist}(x,y))^{-2}\). Partition around \(x\) into arcs of length \(1/s\); their masses are \(O(1/s)\), and \(T\ge s\) makes the inverse-square tails summable, including the central and neighboring arcs. This proves (6). Likewise if every coefficient of a positive measure \(\nu\le C\sigma\) is real **nonnegative**, its first, not just squared, moment satisfies
\[
 T^{-1}\sum_{A<m\le A+T}\widehat\nu(m)\le C'/s.                       \tag{7}
\]
Use the same nonnegative triangular majorant for the coefficients and one integral against \(\nu\), centered at frequency zero after dropping the shifted unit phase. Positivity of the *coefficients* here is extra; arbitrary positive measures only give (6).

## 2. All two-block tests of the exact static field

Let \(Q=\mathrm{Ad}\,U\) acting on normalized Hilbert--Schmidt space. For fixed polynomial \(f\), \(X_f=f(H)-\tau f(H)I\) and its positive spectral measure \(\sigma_{X_f}\) under \(Q\), one has on a single good event
\[
 \sigma_{X_f}(\mathbb T)\le C_f,\qquad
 |\widehat\sigma_{X_f}(j)|\le N^{-\eta_f}\quad(1\le |j|\le c_f\log N).
\]
Here is the quantitative justification. The uncentered positive-order correlation is a fixed-degree word with just two contiguous date blocks at \(0,j\). Delete genuinely cross-date Gaussian pairings by the coherent argument in 00e9f275 §2: word total date variation is at most \(2|j|\); choose one covariance cross, use the actual restricted fixed-locus grid and weighted edges, with error \(C_f N^{-3/4}e^{C_f|j|}\) at fixed degree. One may equivalently extract these fixed-degree bounds directly before summing the Taylor series. Pairings confined to each date agree exactly with independent copies. Their contributions factor as ordinary means, since the finite law of \(H\) is Weyl-conjugation invariant and \(\mathbb E f(H)=(\mathbb E\tau f(H))I\). Thus \(\mathbb E\tau(\bar f(H) f(H_j))=|\mathbb E\tau f(H)|^2+O(N^{-\eta_0})\) in a reduced corridor. Here \(\bar f\) denotes polynomial with conjugated coefficients. At \(j=0\) use the uniform trace moments of 31159233.

For any fixed normalized trace word \(Z\) of degree \(p\) in \(H\) and its unitary translates the Gaussian variance is at most \(C_p/N\), uniformly in every clock and deterministic intervening unitary. Indeed \(\|{\rm Cov}\,H\|_{\rm HS\to HS}\le1\) on the ordinary real Hermitian space; one normalized-trace derivative in an HS direction has norm at most \(pN^{-1/2}\|H\|_{2p-2,\tau}^{p-1}\), by the normalized Schatten Hölder inequality, the dual HS norm and unitary invariance. Apply Gaussian Poincaré (for a complex trace to both real coordinates) and uniform Gaussian trace moments. Degree one is covered directly. This proves the claimed short good event by Chebyshev and a union bound, also for the random centering \(\tau f(H)\). The event fails with \(O_f(N^{-\eta})\) probability. For finitely many fixed polynomials take a common event and a smaller corridor.

For \(f,g\), \(\tau(f(H)g(H_m))-\tau f(H)\tau g(H)\) is the cross spectral coefficient of \(X_{\bar f},X_g\). Its variation is dominated by \((\sigma_{X_{\bar f}}+\sigma_{X_g})/2\): on each spectral cell use \(2|\langle Ev,Ew\rangle|\le\|Ev\|^2+\|Ew\|^2\), and sum over a partition. Apply (6) to prove (1). The individual trace moments converge in probability and almost surely on the tower to those of \(\mu\), by their mean limits, this variance bound and summability. The Gaussian moment bound \(\int x^{2p}d\mu\le (2p-1)!!\,C^p\) gives finite exponential moments of \(|x|\) at every fixed rate. Polynomials are dense in \(L^2(\mu)\): a function perpendicular to all polynomials has an entire Laplace transform against \(\mu\) by Cauchy--Schwarz, all derivatives zero at the origin and hence zero Fourier transform. Approximate a bounded \(\mu\)-a.e. continuous \(f\) by a fixed polynomial in \(L^2(\mu)\); the corresponding normalized HS approximation in the realized spectral measure tends to the same error by weak and moment convergence, truncating polynomial tails with one higher moment. Normalized HS Cauchy bounds the two-block comparison errors uniformly in \(m\). Countably many desired approximants suffice for the almost-sure assertion. For (2) use finitely many deterministic quantile cells including two far tails, each of \(\mu\)-mass \(\le\varepsilon\), possible since 31159233 proved \(\mu\) atomless. Approximation of arbitrary intervals by unions of consecutive cells costs \(O(\varepsilon)\) uniformly in every clock by the positive overlap measure's two true spectral marginals, and in the product reference. Empirical cell masses converge as above; then apply the finite list of two-block estimates before letting \(\varepsilon\downarrow0\). This allows the supremum inside the clock average and arbitrary endpoint conventions.

## 3. Exact Wick splitting of the out-of-time-ordered trace

On the standard (unnormalized) complex HS Weyl axes \(W_d/\sqrt N\) the real Hermitian Gaussian covariance extends diagonally as \(\Gamma W_d=q_d W_d\), \(q_d=|\langle g,W_d g\rangle|^4\) for \(d\ne0,\ q_0=0\). This does **not** make opposite Weyl labels independent real coordinates. For the exact Wick contraction on matrices put
\[
 {\cal T}(X)=\mathbb E H X H=N^{-1}\sum_d q_d W_d X W_d^*,\qquad
 {\cal T}(W_e)=b_e W_e,\qquad b_e=N^{-1}\sum_d q_d\chi_e(d).
\]
It follows from the real Hermitian covariance expansion, pairing each Weyl with its adjoint. The exact trace variance is \(\sigma_N^2=N^{-1}\sum q_d\to1/2\). For \(V=U^m\), write \(M=\mathbb E(H H_m)={\cal T}(V)V^*\), and \(L_m(e,d)=\tau(W_e^* U^m W_d U^{-m})\). The three actual Wick pairings give, for every integer \(m\),
\[
 \begin{split}
 \mathbb E\,\tau(HH_mHH_m)&=D_m+2\Re\tau(M^2),\\
 D_m&=\frac1N\sum_{d,e}q_d b_e |L_m(e,d)|^2,\qquad
 |\tau(M^2)|\le\tau(M^*M)=:F_m.                                      \tag{8}
 \end{split}
\]
Indeed the two consecutive pairings around the cyclic trace give \(\tau(M^2)\) and \(\tau((M^*)^2)\) in the two orientations; the pairing across opposite slots contracts the \(H\)'s with each other and the \(H_m\)'s with each other, equivalently using an independent copy *only inside this one contraction*. Its latter value is \(\mathbb E\tau[H'_m{\cal T}(H'_m)]\); expanding its actual covariance gives \(D_m\). The inequality follows from HS Cauchy--Schwarz. This never factors the actual frozen-field observable as if the two full matrices were independent.

For later use the ordinary centered theta expansion in 0dbb27fc gives uniformly in the label cell
\[
 0\le q_d\le C\Phi_N(d),\qquad
 b_e=\tfrac12\sum_{z\in\mathbb Z^2}e^{-\pi|e+Nz|^2/(2N)}-\tfrac1N+O(e^{-cN}),
                                                                         \tag{9}
\]
where \(\Phi_N(d)=\sum_{z\in\mathbb Z^2}e^{-\pi|d+Nz|^2/(2N)}\). Indeed \(q_d\) before the scalar removal equals the periodization of \(e^{-2\pi |d|^2/N}\) to exponential **absolute** accuracy; the finite symplectic Poisson transform gives (9), with the fixed quarter turn preserving the radial Gaussian. In particular \(b_e\) can be *negative*. From (9) and the true unitary column sums of \(|L_m(e,d)|^2\),
\[
 |D_m|\ \le\ C S_m+C/N,\quad
 S_m=N^{-1}\sum_{d,e}\Phi_N(d)\Phi_N(e)|L_m(e,d)|^2\ge0.               \tag{10}
\]
The last \(C/N\) includes the genuine removed scalar term, not a fictional positive multiplier. \(S_m\) is both a nonnegative number and a Fourier coefficient of a positive measure, using the HS observable \(D_{\Phi_N}/\sqrt N\) under \(\mathrm{Ad}\,Q\). By ed030a9a §1 (3), or the actual two-ended tangent proof there with \(r=\sqrt N\), the \(S_m\) at \(1\le |m|\le c\log N\) are bounded by \(C(e^{-c'|m|}+N^{-\eta})\): the exact sum over periodized labels is its \(H_{N,\sqrt N}\); hyperbolicity bounds the genuine derivative integral. At zero \(S_0\le C\). Equations (6)–(7) applied to this same measure thus imply \(\sup_A T^{-1}\sum S_m\le C/s\). Alternatively this is the equal-level Planck case of that proof's (7); it uses no unequal-level code and no supposition about \(m\) relative to \(N\) in that final shifted estimate.

## 4. The other two pairings and dominance by a signed physical trace

The positive quantity \(F_m=\|{\cal T}(U^m)\|_{2,\tau}^2\) has the *separate* exact positive spectral representation
\[
 F_m=\sum_k a_k\langle W_k,Q^{-m} W_k\rangle_\tau,\qquad
 a_k=N^{-2}\sum_d q_d q_{d+k}\ge0 .                                   \tag{11}
\]
Expand its HS square in the two Weyl averages defining \({\cal T}\), cycle the two copies of \(U^{\pm m}\), and combine \(W_d^*W_{d+k}\) with its adjoint. Their projective phases cancel exactly. Thus the associated positive measure is dominated by \(C\sigma_*\) (or its reflection), where
\[
 \sigma_*=\frac1N\sum_k\Phi_N(k)\sigma_{W_k}^{Q}.
\]
Indeed \(a_k\le C\Phi_N(k)/N\) by Gaussian completion: use \(q_d\le C\sum_z e^{-2\pi |d+Nz|^2/N}\), absorb the uniform exponential remainder by a broader Gaussian if necessary (or note directly the centered grid theta formula bounds \(q_d\le C\sum_z e^{-2\pi|d+Nz|^2/N}\) by bounded nearest-image ratios). On the unrestricted lattice the completion produces \(\sum_d e^{-4\pi |d+k/2|^2/N}\le CN\) times \(e^{-\pi |k|^2/N}\); periodize the remaining \(k\)-variable. For the signed Fourier coefficients of \(\sigma_*\), the genuine single-Schwartz-mark trace formula cbf0103e §3 (5) with \(v(z)=e^{-\pi|z|^2/2}\) gives \(\widehat\sigma_*(m)=N^{-1}(G_m+O(e^{C|m|}N^{-1/2}))+O(Ne^{-cN})\) on the small logarithmic corridor, with \(G_m=O(1)\), and \(\widehat\sigma_*(0)=O(1)\). The negative indices are conjugates. This is an upper bound on arc masses, *not* an invalid termwise ordering of the signed Fourier coefficients for two dominated measures. Since \(F_m\ge0\) independently by its HS square, (7) now gives \(\sup_A T^{-1}\sum F_m\le C/s\). Combining (8), (10) proves (4).

For each fixed deterministic choice of a moving interval, Gaussian variance from §2 and Jensen bound \(\mathbb E[T^{-1}\sum|\tau(HH_mHH_m)-\mathbb E\tau(HH_mHH_m)|]\le C/\sqrt N\) uniformly. Markov and summability yield the tower claim. For a whole polynomial clock horizon use a fixed higher even moment \(p\). For completeness, any degree-\(\le4\) Gaussian polynomial \(Z\) satisfies \(\mathbb E|Z-\mathbb E Z|^p\le C_p(\mathbb E|Z-\mathbb E Z|^2)^{p/2}\) independently of the number of real Gaussian coordinates. Expand in the normal-ordered Hermite chaoses of degrees 1 through 4, whose symmetric coefficient tensors have squared HS norms controlled by the variance by Wick orthogonality. In the Gaussian pairing of \(p\) such Wick-ordered factors no two indices in the same factor can pair. Each contracted index is shared by exactly two different tensors. The absolute contraction of each graph is bounded by the product of the tensors' HS norms: contract any connected pair along all their shared indices and use the HS matrix product bound on the resulting tensor, repeat on each connected component; scalar components simply multiply. Real and imaginary parts may be separated. The finite count of degrees and pairings depends only on \(p\). This proves the asserted moment bound without independence of different times. Choose \(p\) large in terms of \(D\) and the required probability power, use Markov and a union bound over \(|m|\le N^D\). The identity for the commutator in (3) is \(2\tau(H^2H_m^2)-2\Re\tau(HH_mHH_m)\), giving all the stated conclusions.

## 5. Short-delay profile, including the correct finite scalar subtraction

For \(1\le|m|\le c\log N\) each cross-date coherent Wick pairing in (8) costs \(O(e^{C|m|}N^{-3/4})\) directly by the fixed degree-four form of 00e9f275 §2: its closed zigzag has total elapsed cost \(\le4|m|\), and contains the needed genuinely unequal dates. For the remaining \(D_m\), expand \(b_e\) by its exact Weyl transform. As in ed030a9a §1 (5), \(D_m\) is exactly the \(N^{-2}\sum_{d,t}q_d q_t\)-weighted average of \(\tau[V_d^*W_t V_d W_t^*]\), possibly conjugated under a sign convention, \(V_d=U^mW_d U^{-m}\). Removing the two \(d=0,t=0\) weights or replacing the periodized Gaussian by its principal continuous counterpart costs \(O(N^{-1})\) overall, since the other total weight is \(O(N)\) and the trace has modulus at most one. On \(|d|,|t|\le B\sqrt N\), the actual normalized-HS Egorov/conjugate-translate calculation of ed030a9a §1 (4)--(5) gives the underlying phase \(e^{2\pi i(d/\sqrt N)\cdot Dg_m(x)J(t/\sqrt N)}\) within absolute error \(C(1+B)^C e^{C|m|}/\sqrt N\), integrated over physical area. Cutting \(B\) at a large multiple of \(\sqrt{\log N}\), its Gaussian tails and the two lattice Riemann errors there are power small for a small logarithmic corridor. With both weights \(e^{-2\pi |z|^2}\), integrate \(t/\sqrt N\) first. Its transform contributes \(\tfrac12 e^{-\pi |Dg_m^T z|^2/2}\). The remaining integral is \(1/[2\sqrt{\det(2I+Dg_mDg_m^T/2)}]\), which equals the integrand in (5) by \(\det Dg_m=1\). This is not the symmetric two-soft-endpoint value \(2/(\lambda+\lambda^{-1})\), since the two filters in (8) are Fourier reciprocals, not identical. As a calibration at \(m=0\) it gives \(1/5\) for this *one* contraction, while \(2\Re\tau(M^2)=2\sigma_N^4\to1/2\); their sum \(7/10\) agrees with the actual one-date law.

**Inputs and scope.** 0dbb27fc actual centered Gabor covariance/finite theta expansion; 31159233 same-field coherent contractions, one-date law and atomlessness; 00e9f275 time-uniform covariance cross-erasure for short dates; cbf0103e §3 (5) native unnormalized signed one-mark trace and the prior bounded classical periodic weight; ed030a9a §1 (3)--(5) true unmeasured finite two-ended return. No new external scientific contract. We measure the original deterministic Heisenberg evolution of one frozen random observable. These statements do not prove Haar eigenvectors of \(U\), individual pointwise Heisenberg-clock decay, all-degree asymptotic freeness, or the unweighted BGS law.
