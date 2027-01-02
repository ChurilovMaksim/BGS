# Active multiheight polynomial logdet detector by finite internal-block inclusion–exclusion

Companion to6863a9ce's all-fixed-order physical aperture tensor. This detects a product of distinct active positive resolvent fields simultaneously, rather than holding all but one as unperturbed targets. It is an exact finite algebraic probe on copies of the same fixed U, with a precise physical exponential derivative realization; no new dynamics or stationary law is assumed.

Fix q local spectral parameters z_1,...,z_q in the unit disk, B_i=z_i U(I−z_i U)^−1, p_i=Tr B_i. On q internal copies of the original Hilbert space set D=diag(z_1 U,...,z_q U) and B=diag(B_1,...,B_q). The unperturbed U is identical in each copy. For a positive physical Q and internal subset S⊂[q], let K_S=1_S 1_S* (indicator vector in q internal dimensions), and block pulse Q_S^blk=K_S⊗Q≥0. The mathematical affine logdet response at the fixed spectral parameters is

    L_S^aff(t)=−log det(I−(I+t Q_S^blk)D),
    ∂_t^q L_S^aff(0)=(q−1)!Tr[(Q_S^blk B)^q].

Factor I−D to prove the exact series as in6863a9ce. Expanding the internal block trace, every term is Tr(Q B_{j_1} Q B_{j_2}...Q B_{j_q}) with j_a∈S, since all matrix entries of K_S within S equal one. Internal finite inclusion–exclusion forces every block label [q] to occur, hence exactly once in this degree q word. With normalization 1/q!, obtain

    H_q(Q)= (1/q!) Σ_S(−1)^(q−|S|) ∂_t^q L_S^aff(0)
        = ((q−1)!/q!) Σ_(σ∈S_q) Tr(Q B_{σ(1)}...Q B_{σ(q)}).    (1)

There is no physical assumption that the block probes are random spectra: this is a finite auxiliary determinant built from the same fixed U and the chosen local heights.

## Exact exponential physical realization of the affine derivative

The affine coefficient is a convenient algebraic device, not a claim that I+iφ Q_S^blk is a unitary phase pulse. It is obtainable exactly from finitely many derivatives of actual physical exponential block pulses with positive commuting directions. Indeed log(I+t Q_S^blk)=Σ_{j=1}^q (−1)^(j−1)t^j(Q_S^blk)^j/j+O(t^{q+1}). Thus define

    F_S(t_1,...,t_q)=−log det(I−exp[Σ_j t_j(Q_S^blk)^j] D),

with the true exponential Q^j positive commuting blocks. The affine degree-q coefficient equals exactly the degree-q coefficient of F_S evaluated at t_j=(−1)^(j−1)t^j/j. This is a finite polynomial in the mixed derivatives ∂^α F_S(0), Σ j α_j=q, with explicit coefficient q!∏_j[((−1)^(j−1)/j)^{α_j}/α_j!]. Each derivative is a physical direction derivative (real passive loss and real unitary phase, at zero) because Q^j≥0, commute, and can be pulsed by independent loss/phase parameters. Mixed signs in the formal substitution only define a finite linear combination of derivatives, not a physical negative-absorption experiment. Thus (1) is an exact calibrated response of physical exponential directions, with all same-site lower terms removed rather than silently ignored.

## Outer physical center permutation tensor and local scalar

Apply to H_q the outer inclusion–exclusion over q independent physical center vectors/matrices V_j with base P=VV*, using 6863a9ce's exact tensor T_q=(q!/N^q)Σπ w_π S_π, w_π=∏Tr P^{|cycle|}. For each σ in (1), the trace word contraction uses the q-cycle C on tensor factors; π composing with C gives products of cycle traces of B_{σ(j)}, all ordinary functions of U hence mutually commute. Exactly one π cancels C to identity, corresponding to w_π=Tr(P^q) and giving ∏p_i. This term is independent of σ; all other permutations are explicit lower cycle products (actual Tr∏_{j∈cycle}B_j, not scalar products). Therefore the outer contrast of H_q, after subtracting their finite exact contribution, is

    q!(q−1)! Tr(P^q) ∏_(i=1)^q (p_i/N).

The extra internal 1/q! normalization in (1) removes the redundant order count. This detects the active multiheight local product exactly at each common origin. Holding any opposite target product fixed and taking the calibrated real/imaginary phase-loss derivative combinations yields the corresponding complex mixed polynomial response. Arbitrary BH/event cutoff may be applied before origin averaging, because every identity is pointwise. One may now use explicit gap Fourier delay factors (e.g. actual U^k conjugations of individual insertions) in the cyclic block probes, but their exact tensor/clock correction must be authenticated for that use; no arbitrary scalar gap filter is asserted automatically.

All q are fixed, finite derivative orders; no uniform growing q, no Haar spectral substitution, and no response suppression is supplied. This is an exact physical scalar detector with a finite auxiliary block probe, not a proof of the exceptional scalar law or BGS universality.
