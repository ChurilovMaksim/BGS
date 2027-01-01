# Reciprocal Clark Laplace tests of actual outgoing mark renewal, in old bounded rational products

**General exact regularized representation, not a native evaluation.** Continue `general_central_same_aperture_mark_regaussianization_forces_sine2.md` SHA9b18586d…. The genuine central reflection produces outgoing marks of the SAME vector. We express the relative-to-output conditional exponential mark criterion via the joint real Poisson/reciprocal Clark fields and bounded old signed rational products. No explicit outgoing eigenvectors or inverse Vandermonde are needed. All limits below are under one common origin; the native actual signed expectations have NOT been evaluated.

## 1. A concrete determining family: output mark renewal as joint reciprocal-field identities

Use the exact scalar Herglotz notation H_N(z)=v*[(I+zU*)/(I−zU*)]v with z_j=e^(2πi(X+x_j)/N−2πy_j/N), y_j>0 fixed. Then H'_N(z)=1/H_N(z) for the actual central reflection. The real output field is the periodized positive Poisson convolution against the same-aperture marked point measure M'_N, whose mass per period is N exactly. Let

    K_(N,j)(u)=sinh(2π y_j/N)/{N[cosh(2π y_j/N)−cos(2π(u−x_j)/N)]}.

For every finite list of fixed rational positive y_j, real x_j, t_j≥0, conditional iid mean-one exponential marks on the actual unweighted output Y_N would give the comparator product

    C_N(Y_N)=∏_(x∈Y_N, one period) [1+Σ_j t_j K_(N,j)(x)]^−1.   (1)

Its factors lie in (0,1] and both the comparator and actual test exp[−Σ_j t_j Re(1/H_N(z_j))] are bounded by one. Therefore the mark-renewal condition of the preceding theorem is equivalent to verifying, for every such list and a bounded unweighted determining test G_N on Y_N,

  E[G_N(Y_N){exp[−Σ_j t_j Re(1/H_N(z_j))] − C_N(Y_N)}]→0.       (2)

For proof, true finite iid marking would give (1) by the exponential Laplace transform per LABEL, including multiplicities. At any output joint weak marked limit, both real Poisson marked fields and comparator product converge on these probes by local truncation and the uniform expected inverse-square tails from the exact first intensities. Real Poisson convolutions at positive rational heights and centers determine the marked measure jointly in law (continuous center versions, then approximate identity as height↓0). Their finite joint Laplace transforms and a joint determining algebra of Y-tests determine the desired conditional marking kernel. The independent marking comparator's joint laws are obtained directly by this same identity and weak convergence, with compact truncation. Thus (2) is exactly the required conditional renewal test, not just mean/variance agreement. A concrete possible G_N consists of finite products of the ordinary aligned positive determinant ratios at a fixed pair of radii and rational centers (TRACE2420 completeness), restricted to be bounded by one. For those tests (2) does not already assume a sine law of Y_N. The independent first-intensity/no-escape criterion of the preceding theorem remains required for its density conclusion.

At one Poisson probe (1) is an ordinary positive determinant ratio at adjusted denominator radius. Indeed with r=|z| and one eigenvalue w on unit circle, multiply its factor denominator by |1-z bar w|² to get

    1+r²+(t/N)(1−r²)−z bar w−bar z w.

Factor this as K |1−z bar w/K|², K=[A+sqrt(A²−4r²)]/2≥1, A=1+r²+(t/N)(1−r²). Product over N labels gives exactly K^−N |P_{V*}(z)|²/|P_{V*}(z/K)|². At r=e^(−b/N), b=2πy>0, the shifted denominator height satisfies −N log(r/K)→sqrt(b²+2bt) by expanding the discriminant. For multiple probes the product of the original finitely many denominator factors times the rational positive bracket in (1) is a Laurent polynomial with no unit-circle zeros and winding zero before clearing its pole at zero; it admits the corresponding inside/outside root factorization as in covariance §6. Both (1) and G_N are therefore old-value-evaluable outgoing rational determinant tests, not an inverse eigenvector weight problem. The whole (1) prefactor is bounded by one at every spectrum and not necessarily a product of individually aligned pairs for multiple shifted roots.

## 2. Bessel-Laplace representation for the reciprocal mark exponential

For s≥0 and w in the right half-plane, the algebraic identity

    exp(−s/w)=1−∫_0^∞ k_s(u) exp(−u w) du,
    k_s(u)=Σ_(n≥0) (−1)^n s^(n+1)u^n/[n!(n+1)!]              (3)

follows by integrating termwise and using ∫_0^∞ u^n e^(−uw)du=n!/w^(n+1). For absolute justification with Re w≥ε>0, the sum of absolute integrals is ∑_(n≥0) s^(n+1)/[ε^(n+1)(n+1)!]=e^(s/ε)−1<∞. Equivalently k_s(u)=s J_1(2 sqrt(su))/sqrt(su) where the value at zero is s. No asymptotic approximation of the Bessel kernel is needed. Setting w=H+ε, the kernel e^(−εu) k_s(u) is absolutely integrable for fixed ε>0. Since Re H>0, both exp(−s/(H+ε)) and its conjugate have modulus ≤1. Thus the regularized reciprocal real-field test

    exp[−Σ_j t_j Re(1/(H_N(z_j)+ε))]

is a finite product of constants and absolutely convergent integrals of exp(−u H_N(z_j)) and their conjugates, using s=t_j/2 in (3). The kernels have deterministic finite L¹ norm for every fixed ε and probe list; this avoids any needed lower bound on Re H_N beyond its positivity. Every such integral can be uniformly cut off at fixed large u=T after fixing ε. No use of absolute integration WITHOUT ε is asserted.

## 3. Regularize the outgoing unweighted accompanying test without destroying boundedness

For clarity choose G_N as a fixed product of aligned positive determinant ratios of the actual outgoing V. The central secular identity (using U* and V* consistently with the Herglotz definition) is

    P_{V*}(z)/P_{U*}(z)=H_N(z),                               (4)

since reflection on the right of U* gives the determinant lemma 1+2 v* zU*(I−zU*)^−1v; this equals the H in (1). Thus a single normalized ratio with denominator z and numerator u equals

    Q'_G = Q_G · |H_N(u)/H_N(z)|²,                            (5)

where Q_G is the same normalized old positive determinant ratio. Both Q'_G,Q_G≤1. Replace the ratio factor in (5) by

    |H_N(u)/(1+η H_N(u))|² · |H_N(z)+ε|^−2,   ε,η>0.

The resulting G_N^{ε,η} is between 0 and G_N≤1, because |1+ηH|≥1 and |H+ε|≥|H| for Re H>0. Moreover H/(1+ηH)=η^−1[1−(1+ηH)^−1] and

    1/(H+ε)=∫_0^∞ e^(−εu)e^(−uH)du,
    1/(1+ηH)=∫_0^∞ e^−u e^(−ηuH)du.                         (6)

Thus after these replacements the entire left term in (2) equals Q_G^{old} (a product of bounded old aligned positive factors) times a fixed linear combination of absolutely convergent multivariate Laplace integrals in incoming H_N(z_j), conjugates, and additionally the numerator probes. At fixed ε,η all scalar kernels have finite absolute integral independent of N, and all marked exponentials have modulus ≤1. Every integral can therefore be uniformly truncated in its auxiliary variables. This controls the potentially large numerator fields without incorrectly assuming bounded second moments of the incoming imaginary Herglotz part.

The regularized reciprocal/ratio expressions are bounded continuous functions of the finite H-vector, uniformly Lipschitz for fixed ε,η on the closed right half-plane (derivatives of reciprocal and of the rational cutoff are bounded by fixed constants, and exponential arguments have nonpositive real part). Along an arbitrary subsequence on which the original local law has positive component density, each joint incoming tagged field limit has Re H>0 at fixed probes. By the same exact gauge/tightness comparison already established, removing ε,η↓0 after the N limit then recovers the original bounded test (2) via pointwise continuity at these limits. More generally the same removal holds if all limiting incoming probe fields avoid zero, with the original anchored positive ratio functions continuous there. We do NOT assert that arbitrary empty-component sequences admit such removal without additional handling. On a density-one limiting subsequence it is automatic; on a general nonempty component the actual Poisson real field is positive regardless of the escaped tag. It is also possible to keep the regularized tests as a sufficient operational family and first establish the no-empty/nonzero-field condition on the actual pin.

## 4. Every retained Laplace integrand of the old marked field is a bounded old signed rational product

Represent a Haar incoming vector's squared coordinates as w_i=E_i/Σ E_i for independent mean-one exponentials E_i in a fixed old eigenbasis. Set h_{ij}=(1+z_j bar p_i)/(1−z_j bar p_i), Re h_{ij}>0. If A_N=N^−1Σ E_i and \(\widehat H_N(z_j)=N^{-1}\sum_i E_i h_{ij}\), then exactly \(\widehat H_N=A_N H_N\). Since A_N→1 in probability and the finite H_N at each fixed microscopic probe are tight uniformly in the original spectra under the common root (positive analytic Herglotz field qth moment for q∈(0,1), by its harmonic center normalization), their difference tends to zero in probability, jointly for finitely many probes. No independence of A_N and H_N is needed. For fixed ε,η the uniformly bounded Lipschitz regularized tests from §3 are consequently unchanged in expectation by replacing H_N with \(\widehat H_N\), including the bounded old spectral prefactor. Equivalently this replacement is valid in every retained finite Laplace integrand directly by bounded convergence and dominated integration with deterministic kernels. It is NOT a finite exact equality between normalized and unnormalized marks.

Conditional on the OLD spectrum and common root, the exponential mark integrals are now exact, for auxiliary u_j,v_l≥0:

   E_E exp[−Σ_j u_j \widehat H_N(z_j)−Σ_l v_l conjugate(\widehat H_N(w_l))]
     = ∏_(i=1)^N [1+N^−1 Σ_j u_j h_{ij}(z_j)+N^−1 Σ_l v_l conjugate(h_{il}(w_l))]^−1.   (7)

This is the actual old weighted gamma moment identity, not an independent old eigenangle phase model. Each denominator real part ≥1, so the complete signed product has modulus ≤1 regardless of clustering or imaginary Hilbert fields. It is a neutral rational product of old eigenvalues, because multiplying its per-label denominator by the finitely many analytic and conjugate linear factors gives the old Laurent numerator whose winding on the unit circle is zero. For auxiliary variables in a retained compact [0,T], coefficients of the rational resolvent terms are O_T(1/N), since h=1+2q. The earlier compact adjusted-root annulus and near-common-angle proof (`general_all_order_absolute_beta_localization_and_compact_adjusted_probes.md` §3) applies directly: on the annulus where all original analytic factors remain inside the disk the real parts of h and conjugate analogues are positive, so bracket real part≥1 and no zeros; outside an O_T(1/N) neighborhood of the common center the weighted resolvent part has small modulus, leaving real constant 1+O_T(1/N). The cleared Laurent polynomial has its exact full degrees for large N (the top and bottom coefficients differ by O_T(1/N) from the original nonzero ones). Thus all adjusted probe roots lie in a bounded nonzero-height microscopic domain. This is an exact algebraic factorization for the retained integrands and no polynomial conditioning estimate is presumed. If a native closed-pulse design vector replaces Haar, the corresponding fixed-probe marked-field comparison requires its established finite-degree marked/gauge continuity; one should not automatically apply (7) to the non-Haar finite vector.

The right term in (2) is likewise an outgoing bounded rational determinant-ratio hierarchy by §1. The preceding complete fixed-order Beta representation and its absolute localization apply when this comparator product is factorized into its compact microscopic determinant probes (the whole positive old prefactor ≤1, which is the only prefactor bound used in the absolute localization; distinct centers and comparable fixed positive heights suffice for the resolvent-difference estimate). For arbitrary nonaligned roots one must retain the exact constants from the factorization; no unrelated individual positivity factors are assumed.

**Actual remaining challenge.** This converts the conditional output mark-renewal test into an explicit bounded collection of old signed neutral rational product evaluations, applied to the literal unperturbed spectrum, with deterministic finite auxiliary integrals. It removes the need to compute output eigenvectors, high-dimensional Haar weights or inverses of unstable interpolation matrices. But the new old expectations still probe true microscopic frequencies/order N, with one common root and unmatched native signed orbit terms. Neither this representation, nor short scalar trace prefixes, nor incoming Haar marks prove (2). The native output mark-renewal, density/no-first-mass-escape, unmarked Sine₂ and J₂ remain open. The central criterion is a new way to identify the actual target, not a mathematical solution of it.
