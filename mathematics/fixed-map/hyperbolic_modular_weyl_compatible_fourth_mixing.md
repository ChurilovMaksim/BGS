# A near-Heisenberg sufficient horizon for a robust class of analytic kicks on every hyperbolic toral automorphism

**BGS-TRACE-547 (scoped).**

This is a theorem for the explicitly constructed **odd-dimensional modular Weyl cocycle** below, with the full, clock-dependent compatible boundary-grid average. It is not a classification of arbitrary quantizers or analytic scores. An abstract criterion at the end applies if a different quantizer has independently verified the requisite transfer and relative inequalities. In the native example the [explicit finite-window theorem](physical_native_fgr_hyperbolic_fourier_uncertainty.md) has numerical constants; the constants here may depend on the fixed automorphism and the full score.

Fix a hyperbolic T∈SL₂(Z), U∈SL₂(Z), k≥1. Let S=U{±(1,0),±(0,1),±(k,1),±(k+1,1)} and suppose these eight **signed** frequencies belong to distinct infinite T-orbits in Z². Write O for the union of those orbits. Take analytic coefficients c_(−n)=conj(c_n), with Σ|c_n|exp(b||n||₁)<∞ for some b>0. Put c_* = min_(s∈S)|c_s|. Take the uniform step-comparison constant C_k from [(2) of the finite routing theorem](hyperbolic_weyl_fourier_uncertainty_and_routing.md). Assume

    ε := √C_k Σ_(n∈O\S) |c_n|(1+||U⁻¹n||₁)⁴ < c_*.                            (1)

Modes on all **other** infinite lattice orbits need not be small. For the genuine m-th compatible returns defined below, there are C,c,β_* >0 depending on T,U,k,score, independently of odd N≥3, such that

    | |Θ_m|⁻¹ Σ_(θ∈Θ_m)|Tr V_(θ,m)|⁴ −2| ≤ C N² exp(−c β²(m−1)/N)               (2)

for all real 0<|β|≤β_* and integers m≥1. Thus for β fixed in this range, a sufficiently large constant times N log N suffices. If the exponent in the quantum kick is written Nt times the specified fixed score, this is t=b₀/N for fixed b₀, NOT simultaneous fixed t≠0 and arbitrary N. Neither the pinned return nor a microscopic local law is estimated. A witness for (1) exists for every T: use the shear-basis construction of the routing theorem and nonzero conjugate coefficients supported on the eight seeds. Every sufficiently small perturbation in a fixed exponentially weighted Wiener norm preserves strict (1); this includes everywhere-supported analytic coefficients, for example a small multiple of exp(−||n||₁²) added to the finite witness. This is a genuine open family, not a claim that every analytic kick mixes or that the radius β_* is independent of the selected score.

## Exact quantizer and exact compatible trace

Use σ(v,w)=det(v,w), e_N(s)=exp(2πis/N), h₂=2⁻¹ mod N, J(x,y)=(−y,x). The one-body modular Weyl operators are

    (W_(k,c) ψ)(j)=e_N(k(j+h₂ c)) ψ(j+c),      j∈Z/N.
    W_v W_w=e_N(−h₂ σ(v,w)) W_(v+w),            W_v*=W_(−v).

They form a tr_N-orthonormal basis of all matrices, including for composite odd N. The rule W_v↦W_(Tv) gives a unital star-automorphism since det T=1. It is inner: transport matrix units, choose a unit vector in the first rank-one range, and use the transported first column to make an orthonormal basis. Choose any implementing unitary M. With R=Tᵀ and x∈T² set

    H(x)=Σ_n c_n e(n·x) W_n,            B_β(x)=exp(iβ H(x)) M,    e(s)=exp(2πis).
    Θ_m=ker(R^m−I:T²→T²),              C_m(x)=B_β(x)⋯ B_β(R^(m−1)x).

For θ∈Θ_m choose any x with Nx=θ. Let h=N(R^m−I)x mod N, which is an integral vector mod N. Define V_(θ,m)=C_m(x)W_(Jh), up to scalar phase and unitary conjugacy. Indeed Ad W_(Jh) W_n=e_N(h·n)W_n and TJR=J. Thus B_β(x+a/N) agrees up to scalar with W_(Ja) B_β(x) W_(JRa)*; iteration proves the independence of the return's projective conjugacy class from the lift.

On functions with values in End((Cᴺ)^⊗²), put G_a=(Ad W_(Ja))^⊗² and impose f(x+a/N)=G_a f(x). The transfer

    L_β f(x)=(Ad B_β(x))^⊗² f(Rx)

preserves this space. It is ordinary unitary for real β. Use normalized Hilbert–Schmidt fibers. A base Fourier frequency v∈Z² has equivariant fiber span W_a⊗W_(v−a), a mod N, of dimension N². Write P for v=0, Q=I−P. Choose unstable/stable linear eigencoordinates u,s on frequency space with |u(Tv)|=λ|u(v)|, |s(Tv)|=λ⁻¹|s(v)|, λ>1. Weight the base norm by w(v)=exp(α(|s(v)|−|u(v)|)) on amplitudes, for sufficiently small α>0 relative to b. The exact quotient w(Tv)/w(v)≤exp(−c_α||v||₁) gives ||QL₀Q||≤q<1 and ||L₀||₁≤C N² in trace-class norm (sum of singular values over frequency blocks). The score differential is

    Kf(x)=Σ_n c_n e(n·x)[J_n,f(x)],       J_n=W_n⊗I+I⊗W_n.

It is bounded on each of weights w,w⁻¹, uniformly in N: unit shift n changes either weight by ≤exp(C_T α||n||₁), and ||ad J_n||≤4. The n=0 term vanishes regardless of c₀. On ordinary L², K is bounded self-adjoint. L_β=exp(iβK)L₀, entire in β on the weighted space, with ||L_β||₁≤C N² near β=0. All the above also holds for negative hyperbolic eigenvalues by using absolute values in the weights.

The trace of L_β^m in this anisotropic equivariant space is exactly the left-hand compatible average before subtraction in (2). Here are details accounting for possible common factors between N and det(R^m−I). First on the full fiber insert the commuting equivariance projection N⁻²Σ_a G_a⁻¹f(x+a/N) on the right of L_β^m. A Fourier-diagonal trace gives, for each a, the fixed-point expression with condition (R^m−I)x=−a/N in T², Jacobian |det(R^m−I)|⁻¹, and internal trace Tr[(Ad C_m(x))^⊗² G_a⁻¹]. Indeed one sums the Fourier coefficients of the smooth finite-dimensional matrix trace at distinct frequencies (I−T^m)v, times e(v·a/N); they are absolutely summable for fixed m,N. The finite torus covering Fourier identity, or integration of the corresponding Fourier character comb, gives just this fixed-point sum. Weighted and ordinary Fourier diagonal entries coincide; the former series is legitimate since the weighted operator is trace class (even the full fixed-N operator is trace class). At h=−a the internal trace is |Tr(C_m(x)W_(Jh))|⁴. As a ranges over (Z/N)², the union consists of the N² lifts of each θ∈Θ_m once, and |Θ_m|=|det(R^m−I)|. No invertibility mod N was assumed. In particular every real-β power trace is bounded by N⁴. Therefore the compact weighted operator has no eigenvalue outside the closed unit disk. Otherwise the top-modulus finite sum of unit exponentials after normalization cannot decay to zero: its squared Cesàro mean is positive after equal phases are collected with positive multiplicities. Lower moduli vanish exponentially using summability of absolute eigenvalues. We use here the usual trace-class identity of a power trace with the eigenvalue power sum, including algebraic multiplicities.

The base-constant identity and swap are fixed reducing vectors in the weighted space. Their pairing with any function uses just its base-zero coefficient and so agrees with the ordinary pairing, where reductions follow from unitary equivariance. On P, D=L₀|_P acts on coefficients of W_v⊗W_(−v) by f(v)↦f(T⁻¹v). Orthogonality to identity and swap is f(0)=0, Σ_v f(v)=0, since Swap=N⁻¹Σ_v W_v⊗W_(−v). For g identified with these coefficients the exact identity ||[J_n,g]||²=E_n(g) holds for every n: at the common carrier W_(v+n)⊗W_(−v) the two terms are opposite multiples of f(v) and f(v+n), with multiplier e_N(−h₂σ(n,v))−e_N(h₂σ(n,v)). Its modulus squared is 4sin²(πσ(n,v)/N).

## Relative Schur estimate, including infinite analytic orbit tails

Let A(g)=Σ_(s∈S)E_s(g). The step comparison and analyticity give

    ||K g||_w + ||K g||_(1/w) + ||K g||₂ ≤ C √A(g),       g∈P.                    (3)

Indeed in each norm square the distinct Fourier frequencies are orthogonal; compare each squared commutator to C_k(1+||U⁻¹n||₁)^8 A(g) and sum the exponentially summable sequence. All relative constants below are independent of N, eigenphase and g. Norms on P coincide. The operator QL₀Q is used only on the contracting weight w, not on its reciprocal. The latter is for bounded endpoint pairings.

Work on the complement of the two invariant constants. For 1−η≤|z|≤1 with sufficiently small fixed η, and for |β| sufficiently small, R_j=(z−QL_jQ)⁻¹, j=0,β, have uniformly bounded w-norm and R_β−R₀=O(|β|) by Neumann. Any eigenmode at z has nonvanishing constant component f; put g=Df and normalize ||g||=1. For Y=e^(iβK)−I the exact Schur equation is

    Δ:=zf−g = P Yg + P Y L₀ Q R_β Q Yg.                                          (4)

Set S(z)=−(1/2)PK²P−P K L₀ Q R₀ Q K P. Uniformly on the annulus,

    ||Δ|| ≤ C β² √A(g),
    |〈g,Δ−β² S(z)g〉| ≤ C |β|³ A(g),
    |〈g,[S(z)−S(ζ)]g〉| ≤ C η A(g),         ζ=z/|z|.                             (5)

For the first line use PKP=0 and right endpoint ||Yg||_w≤C|β|√A, with the first term after subtracting iβKg bounded by Cβ²√A using bounded K. For the scalar remainder in the single-Y term, use ordinary self-adjoint calculus: subtract the first two Taylor orders and bound the third by C|β|³||Kg||₂². For the cross term pair through dual weights, using ||Y* g||_(1/w)≤C|β|√A with * the ordinary adjoint. At each endpoint replacing Y by iβK (and Y* by its ordinary adjoint) costs Cβ²√A by the exponential series; replacing the internal resolvent costs O(|β|). Bounded QL₀Q appears only on w. The product remainder is O(|β|³ A); the resolvent identity at z,ζ proves the last line.

For every phase |ζ|=1, ordinary unitarity at β=0 and the geometric resolvent imply

    −Re〈g,S(ζ)g〉
      = lim_(h→∞) (2h)⁻¹ ||Σ_(j=0)^(h−1) (ζ⁻¹ L₀)^j K g||₂².                        (6)

Indeed QKg=Kg, and |〈Kg,L₀^j Kg〉₂|≤||Kg||_(1/w) q^j ||Kg||_w. The ordinary finite Fejér expansion therefore converges absolutely to the resolvent series. No finite orbit truncation, incoherence assumption or independence of the coefficients c_n is used.

Project the norm in (6) onto base frequencies O⊂Z². For the eight seeds, different T-orbits are orthogonal and each fixed nonzero seed visits h distinct base frequencies with unchanged fiber norm. Their contribution has norm exactly √(h Σ_s|c_s|² E_s(g))≥√h c_*√A(g). For a single other seed n in O the whole h-term packet has norm √h |c_n|√E_n(g) by the same no-self-return property; by the triangle inequality the sum of ALL these packet norms is ≤√h ε√A(g) by (1) and the uniform step comparison. Other orbits are orthogonal to this projection. Therefore

    −Re〈g,S(ζ)g〉 ≥ (c_*−ε)² A(g)/2                                            (7)

uniformly in ζ. Combining (5)–(7) with |z|²=||g+Δ||², and shrinking fixed η,β_* if necessary to absorb the cubic and squared-norm errors, gives

    1−|z|² ≥ d β² A(g),             ||Dg−zg|| ≤ Cβ²√A(g)                           (8)

for some d>0. The left term uses ||g||=1, and the second estimate follows from (4) and unitarity of D.

## Finite criterion, spectral horizon and scope

More generally, any actual transfer having (i) the above exact compatible trace with trace-class norm O(N²), spectrum in the unit disk and the reducing two-dimensional invariant space; (ii) on its complement, every near-peripheral eigenmode inducing a normalized P-vector for the actual D_T satisfying (8) and the two zero constraints, enjoys (2) if S is a routing set of the preceding uncertainty theorem. These conditions must be established for that transfer, not inferred from the classical map alone.

Indeed choose η_N=c₁β²/N with c₁ small. If 1−η_N≤|z|≤1, (8) forces A(g)≤2c₁/(dN). Moreover ||Dg−ζg||≤Cβ²√(2c₁/(dN))+η_N. Since log(2N)/√N is bounded, this times log(2N) violates the transport alternative simultaneously with the energy bound when c₁ is chosen sufficiently small. Hence every complementary eigenvalue satisfies |z|<1−c₁β²/N. Summing its powers in absolute value bounds the complementary trace by ||L_β||₁(1−c₁β²/N)^(m−1); the two invariant vectors contribute exactly 2. This proves (2). It does not claim optimality of the logarithm, a lower bound for mixing time, or any result for other tensor degrees.

The modular construction above checks both hypotheses under (1), rather than postulating a model-independent relative remainder. In the ordinary-half native conventions, modular representatives differ by fixed signs on the seed carriers; a separate [native relative Schur proof](physical_native_bloch_uniform_fourth_mixing.md) and [explicit uncertainty proof](physical_native_fgr_hyperbolic_fourier_uncertainty.md) establish the native statement without changing its quantizer. Other torus boundary conventions, physical scores or Hamiltonian constructions should not be identified with the modular family without checking the deck and transfer identities afresh.
