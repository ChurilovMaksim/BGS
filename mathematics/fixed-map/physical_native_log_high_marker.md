# Actual log-block high marker moments and almost-maximal sparse endpoint deletion

Registered scope: **BGS-TRACE-962**.

Original fixed-strength odd-N U_N and Ad U_N. See [the native longer chord theorem](physical_native_long_chord_angle_law.md) for the angle law and the analytic singular-set inputs. The new high moment permits any fixed power saving in the COUNT of retained endpoint pairs, with a shorter (still positive constant times log N) block length. There is no assertion for a sparse mask of the hidden inner trajectory, for a full dense block, or for a pointwise Heisenberg echo.

## 1. Exact finite high-order Egorov with bounded differential order

Write Q_N(f)=sum_v fhat(v)D_v for the raw Weyls, h=N^-1 for powers (the usual physical hbar has the fixed 2 pi factor). Absolute Fourier convergence is used. Because the raw product D_v D_w=e_N(Omega(v,w)/2)D_(v+w) holds for all integer lifts with their exact aliases, the forward observable kick generator -iN[A_N,Q_N(f)] has coefficients 2N sin(pi Omega(v,w)/N) ghat(v) fhat(w). Here Omega((k,l),(k',l'))=k'l-kl'; its leading term is the actual derivative L_0 f=Z_g·grad f with Z_g=(-g_p,g_q)/(2 pi). Taylor expansion at any fixed order R gives

    -iN[A_N,Q_N(f)] = sum_(j=0)^R N^-2j Q_N(L_j f)
                                      + O_R(N^-2R-2 ||f||_C^s),    (1)

for some fixed sufficiently large s, in ordinary operator norm. The coefficient L_j is a smooth differential operator of exact order at most 2j+1 on f. The Fourier remainder is summable because the native g has finite support and the absolute remainder is <=C_R N^-2R-2 |Omega|^(2R+3); no representatives or false cutoff in the raw aliases are used.

For one kick solve b_0(s)=f∘C_s and successively

    dot b_r = L_0 b_r + sum_(j=1)^r L_j b_(r-j),   b_r(0)=0.

Duhamel with L_0 shows that b_r(s) is a smooth coefficient combination of (∂^α f)(C_s x) with |α|<=3r: each source L_j increases original f derivative order by at most 2j+1<=3j, and the composed flow between sources is exact. Fixed Sobolev/sup norms cost only finite constants on the short physical kick interval. Inserting the truncated expansion into the true observable ODE and applying (1) at order R-r for b_r gives operator error O_R(N^-2R-2 ||f||_C^s) with sufficiently large fixed s, by unitary conjugation Duhamel. Exact bare M covariance pulls the resulting symbols back by L. Thus each one-step operator E_r on symbols has the form sum_(|α|<=3r) a_(r,α)(x)(∂^α f)(F x) where F=C_tau L, and E_0 is f∘F.

Iterate to arbitrary integer t with coeffs b_(r,t+1)=sum_(j=0)^r E_j b_(r-j,t). Then

    U^-t Q_N(f) U^t = sum_(r=0)^R N^-2r Q_N(b_(r,t))
                       + O_R(N^-2R-2 e^(D_R t) ||f||_C^s),         (2)
    b_(r,t)(x)=sum_(|α|<=3r) a_(r,t,α)(x)(∂^α f)(F^t x).

For precision, in proving the norm bound use a fixed finite hierarchy of C^(s_0+3(R-r)) norms for b_(r,t), with s_0 large enough for all one-step remainders. E_j maps the requisite source level boundedly to the target, so the hierarchy norm grows by at most one fixed constant per physical step. Exact unitary conjugation telescopes the remainders, and the extra t is absorbed in a larger exponential. The differential representation follows by the chain rule and order counting at each step. This is a fixed-order symbol construction, with arbitrary fixed R, not a phase expansion on logarithmically many branches.

## 2. Vanishing-order multiplier applied to a periodized Gaussian

Use the exact periodized Gaussian of FM-013, with initial mesh z and unit normalization. These mesh states are the finite Weyl translates of the normalized fiducial, so their projector average is exactly I/N. The periodized plane Weyl intertwining and the uniform weighted sampling estimate of that source apply without approximation.

If a smooth periodic symbol b vanishes to order m at z (all derivatives of order <m zero there), then its exact quantization on that packet satisfies

    ||Q_N(b) psi_z|| <= C_m N^-m/2 ||b||_C^(m+6).             (3)

Here is a direct proof. Move the plane packet to its center and rescale by sqrt(hbar), hbar=(2 pi N)^-1. The v-th plane Weyl mode is the scalar e(v·z) times exp(i sqrt(hbar) L_v) on the unscaled Gaussian, with L_v a real linear position/momentum operator whose coefficients are homogeneous linear in v. Taylor expand its exponential on the Gaussian through degree m-1. The coefficient of each degree ℓ is a linear combination of derivatives of b of order ℓ at z, because L_v^ℓ is homogeneous polynomial of degree ℓ in v even before reordering its position/momentum factors. They all cancel. The integral Taylor remainder consists of (sqrt(hbar))^m L_v^m g_0, a polynomial-Gaussian of degree <=m with coefficients O_m(|v|^m), translated and modulated by a Weyl of size O(sqrt(hbar)|v|). Its sup norm weighted by (1+|y|)^2 is bounded by C_m N^-m/2 (1+|v|)^(m+2); the possible displacement only costs the latter two powers. Periodized sampling sends this weighted envelope to a vector with norm bounded by the same uniform constant, as verified in FM-013 (the mesh sum of (1+|y|)^-2 is O(N sqrt(hbar))). Sum absolute Fourier coefficients with those weights; C^(m+6) more than suffices in dimension two. For m=0 use the ordinary Fourier Wiener bound. This establishes (3) directly on the actual finite packet.

Let W be either basic Weyl center marker. For any λ of modulus one, f_λ(z)=(e(z_j)-λ)^K quantizes exactly to (W-λ I)^K. Choose λ equal to the corresponding coordinate character of F^t z. The f_λ family has uniformly bounded fixed derivatives, and f_λ vanishes to order K at F^t z. Therefore each b_(r,t) in (2) vanishes to order m_r=max(K-3r,0) at z. By (3), its packet term is <=C N^(-2r-m_r/2) e^(D t), which is at most C N^-K/2 e^(D t) since 2r+max(K-3r,0)/2>=K/2. With any fixed R satisfying 2R+2>=K/2, the remainder in (2) obeys the same bound. Thus the original exact propagated packet has for every fixed K the high moment

    ||(W-λ I)^K U_N^t psi_z|| <= C_K N^-K/2 exp(D_K t).       (4)

All N-dependence in (4) is explicit apart from the chosen fixed constants. No all-order or time-uniform FIO theorem is used.

## 3. Regular block coefficient bound approaching N^-1

Use the exact packet trace (3) of the outer-graph note, with the current centered Gaussian mesh frame. If the two propagated centers in the entry T^t(C,B) have mismatch >r, some basic marker eigenvalues differ by >=c r. Translation by D_C changes the exact center marker eigenvalue by the Weyl scalar. The spectral projection of this unitary marker onto the chordal ball of half that separation about one eigenvalue bounds the other state's component there by (2/(c r))^K times its high-moment norm; the complement analogously bounds the first state's mass. Hence their inner product is <=C_K N^-K/2 exp(D_K t)/r^K by (4).

Retain only centers with sigma_min P_t(z,B)>=kappa to define the exact marked block R_t(C,B) as before. The tight frame from [TRACE-958](physical_native_center_frame_gluing.md) gives the exact packet expansion T^t(C,B)=N^-2 sum_z <D_C U^t psi_z, U^t D_B psi_z> in normalized Weyl coordinates. Each bad center is therefore an exact summand, not a phase diagram approximation. For the near-match count, Lip F<8 and the chain rule give ||D²F^t||<=C8^(2t). Partition the position-center torus into boxes of diameter c κ 8^(-2t), at most C κ^-2 8^(4t) boxes. In any box containing a retained center, the derivative of a local chord lift differs from the derivative there by at most κ/2. All chords in this box are thus co-Lipschitz with factor κ/2 by integration along straight segments within it; the small image diameter allows only a bounded number of target lifts. Retained mesh centers whose chord differs from C by at most r are in balls of radius O(r/κ) within the box. This inverse-chart packing gives near-target fraction <=C8^(4t) kappa^-4(r+N^-1)^2. Choose r=N^[-K/(2(K+2))], which is much larger than the mesh and tends to zero. Then

    |R_t(C,B)| <= C_K kappa^-4 exp(D_K' t) N^[-K/(K+2)].     (5)

Constants depend on the fixed K and actual model only. The original matrix indices B,C are unrestricted here. At K=4 the ordinary order-zero Egorov remainder N^-2 already suffices and the exponent at times o(log N) is -2/3. Arbitrarily large fixed K with a shorter positive log-time constant brings it arbitrarily close to -1. Inserting (5) into the graph row/column formula also gives the corresponding more powerful regular ordinary Schur bound on outer graph masks.

## 4. Arbitrary one-block endpoint predicates of any fixed polynomial sparsity

Fix 0<epsilon<2. Choose K so K/(K+2)>1-epsilon/16, kappa_N=N^(-epsilon/64), and c_epsilon>0 small enough that c_epsilon D_K'<epsilon/16 and 2 c_epsilon log 8<1. Equation (5) gives |R_t(C,B)|<=C N^-1+epsilon/4 uniformly for integers 1<=t<=c_epsilon log N. The full omitted packet-center part H_t still satisfies exact bad-column Parseval, as follows. Define P_B=N^-1 sum_bad(z,B) |psi_z><psi_z|. Tightness implies 0≤P_B≤I and tr_N P_B=#bad/N². The bad column H_t is the normalized Weyl coefficient vector of U^t D_B P_B U^-t; normalized Weyl Parseval gives tr_N(P_B²)≤tr_N P_B, so

    sum_C |H_t(C,B)|^2 <= (# bad(z,B))/N^2.                 (6)

The joint bad grid fraction tends to zero uniformly in that entire t range, including bounded t. The mesh jitter penalty for sigma_min is O(8^(2t)/N)=o(1). For unbounded t, the actual long-angle law controls area{sigma_min<=fixed kappa}→0, hence also the present vanishing threshold plus jitter. For each fixed t, the analytic determinant of P_t in (z,B) is not identically zero: at t=1 use the explicit regular one-kick chart and exact A relabel; at t>=2 use the explicit all-t actual fixed pair. Analyticity on the full product torus gives measure-zero singular set, and area of the decreasing small-threshold sets tends to zero. For uniformity, first choose the finite threshold T beyond which the fixed-kappa angle-law bound holds, then take N large for the finitely many t<=T. Consequently ||H_t||_F/N=o(1) throughout the stated range.

It follows for ANY deterministic endpoint mask M_E with modulus at most one, supported on at most C N^(4-epsilon) ordered endpoint entries, that

    ||M_E(T^t)||_F/N <= ||H_t||_F/N + (sqrt(#E)/N) C N^-1+epsilon/4
                      = o(1).                              (7)

In particular E may select at most C N^(2-epsilon) outputs per source, or use a completely nonuniform distribution of the same TOTAL count. The t-1 inner label sums are exact unmarked T^t throughout. For every integer m>=t, including actual Heisenberg clocks, normalized trace against the unrestricted remaining unitary T^(m-t) is bounded by (7), giving o(1) for this COMPLETE signed single-block endpoint class. The exceptional part has no asserted polynomial rate. No operator-norm, arbitrary many-block, specified low-Weyl-return, or O(N)-time-band summability conclusion follows.

The finite replay checks the algebraic Moyal order counts and the chosen Frobenius exponent margins at rational thresholds. It is not a finite numerical approximation of the semiclassical proof.
