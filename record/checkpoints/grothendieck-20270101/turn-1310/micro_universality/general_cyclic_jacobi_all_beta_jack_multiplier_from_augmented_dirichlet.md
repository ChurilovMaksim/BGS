# Exact all-beta cyclic Jacobi rank-one Jack transform by a single augmented Dirichlet integral

**Finite general theorem, not an actual native weak law.** Put g>0 (beta=2g), N≥2. Given N circle labels, apply the cyclic rank-one secular transition with weights W∼Dirichlet(g,…,g), and sample the independent winding phase φ∈(0,2π) with density proportional to sin(φ/2)^(Ng−1) exp(γ(φ−π)), γ∈R. Then on every Jack–Laurent symmetric eigenfunction indexed by a weakly decreasing integer signature λ=(λ_1≥…≥λ_N) its Markov eigenvalue is exactly

    r_λ(γ) = ∏_(i=1)^N (a+(N−i)g)_(λ_i) / (a+(N−i+1)g)_(λ_i),
    a=(1−Ng)/2−iγ,                                              (1)

where (b)_l is the ordinary integer rising factorial, including negative l by rational continuation. At γ=0 take the continuous limit of the complete product (individual factors can be singular). This formula follows from the prior Q_z Jack theory and a simple augmented-Dirichlet neutral-ratio factorization. For g=1 it telescopes exactly to the known Kieburg et al. Prop13 cyclic Jacobi multiplier. For γ≠0 the finite transition is injective on finite symmetric probability measures, and at |γ|≥cN it has a dimension-uniform inverse L²(CβE) bound on the Jack span ∑|λ_i|≤BN. These finite conclusions do NOT establish infinite/local weak-law backward uniqueness for general beta. Neither an actual native reflection law nor BGS is inferred.

## 1. Primary prior Q-operator and the correct physical circle transition

Kuznetsov–Mangazeev–Sklyanin, *Q-operator and factorised separation chain for Jack polynomials*, arXiv:math/0306242v2, PDF SHA256 08f1ef6f8d47ac0168075e24d55068fda480f45d4decd0174119fca9e7154de1, Theorem3.3 printed p.7 (trigonometric Dirichlet integral, Eq3.9), Eq3.25–3.27 pp.8–9 (cot Jacobian), Eq4.12 and Prop4.2 p.11 (circle Q_z), Theorem4.1 p.12 (Jack eigenfunctions), Eq5.2–5.3 p.14 (eigenvalue polynomial) give the prior input. Their angles u,v have period π and z=e^(2iγ_prior), where our φ=2γ_prior. Their residues ξ_j^T in Eq3.10, divided by sin(φ/2), are exactly the positive cyclic Dirichlet weights of the secular transition, as follows also from the explicit residue and Jacobian proof in `general_cyclic_jacobi_reflected_gap_determinantal_kernel_and_native_interface.md` §§1–2. Their notion Q_z is the actual probability transition with uniform g-Dirichlet marks and fixed phase φ, not an externally chosen Jack spectral kernel. The previously derived Jacobian formula is also the absolute-coordinate version of their Eq3.25–3.27; those trigonometric identities are not new here.

In particular the conditional fixed-phase Q_z has eigenvalue q_λ(z) on the Jack polynomial P_λ^(1/g), z=e^(iφ). Eq5.2 from the primary source can be written as the following expectation:

    q_λ(z) = E_W ∏_(i=1)^N [1+(z−1) S_i]^(λ_i−λ_(i+1)),
    S_i=Σ_(j≤i) W_j,   S_N=1,   λ_(N+1)=0.                    (2)

For partitions λ_i≥0 this is their Dirichlet polynomial functional exactly, since η_j=(z−1)W_j has moments (z−1)^Σk∏(g)_k/(Ng)_Σk. For arbitrary integral signatures, shift all λ_i by one integer C making a partition. Proposition4.3 Eq4.16 (physical determinant scales by z) gives q_(λ+C1)(z)=z^C q_λ(z); as S_N=1 the RHS of (2) obeys the same relation. Thus for signatures (2) is a Laurent polynomial: the only possibly negative exponent λ_N produces z^λ_N and all adjacent differences are nonnegative. It is valid also for repeated node labels by polynomial/finite spectral continuity. The cycle phase mixture is integral of this same Q_z, so its multiplier is the integral of (2).

## 2. Phase Fourier integrals are the formal beta moments

Let s=Ng−1>−1 and for integer l let

    I_l=∫_0^(2π) sin(φ/2)^s exp(γ(φ−π)) exp(i l φ) dφ.

There is a direct recurrence avoiding any special-function integral normalization. Differentiate sin(φ/2)^(s+1) exp(γ(φ−π)) exp(i(l+1/2)φ), whose boundary values both vanish and derivative integral is absolutely convergent since s>−1. Use cos(φ/2)e^(i(l+1/2)φ)=(e^(i(l+1)φ)+e^(ilφ))/2 and sin(φ/2)e^(i(l+1/2)φ)=(e^(i(l+1)φ)−e^(ilφ))/(2i). The integrated derivative is exactly

    (l+s/2+1−iγ) I_(l+1) = (l−s/2−iγ) I_l.

When γ≠0 all coefficients nonzero and I_0>0, so forward/backward recurrence yields for every integer l

    I_l/I_0=(a)_l/(a+Ng)_l,     a=−s/2−iγ.                     (3)

For γ=0 use continuous limit of these physical moments. Formula (3) means on every Laurent polynomial in z the circular phase average agrees algebraically with the ordinary real Beta(a,Ng) moment functional continued in a. No actual complex-a positive beta random variable is postulated.

## 3. Augment one gamma variable, then telescope cumulative ratios

First take real a>max(0,−λ_N), so the genuine independent Z∼Beta(a,Ng) and W∼Dirichlet(g,…,g) expectations of all Laurent monomials in (2) are finite. The standard independent gamma representation gives the augmented vector

    (Z,(1−Z)W_1,…,(1−Z)W_N) ∼ Dirichlet(a,g,…,g).

For each i, put T_i=1−(1−Z)S_i=Z+(1−Z)Σ_(j>i)W_j, with T_0=1,T_N=Z. By the Dirichlet neutral-ratio identity the successive reverse cumulation fractions B_i=T_i/T_(i−1) are mutually independent with B_i∼Beta(a+(N−i)g,g). For an elementary proof, use independent unnormalized Y_0∼Gamma(a), Y_j∼Gamma(g); successively split the normalized tail sum of (Y_0,Y_(i+1),…,Y_N) versus removed Y_i inside the larger sum. Beta–gamma independence of the fraction and larger sum follows by the two-variable density change of variables, and the collection of fractions is then independent by backward induction (or recursive gamma factorization, beginning at the smallest tail). Because T_i=∏_(j≤i) B_j,

    ∏_i T_i^(λ_i−λ_(i+1)) = ∏_j B_j^λ_j.

Taking the independent one-dimensional beta moments proves (1) for such real a. Both the left formal Laurent moment functional of q_λ and the right product are rational in a for fixed g,N and integral signature, so equality on that nonempty real interval gives an identical rational function. At a=(1−Ng)/2−iγ with γ real nonzero there are no singular factors (they are integer products of nonreal quantities). Formula (3) now gives the actual physical circular mixture eigenvalue; at γ=0 dominated continuity for the fixed finite Laurent polynomial gives its unique continuous value.

For g=1 write s_i=a+N−i=(N+1)/2−i−iγ (the index i here is integer; imaginary unit in −iγ). The ratio (s_i)_λ/(s_i+1)_λ=s_i/(s_i+λ) holds for every integer λ where defined and extends rationally. Thus (1) is precisely the centered sea/shifted frequencies product of Kieburg–Li–Zhang–Forrester, arXiv:2012.11993v2, Proposition13 Eq2.4.23, pp.20–21. This consistency includes the central l'Hôpital interpretation and both parities.

## 4. Finite injectivity, and a uniform spectral-degree bound away from the central phase

If γ≠0, each r_λ is nonzero. The Q_z Jack polynomials with determinant shifts linearly span the symmetric Laurent polynomials; these in turn are uniformly dense in continuous symmetric functions of N circle labels, by ordinary Fourier polynomial approximation and permutation averaging. Hence if two input symmetric finite laws have equal actual outgoing laws they have equal Jack expectations (divide by the nonzero multipliers), then agree on all continuous symmetric functions and are equal as unordered spectrum laws. This finite statement does not require the β-reference invariant law. For γ=0 finite injectivity is not asserted (g=1 exact zero multipliers exist).

For any integer shift λ_i, use the ratio of rising factorials in (1). When λ_i≥0, each factor translates a nonreal z by real g, and its log modulus variation is bounded by ∫_0^g |z+t|^-1 dt ≤g/|γ|. When λ_i<0 the inverted products give the same bound per unit |λ_i|. Consequently

    |log |r_λ(γ)|| ≤ (g/|γ|) Σ_i |λ_i|.                       (4)

If |γ|≥cN and Σ|λ_i|≤BN, the exact finite multipliers and their inverses are bounded in modulus by exp(gB/c). Jack–Laurent signatures are orthogonal for the actual CβE inner product (earlier primary Eq2.23; determinant shifting reduces any pair to polynomial signatures, since determinant powers have modulus1), so this is a genuine uniform inverse L² norm bound on that finite-degree span, not a count/process limit. The phase law for γ_N/N→q≠0 concentrates at the unique φ∈(0,2π) satisfying q=−(g/2)cot(φ/2), by the same strict-concavity argument as the beta2 proof. The noncentral phase inverse bound can be useful with an actual strong input comparison on a Fourier/Jack degree band. L²(reference) inverse boundedness, however, cannot by itself turn merely weak outgoing local convergence into input convergence: no uniformly bounded or weakly continuous local inverse test is asserted.

**Attribution and exact open scope.** The Q_z spectral transform for fixed phase is prior work, and the beta–gamma neutral-ratio identity is classical. Our derivation combines them to evaluate the entire independently tilted Jacobi phase mixture by a single added beta variable, explicitly extending the known g=1 rational formula. No priority claim beyond this derived representation is made without a literature search of general beta cyclic Jacobi transforms. The previously established beta2 one-step weak-law backward theorem uses the SPECIAL signed-ratio differential dual and inherited moment boundary conditions; this finite all-beta result alone does not reproduce those arguments. In particular it provides no actual reflected-output Sine₂ premise for the literal fixed BGS operator.
