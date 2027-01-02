# Actual full microscopic secular *phase* transfer via weak-(1,1) Hilbert transform

**General lemma and native consequence.** This strengthens the inner microscopic log-*ratio* transfer (where cancellation between two shifted poles was needed) to a full bounded determinant phase. If two lists of nonzero complex eigenvalues strictly inside the disk have radii in [1/2,1) and admit matching with sum of absolute complex displacements o(1), then their full boundary determinant phases agree in angular-mean L^p for every fixed finite p. No bounded-density, separated phases, spectral spacing, or local count UI premise is required. The phase, not its real logarithmic modulus, is the observable.

Apply to the actual hard aperture damped K_u=(Q+uP)U_N, r=rank P, u=e^-s/r for fixed s>0, and scalar damped physical Z=e^-s/N U_N. With G_u and F_u of c39439a3, full inner W_tot=detV=e^{iγ_N} z^N W0, W0=overline{D_A}/D_A, define actual scalar damped secular phase
    H_s(z)=overline{det(I−e^-s/N z U_N)}/det(I−e^-s/N z U_N), |z|=1.
Then for every fixed p<∞,
    ||G_u−bar W0 H_s||_{L^p(T)}→0,
    ||F_u−(-1)^r e^{iγ_N} z^N H_s||_{L^p(T)}→0.
In particular entire products of finitely many bounded actual phase operands and their conjugates transfer under the same uniform origin, without changing the original fixed U. This is a genuine full bounded phase bridge; the open phase W0 is retained where it does not cancel. It gives no evaluation of the resulting microscopic phase statistics or J₂.

## 1. General phase comparison, avoiding logarithmic radial loss

For eigenvalue lists λ_j=ρ_j e^{iφ_j}, λ'_j=ρ'_j e^{iφ'_j}, 1/2≤ρ_j,ρ'_j<1, an o(1) total chord displacement implies
    Σ_j(|ρ_j−ρ'_j|+dist_cyc(φ_j,φ'_j))→0.
Define the canonical analytic logarithm of determinant inside/boundary disk (each factor nonvanishing) L(θ)=Σ log(1−ρ_j e^{i(θ+φ_j)}), similarly L'. Their determinant phases are exp(−2i Im L), exp(−2i Im L'). First replace each angle φ_j by φ'_j along shortest arc at fixed radius. The angular derivative of imaginary log of one factor is
    d/dt Im log(1−ρ e^{it}) = (1−P_ρ(t))/2
(sign convention fixed), where P_ρ(t)=(1−ρ²)/|1−ρ e^{it}|² has normalized L¹=1. Hence total angle replacement error in imaginary log L¹ ≤Σ dist(φ,φ')=o(1), uniformly radii arbitrarily close to boundary.

For radial replacement at same angles, the derivative is conjugate Poisson:
    ∂_ρ Im log(1−ρ e^{it}) = −Q_ρ(t)/(2ρ),
    Q_ρ(t)=2Σ_{m≥1}ρ^m sin(mt).
With circle Hilbert transform ℋ, ℋ P_ρ=Q_ρ (up to convention sign). Therefore the entire radial difference in imaginary logarithm is exactly ℋ applied to the signed real function
    f(θ)=−Σ_j∫_{ρ'_j}^{ρ_j} P_u(θ+φ'_j)/(2u) du.
Its normalized L¹ norm ≤CΣ|ρ_j−ρ'_j|=o(1) by positivity and unit Poisson mass. Circle Hilbert transform weak-(1,1) inequality implies ℋf→0 in measure, hence total phase difference→0 in measure. For completeness the standard periodic Calderón–Zygmund proof uses dyadic interval decomposition of f at level λ; good part has L² squared ≤Cλ||f||₁, Hilbert L² multiplier bounded by1. Bad interval zero-mean remainders outside their triple intervals have convolution kernel difference bounded C|I|/dist² by the derivative of periodic cotangent kernel; integrating outside union yields CΣ||b_I||₁≤C||f||₁. The exceptional union length ≤C||f||₁/λ; Chebyshev both parts gives measure{|ℋf|>λ}≤C||f||₁/λ, uniformly. If λ below mean norm the inequality is trivial. Here each finite f is smooth since finite list radii<1, so no distributional ambiguity. This is the ordinary classical weak-type theorem, not a new randomization.

The radial step is precisely where a naive ∫|Q_ρ| bound would cost log(1/(1−ρ)), potentially fatal at N^-1 damping. Weak-(1,1) suffices because the final observable is bounded modulus one: phase difference in measure implies difference of the phases tends to zero in every finite L^p by dominated convergence in measure. No unbounded log modulus is being evaluated, nor absolute determinant size.

## 2. Verify native eigenvalue matching hypothesis for hard aperture damping

For u=e^-s/r, K_u=e^(−s P/r)U=e^(−B_N/N)U with B_N=s P/α, α=r/N. B_N Hermitian, norm M=s/α, mean exactly s. The actual relative aperture QE of 62959c7c (or uniform stronger d00e3f02) gives for L=c logN
    ||L^-1 Σ U^t B_N U^-t−sI||_{2,N}=s σ_N→0,
with α inverse iterlog squared. Also L² M²/N→0. The general nonnormal microscopic damping spectral matching theorem c3d1e08e applies with R_N=0, yielding a permutation matching K_u eigenvalues to e^-s/N U eigenvalues with summed squared complex displacement o(1/N). Cauchy yields total absolute displacement o(1). Since K_u is a true contraction with minimum singular value u→1, all eigenvalue radii≥u≥1/2 for large N. They are strictly <1 by the exact no-dark hard aperture theorem (a unit-modulus K_u eigenvector forces PUψ=0, then dark U eigenstate). Thus every hypothesis of general phase comparison holds. This uses actual native relative average only at logarithmic time, not microscopic phase separation.

## 3. Exact determinant factor and mixed phase meaning

Exact hard Schur gives det(I−zK_u)=D_A(z) det(I−uV(z)), D_A=det(I−zA_o). Therefore on unit circle
    G_u(z) = [overline{det(I−zK_u)}/det(I−zK_u)] / W0(z).
General phase comparison substitutes H_s in the numerator in finite L^p; |W0|=1 leaves errors unchanged. Exact F_u=(-1)^r W_tot G_u then cancels W0 and gives stated second relation. All fixed products follow by bounded telescope. For example E G_u barG_v≈E H_s barH_t; the open phase cancels exactly, giving actual unmarked original **full bounded scalar phase cross Gram** at microscopic scalar dampings. Mixed E G_u alone retains W0, equivalently E F_u barW_tot. Analytic identity E F_u=u^r therefore implies E[z^N H_s(z)] times known constant ≈e^-s, which is also the exact original finite Blaschke mean identity, not an independent closure.

The winding concentration of W0 from c39439a3 and the new full phase transfer enable bounded physical-clock tests without raw numerator/denominator blowups. But F_u frequencies at order N remain coupled to the native determinant phase; no averaging of the fixed U spectrum occurs. Evaluating the bounded mixed phase in 7c7292d7 or scalar cross Gram of H_s remains the actual spectral question. Rigid comparator yields the same bridge with non-CUE values, so no universality inference.

## 4. Soft version: full bounded phase bridge without open determinant gauge

For exact positive soft aperture C of 9328c78d/a632c443, use r=Tr C (not necessarily integral), u=e^-s/r and K_u=((I−C)+uC)U. Scalar logarithm expansion uniformly c∈[0,1] gives K_u=e^{−s C/r}U+O_op(r^-2). Since N/r²→0, residual is o(N^-1). Actual relative average of C with mean a=r/N and log window T gives exactly the microscopic damping theorem conditions for B_N=sC/a as above, hence matched eigenvalue total displacement o(1) to e^-s/N U. Both radii≥u→1/2 or greater, strict interior by no-dark-state. The general weak-(1,1) phase lemma therefore yields
    ||G_C,s−H_s||_{L^p(T)}→0  for each fixed finite p
with G_C,s the physical unimodular determinant phase of 9328c78d. Combining its proved full soft reflection, and approximate inner factor B_C,s of a632, gives
    ||B_C,s−χ_N z^N H_s||₂→0,
    ||F_C,s−χ_N z^N H_s||₂→0.
The factor χ_N=(−1)^N det U is exactly the same unit phase as in the original reciprocal scalar damping identity, independent of s: direct reciprocal determinant relation shows χ_N z^N H_s is the degree-N original scalar damped inner Blaschke factor normalized to positive value e^-s at zero (its determinant ratio prefactor e^-s). Thus this is a full fixed-gauge boundary comparison, not solely shifted autocorrelation or arbitrary unspecified global phase. The only possible convention change is simultaneous conjugation of the characteristic orientation, which must be made on both F and H.

Fixed products of bounded G or B (including conjugates) then transfer in all finite L^p. Positive products of F transfer in L² via the already quantified a632 approximate-inner norm and subpower sup; arbitrary inverse of F is not asserted. No value of the original scalar phase mixed covariance or canonical form factor follows. Importantly the general phase lemma avoids any claim that individual zeros are separated or that their radial error times log N tends zero.
