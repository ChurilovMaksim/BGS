# Actual full absolute Herglotz physical Gaussian probe equivalence

This companion to a18c845a extends the same-band broad-aperture Gaussian rank-one comparison to bounded tests of the FULL UNPROJECTED ABSOLUTE imaginary Herglotz field, not just its increments. It uses weak (1,1) Hilbert-transform control of the small diagonal signed measure and genuine time-average native QE of the weighted Gaussian fluctuation covariance. It does not show pulse stationarity or equality of unbounded second-response moments for the absolute imaginary coordinate.

## 1. Premises and actual broad physical probe

Let U fixed native, P the admitted broad physical positive AW aperture, a=Tr P/N, ||P||op≤C, E=P/a−I, E_T=P_T/a−I with ||E_T||HS²≤Nη_N², η_N→0, T=o(N). Assume additionally T log N/(aN)→0; this is satisfied for the admitted slow-shrinking broad apertures with T=O(log N) and a at inverse-polylogarithmic or slower scales. No assertion for rank aN only tending to infinity arbitrarily slowly. Draw x complex Gaussian of covariance P/(aN), and reference y complex Gaussian I/N. Neither is required unit norm. Their true physical rank-one pulse directions are evaluated on the same deterministic U and common uniform origin Θ. For finitely many fixed positive micro heights and bounded offsets use z=e^{-s/N}e^{-i(Θ+u/N)}, B_z=zU(I−zU)^−1, b_z=B_z/N. The probe fields are h_z^x=x*B_z x and h_z^y=y*B_z y. The bare scalar mean is m_z=Tr b_z. For all their eigenvalues in absolute value use the envelope q_l(Θ)=C/(1+N dist(θ_l,Θ)); its first origin integral is O(log N/N), its squared integral O(1/N), and the squared integral restricted to dist>L/N is O(1/(NL)). These follow directly from the exact circle resolvent denominator; fixed height/offset constants are uniform on the finite test set.

## 2. Absolute mean discrepancy: signed Hilbert transform

Write d_l=E_ll in the U eigenbasis. The diagonal is unaffected by chronological time averaging, so N^-1 Σ_l |d_l| ≤η_N and Σ_l d_l=Tr E=0. The exact conditional mean difference is

    e_z(Θ)=E_x h_z^x−E_y h_z^y=Tr(E b_z)=N^-1 Σ_l d_l B_z(θ_l).

Let μ=N^-1Σ_l d_l δ_(θ_l), a real signed measure of total mass zero and TV≤η_N. The real part of B_z+1/2 is half the circle Poisson kernel and its imaginary part is its conjugate kernel (sign convention immaterial). Instead of invoking a boundary Hilbert-transform theorem for atomic signed measures, use the exact finite-radius Herglotz weak-(1,1) argument already maintained in BGS `mathematics/fixed-map/root_truncated_static_kernel_tail_control.md`, §1 (and `one_ratio_heat_mean_trace_and_time_average_endpoints.md`). For completeness let σ be any positive measure of mass one and Cσ(z)=∫(1+zλ)/(1−zλ)dσ(λ). Its Cayley transform g=(Cσ−1)/(Cσ+1) is Schur with g(0)=0. On |Cσ|≥R≥2, positivity of Re Cσ gives |1−g|≤2/R. Put h=1−1/R. The positive harmonic function Re[(1+h g)/(1−h g)] has mean one on every circle radius<1; on this event it is ≥(1−h²)/(1/R+2/R)²≥R/9. Thus the exact uniform finite-radius weak tail of Cσ is at most 9/R. Apply this separately to the positive and negative parts of μ after division by their masses (zero parts omitted), use the triangle event inequality, and multiply by the actual masses. The constant 1/2 in B_z disappears because μ has total mass zero. This proves the conjugate-Poisson regularized cot weak-type control directly at finite N with no boundary limit, uniformly all positive heights; fixed offsets merely translate the origin. Consequently for every r>0

    Prob_Θ(|e_z(Θ)|>r) ≤ C η_N/r.                              (1)

This controls the absolute gauge error in probability, not in L¹ or a higher moment. The reference m_z itself is tight in probability: apply the same positive Herglotz argument to the empirical positive unit mass spectral measure (the constant real correction is bounded). No local pair UI is involved.

## 3. Weighted Gaussian centered fluctuation tail

Let Π=Π_(Θ,L) onto dist(θ_l,Θ)≤L/N, fixed L above the offsets. Write b_tail=(I−Π)b_z. For a complex Gaussian with covariance P/(aN), the exact conditional centered variance of its tail quadratic form is

    E_x |x*(N b_tail)x − Tr((I+E)b_tail)|²
          = Tr((I+E)b_tail (I+E)b_tail*).                       (2)

This follows from the complex Gaussian fourth moment, without a positivity requirement on b_tail. The identity reference has the same formula with E=0. Expand in E. The leading diagonal trace integrates to O(1/L) and the two linear diagonal terms have integrated magnitude O(η_N/L) by the per-eigenphase squared tail integral and N^-1Σ|d_l|≤η_N. The quadratic term is bounded in absolute by Σ_(l,h)|E_lh|² q_l q_h (dropping the tail masks only increases the bound).

For true gap dist(θ_l,θ_h)≤1/(2T), the D_T multiplier in chronological average has modulus ≥1/2. By Cauchy the origin integral of q_l q_h is ≤C/N, so the near-gap integrated quadratic contribution is ≤Cη_N². For the other pairs at least one distance to Θ is at least 1/(4T); thus q_l q_h≤C(T/N)(q_l+q_h) and its integral is ≤CT log N/N². Since ||E||HS²=Tr(P²)/a²−N≤CN/a, this far-gap contribution is at most CT log N/(aN). Combining gives the true full physical centered-tail estimate

    E_(Θ,x) |h_tail^x−E_x h_tail^x|²
       ≤C[1/L+η_N/L+η_N²+T log N/(aN)].                        (3)

The identical isotropic bound is ≤C/L. This is a genuine variance tail bound despite the bare imaginary kernel not being absolutely integrable at micro infinity. It controls centered fluctuations ONLY; the mean discrepancy (1) is handled separately, so no UI of the absolute scalar gauge is assumed.

## 4. Local coupling and full physical comparison

On Π the actual compression C_Θ=Π PΠ/a obeys E_Θ ||C_Θ−Π||HS²≤C Lη_N², as in a18c845a. Let r_Θ=rank Π. The exact uniform-origin mean r_Θ=L/π (up to the trivial saturation at large L/N). Couple the scaled local Gaussian vectors sqrt(N)Πx=C_Θ^1/2 ξ and sqrt(N)Πy=ξ with standard complex Gaussian ξ of dimension r_Θ. Then

    E_(Θ,ξ)||sqrt(N)Πx−sqrt(N)Πy||²
       ≤ E_Θ ||C_Θ−Π||_1
       ≤ (E r_Θ)^1/2 (E ||C_Θ−Π||HS²)^1/2 ≤ C Lη_N.

Also both scaled local vectors have integrated mean squared norm C L exactly up to the aperture mass calibration: E_Θ Tr C_Θ=E r_Θ because Tr(P/a)=N. Thus for each fixed height/offset and local bounded op-norm b_z,

    E |h_(z,L)^x−h_(z,L)^y| ≤ C L sqrt(η_N),
    E |E_x h_(z,L)^x−E_y h_(z,L)^y| ≤ C Lη_N.                 (4)

This needs no local rank cutoff: Cauchy in Θ suffices. Extend the local coupling to full x,y at every Θ by their conditional Gaussian residual distributions outside the window. Their marginals at every Θ remain exactly P/(aN) and I/N, so the actual physical x distribution has not been made dependent on the origin. Only the coupling is auxiliary and origin-dependent. All statements apply simultaneously to finitely many z values with this same local-vector coupling.

Now decompose the full difference h_z^x−h_z^y into (i) local difference, (ii) the two centered tail fluctuations, (iii) the full mean discrepancy minus its local part. The full mean discrepancy is small in probability by (1), the local mean difference by (4), and for fixed L the centered-tail cost by (3). Taking N→∞ and then L→∞ proves, in these couplings and simultaneously on the finite test set,

    h_z^x−h_z^y → 0 in probability.                             (5)

To phrase this without varying L inside a limit, choose an increasing diagonal sequence L_N→∞ slowly enough that L_N sqrt(η_N)→0, L_N T/N→0 and L_N/N→0; the displayed norm arguments are uniform with their explicit L factors. The reference full probe fields are tight: their scalar means are tight by the Poisson/Hilbert argument and their centered Gaussian fluctuations have integrated variance O(1) from ∫|b_z|²≤C/N. Hence the actual full physical probe fields are tight by (5). For every bounded continuous test F of these finitely many local probe fields (and any other common bounded/tight fixed-spectrum scalar coordinates), the difference in expectations tends to zero by compact uniform continuity. Any prescribed bounded common-origin multiplier, including a good-event indicator, may be retained, because the coupling bound is on the integrated absolute test difference, not solely on its unsigned average.

This is actual same-band full ABSOLUTE Herglotz probe comparison without origin randomization beyond the original one common Θ, without spectral projection in the actual physical pulse, and without microscopic pair UI. The isotropic vector is a conditional reference pulse only; U is not resampled or assumed Haar in either law. The result can feed a fixed-origin bounded local-field criterion when its independent signed stationarity hypothesis is proved. It does not imply that either actual rank-one pulse leaves the spectrum invariant, and it does not give unbounded quadratic response convergence for the absolute imaginary field: (1) is only weak L¹. The intrinsic native signed scalar/J2 remains open.

## 5. True normalized physical direction versus Haar direction

The complete absolute-field comparison also holds for the normalized directions x/||x|| and y/||y|| (zero events have probability zero since the aperture has positive rank). Indeed E||x||²=1 and Var||x||²=Tr(P²)/(a²N²)≤C/(aN)→0; the corresponding reference variance is 1/N. The finite full probe fields are tight by §4, so multiplying each by the reciprocal squared norm changes it by o(1) in probability. The resulting isotropic normalized reference y/||y|| is exactly Haar on the complex unit sphere, conditionally on Θ and the fixed U. The actual normalized aperture direction retains its original physical distribution conditionally on every Θ, not an origin-dependent replacement. Bounded continuous fixed-origin field/ratio tests on compact sets of safe denominators consequently admit this actual normalized physical direction comparison, with the same arbitrary bounded common-origin cutoff. This does not imply the spectral law after the rank-one unitary reflection is invariant under that pulse; the first-order phase stationarity result in a18c845a is distinct from the still unknown finite-angle or second-order signed response condition.
