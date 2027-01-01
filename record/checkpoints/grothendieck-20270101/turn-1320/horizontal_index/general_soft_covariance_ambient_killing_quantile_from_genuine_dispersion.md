# Ambient Killing-form quantile of a genuine soft Lie covariance from its near-Heisenberg Hellinger rate

**Unconditional on algebra support, but not a full Lie-ideal gap.** The same selected genuine soft covariance on a small actual additive tangent packet has a quantitatively small approximately central sector inside its soft spectral core. This follows from genuine self-dispersion, Gaussian Wick/Jacobi and Hellinger coupling without any rounding, exact matrix algebra, Lie assumption or individual op bound. It controls the ambient form on the packet itself, not the endomorphism form needed for ideal rounding, nor the projected Lie bracket when existing outgoing closure is too weak. No native Half or universality asserted.

## 1. General finite inequality

Work in the real traceless one-body Hermitian space H with normalized physical trace and real HS inner product. Let Q≥0 have operator-space trace1, and let S_Q=E_{A~Q} A², M=||S_Q||op (>=1). The notation A~Q means a centered real Gaussian with covariance Q. Fix a genuine physical unitary law g; u_g=Ad_g is a real orthogonal action. Assume

    E_g ||[Y,u_g Y]||_{2,N}² >= κ ||Y||_{2,N}⁴, Y∈H,
    h=E_g ||u_g sqrt(Q)u_g* - sqrt(Q)||_F².

Here κ>0 and no symmetric-law assumption is needed. Write D_Q as the positive real quadratic-form operator characterized by

    <Y,D_Q Y>=E_{A~Q} ||[Y,A]||_{2,N}².

For any trace-one covariance R satisfying R<=c Q (hence c>=1), we claim

    κ <= 7c Tr(R D_Q) +24 c² M h.                        (1)

Proof. Set v_0(R)=E_{Y,Z~R independent}||[Y,Z]||² and v_g(R)=E||[Y,u_g Z]||². The Gaussian self-dispersion inequality of the companion
`../native_covariance/general_independent_Gaussian_Jacobi_Lie_Ward_amplification.md`
§1, equations (3)–(5), gives κ<=v_0(R)+3 E_g v_g(R). Its coherent Wick term is bounded by v_0+v_g using the exact Jacobi trace relation; the self-dispersion input is valid on every traceless Hermitian Gaussian draw. Jensen E||Y||⁴>=1 supplies the normalization.

By positive quadratic-form domination in the second covariance, v_0(R)<=c Tr(R D_Q). For each fixed g let ξ be a standard Gaussian in H, independent of Y~R. Couple the actual two Gaussian covariance matrices by A=√Q ξ, A'=u_g√Q u_g* ξ. Then A' has covariance u_g Q u_g*, and E||A'-A||²=h_g (the exact squared Hellinger cost of this g in operator-space Frobenius norm). Because S_R=E Y²<=c S_Q, the matrix inequality

    E_Y ||[Y,Z]||² <=4 c M ||Z||²

holds for every deterministic Hermitian Z by squared triangle and cyclic trace. Applied to the independent difference A'-A, this gives E||[Y,A'-A]||²<=4cM h_g. Hence

    E||[Y,A']||² <=2 Tr(R D_Q)+8cM h_g.

Since u_g R u_g*<=c u_g Q u_g*, quadratic-form domination yields

    v_g(R)<=2c Tr(R D_Q)+8c² M h_g.

Insert both estimates into κ<=v_0+3 E v_g to prove (1). All traces of covariances/forms here are ordinary operator-space traces on the real normalized-HS matrix space. No use of exact Lie closure.

In particular if 24c²Mh<=κ/2 then Tr(RD_Q)>=κ/(14c). For a nonsymmetric g law use precisely the given h and dispersion of that law. If dispersion is present as a subpower-weight branch in a larger law, restrict h to that branch (pay its inverse weight) and use its actual κ.

## 2. Spectral quantile inside an arbitrary soft core

Suppose Q>=q P_E with d=dim supp Q, dim E=d−m_core, q>0. For any m-dimensional subspace W⊂E, choose R=P_W/m, c=1/(mq) (indeed mq<=1 by trace1). Let τ_m be the average of the m smallest eigenvalues of P_E D_Q P_E on E. By choosing the span of these eigenvectors in (1),

    κ <= 7 τ_m/(mq) + 24 M h/(m² q²).                     (2)

Thus for any λ>=0, if the multiplicity m(λ) of eigenvalues <=λ in that core is positive, it obeys

    κ <= 7λ/(m(λ)q) +24Mh/(m(λ)² q²).

At least one summand on the RHS is >=κ/2, hence

    m(λ) <= max(14 λ/(κ q), sqrt(48 M h/κ)/q).             (3)

This exact finite quantile shows why trace-one Hellinger, rather than a bare operator norm closure, is useful. A small covariance eigenvalue can amplify errors, but only through the explicit factor c.

## 3. Native near-Heisenberg consequence and precise remaining gap

For the same actual selected soft log-bin tangent packet of turn-0538, the chosen taper core satisfies d<=N^{1+o(1)}, q>=d^-1 exp(-C_B w), m_core<=d exp(-(B-1-o(1))w), w=(log N)^.9. Its actual squared winding Hellinger mean is h<=N^-1+o(1), M<=polylog N. The genuine uniform self-dispersion branch has κ>=N^-o(1) from TRACE2650/full_lie_dispersion. Use exactly the same base and the same covariance Q; no separate selection of an approximate support.

Then (3) implies, for every fixed 0<a<=1/2,

    #{eigenvalues of core-compressed D_Q <=N^-a}
      <= d N^-a+o(1) + d N^-1/2+o(1).

In particular for a=1/2 the count is <=d N^-1/2+o(1)<=N^{1/2+o(1)}; when d is much less than sqrt(N), the bound can even force absence of such eigenvalues. The discarded soft spectral core rank m_core is a separate subpower-small quantity and must not be added as though it were N^{1/2+o(1)}. For a varying subpower threshold e^-D w one obtains a subpower intrinsic ambient gap outside a vanishing fraction of the core by choosing D>C_B plus the relevant κ-loss. This last specification only works when κ's inverse is e^o(w), e.g. inverse polylog as in the actual branch, not from an arbitrary N^-o(1) without that rate.

The conclusion is an ambient Killing-form quantile inside the actual core, not a projected-bracket stability theorem. In the exact closure case V Lie it directly bounds the near-center of V. In the actual almost-Lie case D_V tests P_V[A,Y], and D_Q-D_V is positive with Tr Q(D_Q-D_V)=ζ, the outgoing self-bracket energy. For R<=cQ, (1) only implies Tr RD_V>=κ/(14c)−cζ when the Hellinger condition is satisfied. Existing logarithmic ζ can exceed κ, and this does NOT justify a projected Killing gap. The stronger ideal-rounding gap concerns [ad_A,F] on endomorphisms of the actually generated Lie algebra, not D_Q itself. Neither follows from (2) without another structural argument. The new estimate locates a quantitatively sparse approximately central sector without identifying any exact compact model, and does not resolve actual counterpart rank o(N).
