# Exact phase Fourier coefficients of actual positive reflected ratios from the true open compression and Schur field

**General exact bounded identity, not native phase-flatness.** For any finite unitary U, one fixed aperture vector v, and the actual family V_φ=(I+(e^{iφ}−1)vv*)U, the complete phase dependence of a positive aligned determinant ratio has explicit geometric Fourier coefficients in the scalar Schur field of the old aperture. Their prefactor is exactly the positive determinant ratio of the TRUE nonunitary compression Q U Q, not a surrogate inverse Gram or an arbitrary scattering model. The coefficients have uniformly bounded absolute sum, independent of old spectrum, aperture and N at fixed microscopic probe radii. Thus the phase-flatness route to weak Sine₂ (`general_first_mark_renewal_on_phase_interval_forces_sine2_mixture.md`) has an explicit common-origin signed phase-coefficient target. The actual native coefficient estimates remain open.

## 1. Exact resolvent/Schur/open determinant factorization

Use Q=I−vv*, C=Q U Q restricted to ran Q. Set P_{U*}(z)=det(I−zU*), P_{C*}(z)=det_(ran Q)(I−zC*), and for |z|<1 let G(z)=v*(I−zU*)^−1v, H=2G−1, S=1−1/G. Then |S(z)|<1 and S(0)=0 by Re H>0. Cofactor complementation gives exactly G=P_{C*}/P_{U*}. The actual unitary phase reflection satisfies

    P_{V_φ*}(z)/P_{U*}(z)= (1−e^(−iφ)S(z))/(1−S(z)),
    hence P_{V_φ*}(z)=P_{C*}(z)[1−e^(−iφ) S(z)].             (1)

These are the determinant lemma and the same Clark identity used in TRACE2025; no spectral assumption on C is needed. Fix 0<a<b, z=e^(−b/N+iθ), u=e^(−a/N+iθ) at the common origin θ (fixed spatial translates can be added simultaneously). Put A=S(u), B=S(z),

    Q_open=e^(−(b−a)) |P_{C*}(u)/P_{C*}(z)|².

The actual normalized positive reflected ratio equals

    Q_φ = Q_open · |1−e^(−iφ)A|²/|1−e^(−iφ)B|².            (2)

The open determinant factor satisfies Q_open≤1 for EVERY true contraction C (including repeated or unit-modulus dark eigenvalues). To check, for each root λ with |λ|≤1 and r_u≥r_z, the ratio |1−u barλ|²/|1−z barλ|² is at most r_u/r_z. Indeed the elementary exact inequality

    r_u |1−z barλ|² − r_z |1−u barλ|²
       =(r_u−r_z)(1−r_u r_z |λ|²)≥0,

because the cosine terms cancel when the two arguments have the same angle. Multiplying over dimension N−1 gives at most e^((b−a)(N−1)/N), canceled by the displayed normalization. This also covers zero roots. The original reflected unitary ratio is itself ≤1 for the same reason.

## 2. Exact phase coefficients and a uniform absolute sum

Expand (2) in w=e^(−iφ). Since |B|<1,

    |1−wB|^−2 = (1−|B|²)^−1 [1+Σ_(k≥1)(w^k B^k+bar w^k bar B^k)].

Multiplication by 1+|A|²−wA−bar w bar A and grouping the fixed coefficients yields the exact Fourier expansion Q_φ=Q_open Σ_(k∈Z) f_k w^k, with

    f_0 = 1+|A−B|²/(1−|B|²),
    f_k = B^(k−1)(B−A)(1−bar A B)/(1−|B|²), k≥1,
    f_(−k)=conjugate(f_k).                                    (3)

Thus the actual common-origin+aperture-phase Fourier coefficient is E[Q_open f_k]. This is a true physical expectation over the old U and v, not an expectation over independent origins at numerator/denominator probes.

For uniform bounds use Schwarz–Pick for the analytic disk Schur function S. The pseudohyperbolic distance δ=(A−B)/(1−bar B A) satisfies |δ|≤|u−z|/(1−bar z u)=(r_u−r_z)/(1−r_u r_z)≤d_(a,b)<1 uniformly all N. For example d=(b−a)/(b+a) works since that ratio is sinh((b−a)/(2N))/sinh((a+b)/(2N))≤(b−a)/(b+a). Then A=(B+δ)/(1+bar B δ), and exact cancellation gives

    |A−B|≤d(1−|B|²)/(1−d),
    |1−bar A B|≤(1−|B|²)/(1−d).

Consequently

    |f_k| ≤ C_(a,b)(1−|B|²)|B|^(k−1)   (k≥1),
    |f_0−1|≤C_(a,b)(1−|B|²),                                 (4)

and Σ_k |f_k|≤C_(a,b) using (1−|B|²)/(1−|B|)=1+|B|≤2. These bounds are stronger than simply bounding each coefficient and allow absolute Fourier integration against the actual Q_open≤1 uniformly in all arrays. At B=0 interpret B^0=1 and other positive powers zero. For any fixed product of m aligned positive ratios (possibly different fixed spatial centers), the phase Fourier coefficients are the convolution of the m sequences in (3) times the product of the true open positive ratios. Its absolute coefficient sum is bounded by the product of the constants in (4), again spectrum- and N-uniform. The intermediate index convolutions are absolutely defined. We do not assert uniform decay of the absolute tails as k→∞ for arbitrary arrays; B may approach unit modulus.

## 3. Concrete one-phase balance route, and actual physical obstacle

For unweighted positive ratio products at one fixed pair of radii and rational spatial test translates (the maintained determining family), it is sufficient to prove every nonzero fixed Fourier coefficient of their expected Q_φ tends to zero. Since each positive product is bounded in [0,1] and its common-origin expected derivative in φ has a uniform bound, this implies phase-flatness on the entire phase circle: on any subsequence the expected functions are equicontinuous and bounded and therefore have a uniformly convergent further subsequence; Fourier coefficients pass to its limit and all nonzero ones vanish, forcing the limit constant. The derivative cap follows from true eigenangle velocity (central first-mark source Eq7) and the bounded smooth per-particle logarithmic derivative of the positive ratio, whose expected marked total is its uniform period integral by exact unit marked intensity. Its inverse-square (indeed faster away from probes) tail is integrable with N-uniform bound. For products sum the finitely many caps. This argument needs no uniform absolute Fourier tail beyond (4). Since φ=0 recovers the original spectrum, phase-flatness gives weak stationarity at any interior fixed phase; one must handle the finite-density/gauge issue appropriately. The companion `general_unweighted_large_level_mixture_flatness_forces_sine_density_mixture.md` establishes arbitrary-density full phase-flatness implies a sine density mixture via complete weak Lévy semigroup and one bounded density detector. On unit-component-density laws the established one-phase uniqueness directly gives Sine₂. The normalized detector/marked criterion is available separately.

The physical meaning of (3) is cancellation of a global Schur phase against the true open compression positive ratios and local relative Schur fields. A sufficient stronger route would be asymptotic global rotation invariance of the joint Schur vector with those open ratio weights: simultaneously multiply all S(probe) by a common unit scalar; it rotates the phase index in (3) while preserving all relative probe products and the open prefactor. No such invariance follows merely because S(0)=0, nor from the standard pushforward-uniformity of the boundary angle of a finite inner function: that single uniform phase can be highly correlated with its local derivative/resonance data. Nor does an early short-time approximately zero Schur Taylor prefix (
    H(z)=1+2Σ_(m≥1)z^m v*(U*)^m v)
control its entire common-origin microscopic phase. The neutral convolution in (3) pairs actual holomorphic and anti-holomorphic coefficients at scales m~N, and the open ratio can carry the compensating high frequencies. The actual native prepared-open resonance anti-crowding theorem TRACE2038 controls count moments in fixed positive-width boxes, not the required joint Schur phase cancellation or open resonance mixing. Exact fixed-width opening beyond rank one or independent resampling of phases would change the model and is not substituted.

**Actual remaining step.** Evaluate these signed common-origin phase coefficients on the genuine native U_N (and prepared aperture v, or Haar comparator where justified) using its physical return records. The identities isolate a bounded open-compression/Schur observable, but no bound from the actual high-clock return coefficients, conditional first mark renewal, BGS weak Sine₂, or J₂ is proved here. The exact factors (1) are known Clark/cofactor algebra; the explicit phase coefficients and uniform absolute bounds (3)–(4) are the derived interface.
