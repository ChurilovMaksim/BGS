# Unitary renewal, contact-phase spectral averaging and native generator-basis rank

**Scope.** Exact finite operator theory, plus an actual algebraic rank result on the 41 tower conditional only on named prior registered source theorems. Neither the Kac mean nor this rank conclusion gives a quantitative contact-free gap, microscopic spectral-flow law, the canonical signed residual, or Sine₂. The original signed return-shell identities already occur in TRACE934; here the positive contact-phase averaging, delay relation, native rank and tail obstructions are the new useful strands.

## 1. Quantum renewal and contact-phase measure

Let Q be a finite-dimensional unitary, P orthogonal rank r, R=I−P, A=RQR restricted to Ran R. Set F_t=P Q(RQ)^{t−1}P, t≥1, and F(z)=Σ_{t≥1}z^t F_t. In block form Schur complement gives exactly

    det(I−zQ)=det(I−zA)det(I_P−F(z)),
    F(z)=z S(z), S(z)=PQP+zPQR(I−zA)^−1RQP.

Write B_z=(I−zA)^−1RQP, Q(v+z B_zv)=S(z)v+B_zv. Norm identity implies S Schur and S(e^{it}) unitary where A resolvent exists. Remove the dark Q-invariant subspace orthogonal to P, which cancels from the determinant ratio. On the active P-cyclic subspace A is strictly inside the disk (an eigenvector of unit modulus would be dark). Thus boundary formula well-defined. Taking formal powers at zero,

    Tr Q^m−Tr A^m = Σ_{k=1}^m (m/k) Σ_{t₁+…+t_k=m} Tr(F_{t₁}…F_{t_k}).

These are exact CYCLIC signed returns with weight m/k, not naive division by contacts. For V=RQ, I−VV*=P, telescoping yields Σ_{k≥0} V^k P V*^k = I_active. Also ||F_t||_F²=||V^{t−1}P||_F²−||V^tP||_F², so Σ_t F_t*F_t=P and Σ_t t||F_t||_F²=dim active. In particular P cyclic and r=N on Q=Ad U (dimension N²) gives exact mean positive return clock N.

For contact-phase rotation Q_φ=(R+e^{iφ}P)Q, let σ_φ be the spectral probability putting mass ⟨ψ_j,Pψ_j⟩/r at normalized eigenphase θ_j(Q_φ), with multiplicities and basis-independent spectral projections. Resolvent compression P(I−zQ_φ)^−1P=(I−e^{iφ}F(z))^-1. Poisson average σ_q=∫P_q(φ)σ_φ dφ/(2π), 0≤q<1, has Herglotz

    H_q(z)=r^-1 Tr[(I+qF(z))(I−qF(z))^-1]=1+2Σ_{m≥1} h_{m,q} z^m.

The uniform average σ_0=Haar exactly, so ((1−q)/(1+q))Haar≤σ_q≤((1+q)/(1−q))Haar. Return determinant

    −log det(I−F(z))=r ∫_0^1 (H_q(z)−1)/(2q)dq,
    Tr Q^m−Tr A^m=mr ∫_0^1 h_{m,q}dq/q.

Boundary crossing formula: let e^{iγ_l(θ)} be eigenvalues of F(e^{-2πiθ}), and φ_l(θ)=−γ_l mod2π. Det identity implies exactly r active crossings counting multiplicity; phase velocity dθ_j/dφ=⟨ψ_j,Pψ_j⟩/(2π)>0 on active eigenspaces, zero only for dark (versions at crossings use total multiplicity). Coarea or the Herglotz boundary identity gives

    dσ_q/dθ = r^-1 Σ_l P_q(φ_l(θ)).

If F(1)=I and J=P|ker(I−Q)_active is an isomorphism onto PH, Wigner–Smith time delay T(0)=I+B_1*B_1=(J^-1)*J^-1=(PΠ_1P)^−1. This follows by the polarization of the above norm identity, S(w)*S(z)=I−(1−bar w z)B_w*B_z, and Q(v+B_1v)=v+B_1v. For a coordinate diagonal P and Q=Ad U, J maps eigenprojector diagonal basis to the probability matrix W_{i,a}=|ψ_a(i)|², so T(0)=(WW^T)^−1.

## 2. Native generator-basis rank on N=41^n

Use the actual generator A_N eigenbasis (not the split position basis of TRACE1191); the prior TRACE826 source `mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md` §4 formula for valuations of all principal minors of M̃ certifies every principal minor Δ_I≠0, and §5.2 gives U(X)=diag(X^{ν_i})M̃, actual X*_i algebraic-frequency exponentials at fixed τN, LW multiplicative independence after grouping genuine frequency basis. Toric weights admit distinct a_i=w·ν_i; reorder decreasing. Thus d_i=t^{a_i} at toric test X=t^w. Introduce external row factors η_i in a complex polydisk |η_i−1|≤ρ<1 solely for derivative calculation, reset to1 afterward; no independence of actual d_i assumed. The elementary symmetric coefficient e_k(diag(d_iη_i)M̃)=Σ_{|I|=k} Δ_I ∏d_iη_i has uniform dominant top-k subset.

At scale λ=d_j z, the exponent max is attained exactly at k=j−1,j. After factoring the dominant power, characteristic polynomial tends uniformly on bounded z and η to

    (−1)^{j−1} Δ_[j−1] ∏_{i<j}η_i · z^{N−j}(z−η_j Δ_[j]/Δ_[j−1]).

Rouché on discs isolating the nonzero root gives one simple holomorphic root and λ_j/(d_j η_j)→Δ_[j]/Δ_[j−1] uniformly on a slightly reduced polydisk. Non-Hermitian simple spectral projector P_j obeys left row-scaling Feynman–Hellmann ∂logη_i logλ_j=Tr(E_ii P_j). Cauchy differentiation of the uniform holomorphic normalized asymptotic yields diag P_j→e_j. Therefore the Laurent polynomial

    D(X)=det[(U(X)^k)_{ii}]_{i=1..N,k=0..N−1}
        =det[diag P_j] · Vandermonde(λ_j)

is nonzero on the actual toric subvariety, because external η reset to1 before evaluating at large t. Evaluating at literal exponential frequencies via LW gives D(X*)≠0. Native U unitary, so W=|ψ_j(i)|² is invertible. This closes the generator-basis rank at eigenphase 1. The split positioning rank is a different question, not implied.

If full-support eigenvectors in this algebraic basis and simple offdiagonal Q-eigenphases follow from TRACE1743 and TRACE1005 as prior registered theorems, P cyclic on all Q eigenspaces: eigenvalue1 multiplicity N, rank W injective; all other Q gaps simple with diagonal component of |ψ_a><ψ_b| nonzero by full support. Then active dimension N², F(1)=I_N, exact Kac meanN and T(0)=(WW^T)^−1. No quantitative bound on W singular values or A resolvent follows from invertibility; this is a finite exact rank result. Independent full proof audit requested.

## 3. Native tail criterion and sharp adverse controls

For local smooth band weight w, g(t)=t w(t), r=N, normalized canonical return term expressed via μ_N,q=N times scaled periodic pushforward of σ_q:

    V_return = ∫_0^1 q^-1∫ hat g(−x)(dμ_N,q−dx)dq,

with real parts where needed. At q separated from1 uniform local domination; q→0 tail O(q) from σ_q−Haar. For q near1, integrate Poisson kernel difference exactly, K_ε(φ)=2log|1−(1−ε)e^{iφ}|−2log|1−e^{iφ}|. For antiderivative G of k(x)=Re hat g(−x) (Schwartz since g support away0), Θ_N(φ)=r^-1Tr G_N(Q_φ), G_N(θ)=Σ_l G(N(θ+l)). Phase velocity gives Φ_N(φ)=∫k dμ_N,φ=2π Θ_N'(φ). The tail equals ∫K_ε Θ_N'(φ)dφ. Since |K'_ε|≤C ε²/(|φ|(ε²+φ²)), uniform microscopic Hölder flow |Θ_N(φ)−Θ_N(0)|≤C|φ|^α would imply tail O(ε^α) by parts. Rank-r perturbation alone gives only min(N|φ|,1), insufficient.

More concrete sufficient resolvent/overlap estimate: exact I−F(z)*F(z)=(1−|z|²)(I+|z|² B_z*B_z). Schatten Hölder |Tr F^k|≤Σ s_j(F)^k implies Re Tr[(I+q e^{iφ}F)(I−q e^{iφ}F)^−1]≤4Tr(I−F*F)^−1. At z=e^{-s/N+2πiθ}, |θ|≤L/N, if actual ||(I−A)^−1|| and ||(I−zA)^−1||=O(N) and stationary overlap Tr(PΠ_1P)=O(1) (IPR sum), B_z=(I−zA)^−1(I−A)B_1 with comparable bounded factor/inverse for fixed L,s. Then Trace inverse defect bounded using T(0)^−1 and r(1−|z|²)≈1, uniformly φ,q, implies local density cap and microscopic flow Lipschitz, subject to control of far x test tails. Neither metric premise is established by exact W invertibility.

Counterexamples: even Q=Ad U with U diagonal Nth roots, choose P one basis vector per N cyclic-shift components; A nilpotent, F_N=I, Kac meanN, yet raw canonical V=0 and J₂=−4 not−4/3. Stronger q-tail example odd N=LM,L→∞, L=o(N), U0 diagonal Lth roots each multiplicity M. Q0 decomposes N²/L L-cycles; P0 includes scalar fixed line and one vector in each of N−1 other cycles. Then F0(z)=z⊕z^L I_{N−1}, centered early return zero for t<L. Perturb diagonal phases and P by e^-N generically fixing scalar, achieving simple eigenangles/gaps and full cyclic rankN; transfer change radial z=e^{-s/N-2πix/N} ≤O(N²)e^-N. Hence for fixed q<1 μ_{N,q}(x)→(1+q)/(1−q) constant on compact x; damped return coefficients q^{m/L}→0. Yet undamped canonical return N^-2Σ_m w(m/N)[1+(N−1)L 1_{L|m}]→∫w=8/3. Kac mean exactlyN and strong short-return control do NOT control q↑1 uniformity. This is not frozen native counterexample; it shows why positivity and rank alone cannot yield signed plateau.

## 4. Independent finite controls

27 random Ad U Schur determinant errors ≤2.20e−15; 54 explicit all-composition cyclic sums m≤6 ≤2.71e−15; 27 defect identities ≤7.22e−15; boundary unitary, crossing, delay Gram, Poisson averaging, Lyapunov Kac and Smith derivative replays all passed. Explicit L=101,M=1001,N=101101 undamped 2.666656..., q=.8 damped≈2.53e−126. Toric rank: 9 exact rational Cayley orthogonal matrices N=3,5,7, 495 principal minors nonzero; restricted one-dimensional d_i=X^{N−1−i} (dependent frequencies) all 9 exact moment determinants nonzero. 100-digit eigenprojector maps approach identity, max at t=10 .4715,100 .2373,1000 .05395,100000 6.388e−4; external row-factor finite difference derivative agrees Feynman–Hellmann to1.39e−41. Six adverse missing-minor controls (cyclic permutation rank1 and pair swap rankN−1). These are independent worker reports, not a local replay log or asymptotic computation for τ=10^-80.

## 5. Radial contact-tail control from positive Abel overlap alone

This sharpens §3: no nonnormal A resolvent or smallest singular value of W required. Let G(z)=P(I−zQ)^−1P=(I−F(z))^-1, Re G≥I/2 for |z|<1. Then exactly

    L_1(z)−L_q(z)=log det[q I+(1−q)G(z)],   L_q=−logdet(I−qF).

For Q=Ad U in a Hermitian-real basis and diagonal P, baseline G(ρ) at ρ=e^−s/N is real with accretive analytic logarithm real trace. Subtract baseline (it vanishes against the canonical odd Fourier multiplier). The accretive segment inverse norm ≤2 proves

    |Im(L_1(z)−L_q(z))| ≤ min(πr/2, 2(1−q)||G(z)−G(ρ)||₁).

For z=ρ e^{ix/N} use spectral projections Π_λ of Q and

    B_N=Σ_λ Tr(PΠ_λP)/|1−ρλ|², K_N=B_N/(N r);
    ||G(z)−G(ρ)||₁/r ≤ C_s |x|(1+|x|)K_N,

since |1−ρλ|/|1−zλ|≤1+|z−ρ|/(1−ρ)≤1+C_s|x|. For the canonical tent w, k_N(x)=N^-1Σ_m(m/N)w(m/N)e^{sm/N}sin(mx/N) has bound C_s/(1+x²) for |x|≤πN (second-difference total variation estimate). Exact radial coefficient identity V_R(q)=(πN)^−1∫_{−πN}^{πN} k_N(x) Im L_q(ρe^{ix/N}) dx. Therefore

    |V_R(1)−V_R(q)| ≤ C_s(r/N) min(1, sqrt((1−q)K_N)).

For smooth rapidly decaying Fourier weight improve to O((1−q)K_N). The single native projected critical Abel cap B_N=O(N²) (r=N) suffices for uniform q↑1 without any inverse overlap or contact resolvent requirement. Existing TRACE1978 older arc yields B_N≤C[N²·N/L+L²N] and K_N=O(N/L) at the usable L; at least a shrinking thin strip q_N=1−o(L/N) is then negligible. No fixed q→1 control from this old cap. This is a more economical concrete native target. Independent audit pending, canonical tail sign and factor stated explicitly.

## 6. Weak spectral tightness suffices, not total Abel trace

Let T_N=P|I−ρQ|^−2P, positive. For M>0 project P' onto eigenvalues ≤MN, discarding k_N(M) directions. The accretive matrix qI+(1−q)G has log determinant whose imaginary part changes at most π k_N/2 after compressing to P': block Schur complement accretive with same lower bound (test full block on vector cancelling the first component), hence its log sum of arguments bounded by π k_N/2. P' is real in Hermitian basis since T_N real. Compressed Abel trace ≤MN rank(P'), and the previous radial-tail argument gives

    |V_R(1)−V_R(q)| ≤ C_s [k_N(M)/N + min(1, sqrt((1−q)M))].

Therefore uniform q↑1 follows already from lim_{M→∞} limsup_N k_N(M)/N=0, allowing diverging Abel trace from o(N) extreme directions. Equivalently weak tightness of Re G(ρ) = (I+(1−ρ²)T_N)/2. A bounded normalized logdet G(ρ) suffices via accretivity and determinant modulus ≥det Re G (Re G≥I/2). Current arc cap only gives Markov bound k_N/r≤C N/(L M); no actual spectral tightness theorem claimed. This is the effective-rank condition far weaker than bounding smallest overlap singular value or a nonnormal complementary resolvent.

## Priority correction (independent source reconciliation)
The generator-basis overlap invertibility by imaginary-scale toric Jacobian and Lindemann–Weierstrass is already explicitly established in TRACE1112, `native_energy_transfer_shifted_windows_and_phase_plate_volume.md` §3 (credited TRACE544/FM008). It is not a new theorem here. The present contribution is its use with gap separation and projector support to obtain full contact cyclicity, the exact stationary Schur/Smith coefficient T(0)=(WW^T)^−1, and the Abel tail/phase criteria. TRACE1112's determinant upper and TRACE1389's qualitative microscopic generator-window uncertainty do not give the needed bulk metric estimate.
