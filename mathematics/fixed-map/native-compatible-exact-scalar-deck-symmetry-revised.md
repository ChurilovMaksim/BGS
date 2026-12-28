# Exact scalar deck covariance and raw trace-phase equidistribution for uniformly marked compatible returns at literal physical strength

**Registry:** BGS-TRACE-1815. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate for independent review.** Retain TRACE502/522 ordinary unreduced integer Weyl algebra and the explicit chosen matrix return gauge of `native-unbalanced-harmonic-chosen-gauge-complex-law.md`, SHA b141518dcfee789a33cbaa2fe8b9a97e941f1dc52deace33f5934c9670421c89. All identities below are **exact at arbitrary real β**, including literal β=Nτ with τ=10^-80, not weak-triangular Haar assumptions. TRACE522 states adjoint deck equivariance (global scalar discarded); here retain the scalar in the full matrix product. The associated phase assertions concern the explicit chosen matrix gauge, not arbitrary point-dependent scalar rephasings of implementing unitaries. We prove fixed-deck cyclic scalar invariance at stabilizer clocks, exact equality of projective spectral laws of decks in the same arithmetic coset, and all-clock phase equidistribution of the uniformly deck-averaged law for nonzero trace against scalar/conjugation-invariant observables. Generic clocks 5∤m further give exact nonvanishing trace for every sampled fibre at nonzero algebraic β, an unconditional phase-independence limit after uniform deck marking. No distribution assertion about the selected pin or radial trace law beyond inherited one-copy energy.

## 1. Ordinary matrix covariance with the actual scalar kept

Put p=41,N=p^n, e_N(t)=exp(2πit/N), e(t)=exp(2πit), T=((3,2),(4,3)), R=T^t, J(a_1,a_2)=(-a_2,a_1), σ(v,w)=v_1w_2−v_2w_1. Use TRACE502 and its cited native null-deck ordinary Weyl record:

  W_v W_w=exp(-πiσ(v,w)/N) W_{v+w},  W_v*=W_-v,
  W_{v+Nb}=(-1)^{v_1b_2+v_2b_1+N b_1b_2} W_v,
  M_N W_v M_N*=W_{Tv}.                                             (1)

These are unreduced integer label identities. As in TRACE522/1808 define

  A(x)=Σ g_v e(v·x) W_v, B(x)=exp(iβ A(x)) M_N,
  B_m(x)=B(x) B(Rx)⋯ B(R^{m-1}x),
  V_h(x)=B_m(x) W_{Jh},    x∈F_h={(R^m−I)x=h/N in T²}.              (2)

F_h is finite nonempty because det(R^m−I)≠0; conditional law uniform over F_h. The h label is modulo N, with its integer representative to be specified (an integer change by a multiple of N contributes only a deterministic scalar). All identities are in this ordinary periodic cover chart, where π_{Nx}(E_v)=e(v·x)W_v. The exact native algebra relation identifies (2) as an actual implementing unitary of the corresponding physical return; global scalar is fixed by the written formula, not by the adjoint automorphism alone.

From -σ(Ja,v)=a·v we get A(x+a/N)=W_Ja A(x) W_Ja*. Exact T J R=J gives M_N W_{JRa} M_N*=W_Ja; hence

  B(x+a/N)=W_Ja B(x) W_{JRa}*,
  B_m(x+a/N)=W_Ja B_m(x) W_{J R^m a}*.                             (3)

The second equality telescopes the actual written product in chronological order. No scalar phases are omitted because all Weyls in (3) have ordinary integer labels. Write u=R^m a, D_m=R^m−I, and h'=h+D_m a as integer label. Then x+a/N∈F_{h'} and this is a bijection of uniform finite fibres. Using (1) on the terminal product,

  W_{-Ju} W_{J(h+u-a)}=exp(πi[σ(u,h)−σ(u,a)]/N) W_{J(h-a)},
  W_{Jh} W_-Ja=exp(πiσ(h,a)/N) W_{J(h-a)}.

Divide the two scalar factors in the stated order; exact covariance is

  V_{h'}(x+a/N)=e_N(P_{m,h}(a)) W_Ja V_h(x) W_Ja*,
  P_{m,h}(a)=[σ((R^m+I)a,h)−σ(R^m a,a)]/2.                        (4)

Both numerators even since R≡I mod2. The polynomial P has integer coefficients: R^m=((A_m,4b_m),(2b_m,A_m)) with A_m,b_m integers, so P=b_m(a_1²−2a_2²)+ℓ_{m,h}(a), ℓ(a)=σ(((R^m+I)/2)a,h) an integral linear form. Thus e_N(P) depends only on residue a,h. We first use the **even representative gauge**: the unique h in {0,2,…,2N−2}² for each residue. Then h'=h+D_ma may change by a multiple of 2N when reduced to the even representative; by (1) this gives exactly no phase. Therefore (4) holds in that gauge for any a modulo N, with all scalar factors as written. The same change of a by N does not alter its translation or its conjugation, and P integer coefficients ensure identical scalar.

For the ordinary canonical gauge h^c∈{0,…,N−1}² of the 1808 source, the even h differs by N times the parity vector of h^c. Formula (1) and J's component swap/sign show that

  W_{J h^even}=(-1)^{h^c_1 h^c_2} W_{J h^c},
  V_{h^c}=s(h^c)V_{h^even},    s(h)=(-1)^{h_1 h_2}.                (5)

Indeed the first two exponents in the ordinary alias sign sum to 0 modulo2 when the shift is the canonical parity vector, and the final N times product is h_1h_2 mod2. This explicit deterministic per-deck correction is important for raw phases. It has no projective spectral effect. All subsequent statements specify their gauge; neither includes arbitrary x-dependent rephasing.

## 2. Arithmetic stabilizer and same-deck finite scalar subgroup

Write s_m=min(n,v_p(b_m)), allowing value n when b_m≡0 modN. The bare power arithmetic (TRACE native bare prime-power threshold, reproduced here) gives

  s_m=0 if 5∤m;  s_m=min(n,1+v_p(m/5)) if 5|m,
  D_m = p^{s_m} C_m mod N when s_m<n, with C_m invertible mod p,
  R^m+I invertible mod N for every m.                              (6)

For verification, eigenvalues of R mod41 are 3±2√2=37,10 (√2=17 mod41); each has exact order5, so no eigenvalue −1 occurs, and R^m−I is invertible when 5∤m. In this case b_m modp cannot vanish, since then R^m would be scalar ±I, in its odd order-5 cyclic group implying R^m=I. Direct T^5−I=41 [[82,58],[116,82]], R transpose; quotient determinant37 mod41 nonzero and b_5/41=29 a unit. The elementary binomial lifting (I+pC)^{p}=I+p²C' with C'≡C modp and its iterates, then raising to the prime-to-p part of j, prove R^{5j}−I=41^{1+v_p(j)}C_j with C_j invertible modp and reduced off-diagonal entries proportional to the nonzero ones of initial C. This gives valuation of b_m exactly as in (6). In particular kernel K_m=ker(D_m modN)=p^{n-s_m}(Z/N)² and image H_m=p^{s_m}(Z/N)², including s_m=0,n endpoints.

For a∈K_m, u=a+Nb with b an even integer vector (R^m−I even and N odd). Formula (1) then gives W_Ju=W_Ja exactly; moreover (4) scalar reduces to e_N(σ(a,h)) since the remaining terms multiples of N after dividing by2. Thus in either fixed gauge,

  V_h(x+a/N)=e_N(σ(a,h)) W_Ja V_h(x) W_Ja*, a∈K_m.                 (7)

Uniform fibre law is preserved by this shift. The character image e_N(σ(K_m,h)) is the cyclic scalar subgroup of order

  L_m(h)=p^{(s_m−v(h))_+},    v(h)=min(n,v_p(h_1),v_p(h_2)).       (8)

Indeed choosing a=p^{n-s_m}(u_1,u_2) gives residues u_1h_2−u_2h_1 modulo p^{s_m}, forming exactly the ideal p^{min(v(h),s_m)}. Consequently the unordered spectrum law equals its rotation by every L_m(h)th root. For any integrable conjugation-invariant function f having scalar charge k, i.e. f(e^{iθ} V)=e^{ikθ}f(V), its expectation on this individual deck is zero unless L_m(h)|k. This includes mixed trace powers and products with bounded scalar-invariant statistics, subject to integrability. When L_m(h)=1 it asserts nothing beyond identity.

For Z=Tr V_h, on the event Z≠0, define its phase Z/|Z|. For any measurable scalar/conjugation-invariant event E of positive mass with E⊂{Z≠0}, any real or complex Lipschitz circle function f of arc-length Lipschitz constant C_f, invariance (7) gives

  | E[f(Z/|Z|) | E] − ∫ f dHaar_circle | ≤ π C_f/L_m(h).          (9)

Indeed at each nonzero Z average f over exact L-grid rotations, then integrate; the discrete grid couples to continuous circle Haar within π/L. This is a relative conditional claim, not dividing an absolute error by P(E): the event is exactly invariant. More generally multiply by any bounded scalar/conjugation-invariant observable on {Z≠0}. It does not impose a convention or law for the phase at zero. Thus when s_m grows and v(h) is bounded or s_m−v(h)→∞, the actual fixed-deck phase approaches uniform independently of radial and other projective spectral data on the nonzero event. The set of uniform h with v(h)≥g has fraction p^-2g (g≤n), so this covers typical decks at high-stabilizer clocks. The h=0 pin/deck has L=1 and is not constrained by (7).

## 3. Uniform deck laws and scalar phase at every clock

Equation (4) immediately implies that for every h,h' in the same coset of H_m, their projective spectrum laws are **equal exactly**, as uniform fibre translation is bijective and conjugation/scalar rotations disappear. There are p^{2s_m} such cosets. At generic clocks 5∤m, there is only one coset: in particular all individual decks have exactly the same projective spectrum law, but this law is still a full compatible average, not x=0. Uniformly choose a residue coset, its fixed even representative h_0, then choose independently x_0 uniformly in F_{h_0} and a uniformly in (Z/N)². Take h'=h_0+D_m a modulo N, x'=x_0+a/N. Conditional on the coset this gives h' uniform in it, and conditional on each h' the x' law uniform F_{h'}, since each such a separately gives a bijection and fibres all have equal size. Thus overall h' uniform every deck and x' uniform its compatible fibre. In even gauge the scalar phase relative to the starting law is exactly e_N(P_{m,h_0}(a)), with a independent of x_0. In canonical gauge there is additionally s(h') from (5). For scalar/conjugation-invariant G(V), G(V_{h'}(x'))=G(V_{h_0}(x_0)) in either gauge.

We prove a uniform all-clock bound for the actual canonical or even gauge. Fix k∈Z\{0}, t=v_p(k), assume n≥2t+1. For a bounded measurable scalar/conjugation-invariant G, let

  I_k(G)= E[ G(V) 1_{Tr V≠0} (Tr V/|Tr V|)^k ],                  (10)

where expectation h uniform every deck and x uniform F_h, using the specified chosen gauge. Then

  **|I_k(G)|≤C ||G||∞ p^{2t}(log(2N))²/N, uniformly every m≥1.**   (11)

In even representative gauge the log² factor can be omitted. For the finite range n≤2t the same bound follows trivially from |I_k(G)|≤||G||∞ and p^{2t}/N≥1. This is not a statement conditional on a possibly vanishingly rare event before normalization. If the event has positive mass bounded away from zero, division is justified; at generic m we prove stronger below.

Proof of (11). The canonical sign multiplier is s(h')^k=1 for even k, and for odd k it is the product-parity sign. On Z/N (canonical residues), the Fourier coefficients of (-1)^j are

  N^-1 Σ_{j=0}^{N−1} (-1)^j e_N(-bj)=2/[N(1+e_N(-b))] .

Odd N ensures denominator nonzero. Its coefficient absolute sum is O(log(2N)) by distances of b/N from 1/2 and the sine chord bound. The odd-residue indicator (1−(-1)^j)/2 therefore has same norm order. Since s(h)=1−2 1_{h_1 odd}1_{h_2 odd}, its two-dimensional Fourier coefficient absolute sum is O(log²(2N)); expand it in e_N(ξ·h'). A term adds only the linear frequency D_m^t ξ to the phase polynomial k P_{m,h_0}(a), in addition to constant ξ·h_0. The transpose D_m^t is entrywise divisible p^{s_m} (or zero modN at s_m=n). For even gauge no such Fourier expansion needed; just ξ=0.

The two coordinates of a factorize in each quadratic exponential average because P=b_m(a_1²−2a_2²)+ℓ(a). For u=min(n,s_m+t), both quadratic coefficients have p-adic valuation u (as 2 a unit mod41). For any A,B with min(n,v_p(A))=u, the normalized quadratic sum N^-1Σ_z e_N(A z²+B z) is zero unless p^u|B and absolute value at most p^{-(n-u)/2} when this holds. To verify for u<n, shift z by p^{n-u} to get character cancellation unless p^u divides B; then reduce to modulus p^{n-u} with unit A/p^u. Squaring absolute value and changing variables z,z' to difference and base gives one surviving difference only by linear orthogonality and invertible 2A/p^u, proving the exact modulus. For u=n the sum purely linear, same formula. Hence product over two coordinates has absolute value ≤p^u/N, and nonzero requires its full linear form divisible p^u, in particular p^{s_m}. Since D_m^t ξ divisible p^{s_m}, the necessary condition is kℓ_{m,h_0} divisible p^{s_m}. The linear map on h_0 giving the coefficients of ℓ is integral invertible modN, by R^m+I invertible and 2, J invertible. Thus h_0 must be divisible p^{(s_m−t)_+}. This depends only on coset mod p^{s_m}, so the fraction of all cosets satisfying it is p^{-2(s_m−t)_+}. We may bound G and the phase of starting Tr V by ||G||∞ regardless of coset because a independent and invariant data fixed. The resulting product factor for each ξ obeys

  p^{-2(s_m−t)_+} p^{min(n,s_m+t)}/N ≤ p^{2t}/N                  (12)

for n≥2t. Check s_m<t directly from p^{s_m+t}≤p^{2t}; if s_m≥t and s_m+t≤n exponent numerator −2(s_m−t)+s_m+t=3t−s_m≤2t; when s_m+t≥n and s_m≥t, p^{-2(s_m−t)}≤p^{-2n+4t}≤p^{2t-n}. Fourier absolute coefficient sum then proves (11). Both signs of k work; no probability mass at zero used.

By trigonometric-polynomial approximation of a fixed continuous f on the unit circle, (11) gives

  E[G(V)1_{Tr V≠0} f(Tr V/|Tr V|)]
    − E[G(V)1_{Tr V≠0}] ∫f dHaar_circle →0                       (13)

uniformly m even when G depends on N with bounded sup norm. It is an actual scalar-phase decorrelation result after uniform deck marking, at fixed physical τ as well as other real strengths. The zero event remains explicitly excluded; no assertion of nonvanishing probability lower bound needed by (13). If one conditions on an invariant event with probability tending to zero, (13) alone supplies no relative error except in the more specific cases below or (9).

## 4. Generic clocks: unconditional phase law and no trace zero

When 5∤m, s_m=0 and there is only one starting coset h_0=0. The uniform deck-averaged law now has exactly the same projective spectrum distribution as each individual h. The scalar random multiplier from independent a has the even-gauge form e_N(b_m(a_1²−2a_2²)); b_m unit. By Hensel lifting the roots of 2 mod41 (17²≡2 and derivative34 unit), 2 is a unit square mod N. If ω²=2 modN, the independent uniform coordinates (a_1−ωa_2,a_1+ωa_2) are a bijective linear change of variables because 2ω unit. The product b_m(a_1−ωa_2)(a_1+ωa_2) is the phase residue. Conditional on first factor with valuation j<n, the scalar phase is exactly uniform on grid of size p^{n-j}; if first factor zero (j=n), grid size1. Coupling each grid to continuous circle Haar within arc π p^j/N and averaging j (valuation distribution (1−1/p)p^-j for j<n, p^-n at n) proves W1 distance of this scalar multiplier law from continuous circle Haar ≤π(1+n(1−1/p))/N. No approximation in matrix dynamics. In canonical gauge the sign s(D_ma) modifies odd Fourier harmonics; §3 proof with s_m=0 bounds each fixed nonzero harmonic by O_k(log²(2N)/N), implying weak convergence to circle Haar uniformly in these clocks. This multiplier is independent of x_0 in either gauge. Consequently the phase decorrelation (13) actually holds with **relative conditioning** on any scalar/conjugation-invariant event of positive mass contained in {Tr V≠0}, even if its probability tends to zero, and uniformly such events. Indeed conditional on starting x_0, the phase is the independent multiplier rotated by a deterministic angle; Haar approximation for a fixed continuous f is uniform over this rotation by trigonometric approximation (and for Lipschitz f in even gauge the W1 error above is uniform). The selected event depends only on projective spectral data of x_0, not on independent a. Again this is for a uniform-deck-marked law; a particular fixed h has no extra independent a at s_m=0, so no such phase independence inferred for that h.

At actual nonzero algebraic β (including β=N·10^-80), and generic 5∤m, every sample in every compatible fibre has Tr V≠0. We use only the same Lindemann–Weierstrass argument already registered for earlier native algebraic spectral rigidity (TRACE1097/1745 and existing exact Weyl trace arguments), not a new transcendence theorem. At β=0, V=M_N^m W_{Jh}. Its adjoint permutes Weyl residues by T^m with unit scalar phases. Since T^m−I invertible modN, the sole diagonal residue is zero, whose adjoint scalar always one. Therefore |Tr(M_N^m W_Jh)|²=Tr Ad(M_N^m W_Jh)=1. For every fixed N,m,h,x, the compatible x is rational on the torus because (R^m−I)x=h/N modulo integers, with invertible integer matrix over Q. All entries of A(R^j x) are algebraic (actual finite algebraic score coefficients, exact Weyl roots of unity). Each Hermitian A has algebraic eigenvalues and spectral projections by elementary finite interpolation on distinct eigenvalues, even when repeated. Bare finite metaplectic M_N is algebraic in its specified convention up to an irrelevant common unit scalar; factor out that scalar first. Thus Tr B_m(x)W_Jh as a function of real β is a finite sum of exponentials e^{iβμ} with algebraic frequencies μ and algebraic coefficients, after removing deterministic nonzero bare scalar. At β=0 it is nonzero as just established, so after collecting equal frequencies some coefficient nonzero. At every nonzero algebraic β, Lindemann–Weierstrass gives linear independence over algebraic numbers of the exponentials of distinct algebraic iβμ, proving nonvanishing. This is pointwise exact, with no numerical lower bound on |Tr V| or uniform transition estimate implied.

At generic clocks, (13) and relative conditioning therefore apply to the entire raw complex trace phase, with no zero event. In particular with actual fixed physical strength and on any fixed positive Heisenberg band aN≤m≤bN (more generally the TRACE1613 range C_D(log N)^4(1+log log N)^3≤m≤N^B for fixed B,D), TRACE1613(1)'s true uniform conditional second energy yields E|Tr V|²=1+o(1) even after uniform-deck marking. This supplies tightness of the complex trace laws; any weak subsequential limit is rotation-invariant by (13) (or direct scalar symmetrization against bounded continuous functions on C, uniform on bounded radius via tightness). No conclusion on the limiting radius or even its possible zero atom; second moment bounded does not give its uniform integrability. All these statements are about compatible samples with **uniform marking of decks**. For 5∤m each deck has the same projective spectrum law but not necessarily actual raw angle law without uniform deck marking. For high s_m individual helpful nonzero deck scalar subgroup (7), the selected h=0 deck and literal x=0 pin have trivial subgroup, and (4) only transports lifts of the same physical compatible θ among charts. It does not identify a single θ from the average or prove pinned BGS.

**Audit and finite guards.** Source TRACE502 ordinary Weyl alias and central character, TRACE522 exact adjoint covariance, actual arithmetic lifting T^5, TRACE1097/1745 registered LW, TRACE1613 actual uniform conditional one-copy energy. New exact scalar phase sign, even/canonical conversion, stabilizer size, coset character polynomial, quadratic Gauss and parity Fourier error, generic trace nonvanishing and conditional phase law. Finite tests can independently check exact operator phase/alias with synthetic bare covariance, all small 41-adic stabilizers and phase character images, finite quadratic Fourier sums including parity correction, and generic trace at bare coupling. Lean narrow integer phase and p-power exponent guards do not formalize LW or dynamics. No new external transcendence theorem or claims of full fixed-physical Haar/BGS universality.
