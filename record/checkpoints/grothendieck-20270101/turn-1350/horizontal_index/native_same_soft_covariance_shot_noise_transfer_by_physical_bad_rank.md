# The genuine soft covariance itself inherits uniform shot noise off N^o(1) physical directions

**Exact actual transfer, not full traceless gap.** The PRIOR uniform arbitrary-complex shot noise of the genuine native word law (maintained `mathematics/fixed-map/uniform_tangent_tomography.md`, Hermitian specialization) need not be applied only to an additional rotation of the rare seed. For the SAME selected soft covariance with near-Heisenberg genuine winding Hellinger cost, it holds uniformly on all physical density inputs supported off a physical subspace of rank N^o(1). This gives a concrete local test restriction on the actual soft CP dual, but no claim about high-rank commuting operator systems.

Use normalized physical HS and trace as in the maintained native theorem. For a trace-one real covariance Q on traceless Hermitians, use A=√Q ξ with standard real Gaussian ξ, independent of the actual shot-noise word w. Its collective displacement is not used in this transfer. Assume the law of (1) in the maintained native `uniform_tangent_tomography.md` is part of the actual winding mixture with fixed or subpower-positive weight (use inverse orientation since the variance theorem is for w* A w). Hence

    h=E_w ||u_w^* √Q u_w−√Q||_F² <=N^-1+o(1),
    E_w v_γ(w* Z w)>=κ_N tr_N Z², κ_N=N^-o(1)

for every deterministic traceless Hermitian Z and every density γ at that base. Here u_w=Ad_w. For fixed w use the coupled Gaussian A'=u_w^* √Q u_w ξ; its covariance is exactly that of w* A w. Then

    T=E_{w,ξ}(A'−A)² >=0,
    Tr T = N h <=N^o(1).                                    (1)

Let P_good be the physical spectral projection of T onto [0,κ_N/100], discarding its complement of rank <=100 Nh/κ_N=N^o(1). For every density γ supported in P_good,

    E_{w,ξ} v_γ(A'−A)<=Tr γT<=κ_N/100.

Because Z↦(Z−Tr γZ)√γ is a linear map with squared Frobenius norm v_γ(Z) for Hermitian Z, the ordinary L² triangle yields

    [E_ξ v_γ(A)]^{1/2}
      >=[E_{w,ξ}v_γ(A')]^{1/2}−[E_{w,ξ}v_γ(A'−A)]^{1/2}
      >= (9/10) sqrt(κ_N).

The last step uses the actual shot-noise test on each Hermitian draw A with independent w and average tr_N A²=1. Thus on every such γ,

    E_A v_γ(A)>=0.81 κ_N.                                   (2)

The discarded physical subspace is common to all γ, not chosen after a state or high-rank mode. On typical bases with genuine h=N^-1+o the bounds are pointwise; for initially integrated covariances Markov discards o(1) of the stated base mass before applying them.

Finally the actual soft moment S_Q is root-Hellinger close to I, ||√S_Q−I||²_{2,N}=N^-1+o, from the genuine one-copy first design. Discard its spectral eigenvectors where |√λ−1| exceeds e.g. κ_N/100; this costs physical rank N^o(1) too. Intersect both good RANGE subspaces (no assertion that their projections commute; dimension lost bounded by sum of codimensions). On the resulting common physical good range, for every unit vector v and P_v=vv*, put Y=√N(P_v−I/N). Its exact D_Q quadratic energy is 2 E_A v_{P_v}(A)>=1.62κ_N, and

    tr_N(Y² S_Q)=(1−2/N)<v,S_Q v>+1/N

because tr_N S_Q=1 and Y²=N(1−2/N)P_v+I/N. On the good range <v,S_Qv>=1+O(κ_N/30). Therefore the CP realignment Φ_Q(Z)=E A Z A satisfies

    <Y,Φ_Q Y>/||Y||² <=1−c κ_N                              (3)

for a numerical c>0 and large N. We have used only the physical root-marginal estimate, not a full op bound on S_Q beyond the retained physical subspace.

For phase-independent rank-one off-diagonal test matrices uv*, u,v in the same good range, one also has

    |<uv*, Φ_Q(uv*)>|/||uv*||²
      = |E_A <u,Au><v,Av>|
      <=1−c κ_N

by ordinary probability Cauchy and E|<u,Au>|²=<u,S_Q u>−E v_{P_u}(A), likewise v. These are quadratic numerical-range bounds along rank-one directions, not an operator norm bound on their linear span.

Important limitation: D_Q can have high-rank traceless zero modes even with uniform rank-one variance; an exact product factor clearly demonstrates this. The separate SHAae752c14 derivation of Hermitian shot noise is a redundant rederivation of that prior result, not a new native theorem. No argument here upgrades the native near-unit spectrum rank from arbitrary higher-rank eigenoperators, nor proves approximate factor extraction or Half.
