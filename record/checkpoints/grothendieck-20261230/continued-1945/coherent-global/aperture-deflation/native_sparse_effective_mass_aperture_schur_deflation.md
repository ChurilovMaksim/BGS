# Sparse effective-mass aperture deflation: exact excursion scattering and physical microscopic ratio stability

## Scope and main statements

Let U be ANY N-dimensional unitary, J:H→H_f an isometry into any finite-dimensional redundant frame space, K=JUJ*, and P an orthogonal aperture projection on H_f. Put R=I-P, E=J*PJ, and B=Tr E∈[0,N]. No bound is placed on rank P or the ambient frame dimension. Use actual fixed positive microscopic ratio parameters b>a>0,

 A=exp(-(b+a)/N),  C=exp(-(b-a)/N),  F_K(z)=det(I-CzK)/det(I-AzK), |z|≤1.

All determinant logs below use their analytic branch zero at z=0. In particular F_K=F_U exactly by isometric compression. The following is a general deterministic result with one common angular origin, not a phase-averaged matrix ensemble:

1. The exact Schur scattering on the complement of P retains EVERY excursion through P. It is analytic and contractive throughout the disk and of rank at most N. One may discard the entire internal determinant and freeze the scattering radially at Az in the physical ratio. For the resulting ratio \(\widehat F(z)\) defined in (3) and any fixed 0<p<1,

 ∫_{|z|=1} |F_K(z)-\widehat F(z)| |dz|/(2π) ≤ C_{a,b,p}(B/N)^p,

 ∫_{|z|=1} ||F_K(z)|²-|\widehat F(z)|²| |dz|/(2π) ≤ C_{a,b} B/N.              (1)

These rates require no assumption on the unitary, the aperture geometry, localization of phases, sparse rank, or any microscopic spectral law. In particular arbitrary sparse EFFECTIVE mass B=o(N) can be removed/resummed in this sense even with arbitrarily large redundant rank. The frozen scattering still depends on the common origin z; it is not the spectrum of an unmodified finite matrix nor is that origin replaced independently. The same positive error bound (and complex rate) holds for each bounded finite product of shifted ratios at fixed parameters, summed over its aperture masses.

2. For the actual native Gabor frame and sufficiently small fixed δ>0, any aperture P supported on frame labels of mass B=|S|/N≤N^δ (including any deterministic moving family of such coordinate apertures) has a physical logarithmic block contraction with t=O(log(2+B)) and norm loss Ω(1/t). Consequently the internal ratio F_Q satisfies sup_{|z|≤1}|log F_Q(z)|≤C_{a,b} B log²(2+B)/N, and has an analytic continuation to radius 1+c/log²(2+B). This improves an aperture-concentration bound by exploiting actual unmeasured forward coherent dispersion; it holds on arbitrary sets, not just geometrically compact cells. This part is genuinely native; it is not implied by arbitrary unitary flatness.

3. Use the actual literal F on the torus, all sufficiently large odd N. The union of Planck-logarithmic radius tubes about every actual orbit of period ≤r=⌊(1-ε) log N/log λ⌋, any fixed ε∈(0,1), has effective mass B≤N^{1-ε+o(1)}. Thus (1) gives a joint actual positive-ratio error O(N^-ε+o(1)) upon removing all complete cycles confined in that union and freezing its exact exterior scattering radially; the error for the complex ratio is O(N^-pε+o(1)). The union may overlap or contain many different periods. A separate stronger uniform deletion of arbitrary-length complete cycles confined in individual short-orbit tubes is available up to r=⌊κ log N⌋, κ<β/(2 log λ), with β a fixed Hölder exponent for the actual-to-bare conjugacy. With a polynomially small actual bad-link trim, all fine graph histories confined in any connected coarse support of ≤r cells are covered by this cycle deletion. Larger graph components may have some internal cycles deleted too, so no assertion of a pure component partition, a literal W6 coefficient identification, or suppression of arbitrary long trajectories is made. The surviving angle-dependent outside scattering contains all mixed excursions and remains the primary physical difficulty.

## 1. Exact algebraic scattering and positivity

In the orthogonal P⊕R decomposition write K=[[Q,Y],[X,D]], where Q=PKP, Y=PKR, X=RKP, D=RKR. Define

 S(w)=D+wX(I-wQ)^(-1)Y.                                             (2)

For |w|<1 the inverse exists since K is a contraction. For any x∈R set y=(I-wQ)^(-1)Yx. Then K(wy,x)=(y,S(w)x). The exact contraction inequality gives

 ||S(w)x||² ≤ ||x||²−(1−|w|²)||y||².

This also proves contractivity on any boundary point where the inverse exists (no boundary claim otherwise). The output of S(w) lies in R ran K⊂R ran J, so rank S(w)≤N, regardless of ambient dimension. The block Schur identity is

 det(I-wK)=det(I-wQ) det_R(I-wS(w)).

Thus the full physical ratio has EXACT excursion completion

 F_K(z)=F_Q(z) det_R(I-CzS(Cz))/det_R(I-AzS(Az)),
 \widehat F(z)=det_R(I-CzS(Az))/det_R(I-AzS(Az)).                     (3)

The inverse in (2) is the convergent sum over every internal residence length. No operator truncation or assumption on the sign of those terms was made. Both F_K and widehat F are bounded in modulus by e^a on |z|≤1: for any eigenvalue ν of a contraction, |(1-Czν)/(1-Azν)|≤(1+C)/(1+A)≤√(C/A)=e^{a/N}. The first inequality follows by maximizing the disk Möbius map on the circle, where the squared modulus is decreasing in Re(zν); the second is equivalent to (C-A)(1-AC)≥0. Rank ≤N bounds the number of nonzero algebraic eigenvalues, even without normality. The same bound holds for F_Q, but its reciprocal need not have that uniform upper bound. We will not assume one.

## 2. Positive-real derivative for the full mixed determinant

For real u∈[A,C], define the mixed D(u;z)=det_f[I-z(uP+CR)K]. Sylvester's determinant identity and J*J=I give exactly

 D(u;z)=det_H(I-zT U),  T=uE+C(I-E),
 D(u;z)=det_P(I-u zQ) det_R(I-CzS(uz)).                             (4)

Here T is strictly positive, A I≤T≤C I, and commutes with E. Set V=T^(1/2) U T^(1/2) and W=E T^(-1)≥0. V contracts with norm ≤C<1, and T U is similar to V. Differentiate the determinant in (4) and cyclically move the T factors:

 ∂_u log D(u;z)= -z Tr[E U(I-zTU)^(-1)]
               = -Tr[W zV(I-zV)^(-1)]
               = -(H_u(z)-H_u(0))/2,
 H_u(z)=Tr[W(I+zV)(I-zV)^(-1)],  H_u(0)=Tr W≤B/A.                 (5)

For |z|≤1, the Hermitian real part of (I+zV)(I-zV)^(-1) equals (I-zV)^(-* )(I-|z|²V*V)(I-zV)^(-1), hence is positive. Positivity of W guarantees Re H_u≥0 (no commutativity of W and V is used). Consequently H_*(z)=∫_A^C H_u(z)du is analytic on a neighborhood of the closed disk, with positive real part and H_*(0)≤(C-A)B/A=O_{a,b}(B/N). The real log difference has L¹ bound

 ∫ |Re(log D(C;z)-log D(A;z))| ≤ H_*(0),                         (6)

because its real part is minus half the difference of the nonnegative function Re H_* from its angular mean H_*(0).

For completeness fix 0<p<1. If analytic h has nonnegative real part and h(0) real nonnegative, then ∫ |h(z)|^p ≤ sec(πp/2) h(0)^p on the unit circle whenever analytic on a neighborhood of it. Indeed if h(0)>0 the real part is strictly positive in the disk; the principal analytic power satisfies Re h^p ≥cos(πp/2)|h|^p. Apply the mean-value identity on inner circles and pass to radius one by continuity. If h(0)=0, the nonnegative harmonic real part vanishes identically; h(0)=0 forces h=0. The estimate and subadditivity of the pth power of a nonnegative sum therefore give

 ∫ |log D(C;z)-log D(A;z)|^p ≤ C_p (B/N)^p.                      (7)

No bound on the angular density, eigenvalue spacing, resolvent moments, or imaginary Hilbert transform of the full spectrum was assumed.

## 3. Internal determinant and exact cancellation of its mixed pieces

Write q_j for the nonzero algebraic eigenvalues of Q, |q_j|≤1. Their modulus sum is bounded by the nuclear norm ||Q||_1≤||PJ||_2 ||UJ*P||_2=B. This eigenvalue/nuclear inequality follows directly by Schur triangularization and testing the diagonal against a unit diagonal phase matrix. The derivative of the internal determinant log is \(-\sum_j zq_j/(1-u zq_j)\). For |q_j|<1/2 its modulus is ≤2|q_j|. For |q_j|≥1/2 there are at most 2B such eigenvalues, and each summand is

 -zq_j/(1-u zq_j) = -( (1+u zq_j)/(1-u zq_j)-1 )/(2u).

The expression in parentheses before subtracting 1 has positive real part and value 1 at z=0. Integrate with positive weight 1/u over [A,C], sum these eigenvalues, and apply exactly the positive-real argument (6)–(7); add the uniform small-eigenvalue bound. Therefore

 ∫ |Re log F_Q(z)| ≤ C_{a,b} B/N,
 ∫ |log F_Q(z)|^p ≤ C_{a,b,p}(B/N)^p.                            (8)

In fact the frozen approximation log difference simplifies further: by (3) and (4),

 log F_K(z)-log \widehat F(z)=log D(C;z)-log D(A;z).              (9)

To check this, D(C;z)=det(I-CzK), while D(A;z)=det(I-AzQ) det_R(I-CzS(Az)); and det(I-AzK)=det(I-AzQ) det_R(I-AzS(Az)). Thus the internal and exterior log pieces cancel exactly, not by a bound on inverses. All branches agree at z=0, so no multiple of 2πi is left. Equation (8) separately controls deletion of just the internal cycles; (9) is a sharper exact statement for the combined renormalization. In particular (9) holds even if some q_j is at unit modulus and B is small.

Since |F_K|,|widehat F|≤e^a, the difference of their complex values is at most 2e^a and at most e^a times the modulus of their log difference (straight line interpolation between those two logs). For 0<p<1, min(2,x)≤2^{1-p} x^p. For their squared moduli, on the real parts of these logs the derivative of exp(2x) is bounded by 2e^{2a}. Equations (6),(7),(9) prove (1). For pure internal-cycle deletion F_K/F_Q, the exact outside factor may lack a uniform pointwise bound, so do not claim an L¹ upper bound for that unbounded quotient merely from (8). However in logarithmic metric the estimate (8) is exact; it gives convergence in probability of this factor to F_K when B=o(N), since F_K is uniformly bounded and F_Q→1 in probability. The stronger pointwise internal control for native sparse apertures in §4 below does give a bounded quotient. The combined frozen ratio in (1) is always uniformly bounded, and its positive L¹ rate is unconditional.

Equation (1) also transfers finite fixed products of shifted microscopic ratio observables, with shifts z→e^{iθ}z or N-dependent deterministic unit shifts, by telescoping the products using uniform bounds and invariance of normalized circle measure. It is an actual common-origin comparison, not independent shifts.

## 4. Native all-aperture logarithmic escape from uniform coherent dispersion

Return now to the actual odd-dimensional literal U_N, its exact grid coherent frame J of TRACE556, and an aperture P=P_S onto any label subset S, B=|S|/N. Use the maintained all-center bound `native_uniform_coherent_hyperbolic_dispersion_and_graph_excision.md` SHA256 a99ee7660b53a6317b02a974635c67ef71aa4f9bd084b89937ab461dde59736f, equation (1): for constants c₀,a₀,C₀>0 and 1≤j≤a₀ log N,

 sup_{x,y}|<g_y,U_N^j g_x>|≤C₀ e^-c₀j.

Thus K^j=JU_N^jJ* has all entries at most C₀ e^-c₀j/N, so any two label apertures P_0,P_t of mass ≤B satisfy ||P_t K^t P_0||≤C₀ B e^-c₀t by the rectangular HS bound. Choose integer t=ceil(C₁ log(2+B)) with fixed C₁ large enough to make this ≤1/2; choose fixed δ>0 small enough that t≤a₀ logN for B≤N^δ, eventually. Uniformity includes small B, and arbitrary time-dependent intermediate coordinate apertures P_j; reducing δ and enlarging N_0 accommodates fixed constants. For any unit v_0 in ran P_0, put v_{j+1}=P_{j+1}K v_j. Orthogonality and contraction give

 ∑_{j<t} ||Kv_j-v_{j+1}||²≤1-||v_t||²,
 ||K^t v_0-v_t||≤∑_{j<t}||Kv_j-v_{j+1}||≤√(t(1-||v_t||²)).

Apply P_t to the second inequality. If ||v_t||≥3/4, the free-compression bound gives 1/4≤√(t(1-||v_t||²)), hence ||v_t||²≤1-1/(16t). If it is smaller the same upper bound is automatic. Therefore all such t-step moving aperture words have norm ≤1-1/(32t). This proof needs only contraction of K on the full frame, not unitarity there; there is no replacement by measured independent histories. For the moving family at arbitrary m, complete t-block products give the exponential norm bound exp[-c⌊m/t⌋/t], including arbitrary deterministic aperture calendars. A single fixed aperture yields ||Q^t||≤1-1/(32t). It follows for r_t=1+1/(128t²) that r_t^t||Q^t||≤1-1/(64t) (use e^x≤1+2x for x≤1/128), and

 ∑_{j≥0} r_t^j ||Q^j||≤C t².

Since ||Q||_1≤B, |Tr Q^d|≤B ||Q^{d-1}|| for d≥1; also |C^d-A^d|/d≤C-A≤2a/N. The exact logarithmic cycle expansion consequently converges at radius r_t and obeys

 sup_{|z|≤r_t}|log F_Q(z)|≤C_a B t²/N.                            (10)

For the pure internal-cycle deletion the quotient F_K/F_Q is thus uniformly bounded at physical radius and differs uniformly from F_K by O_a(B log²(2+B)/N) whenever B≤N^δ (take δ<1). This is actual analytic/signed physical deletion of all internal residence histories at all clocks, stronger than suppressing individually selected paths by their absolute amplitudes. An analytic mixed scattering approximation (1) is available even when B is much larger and (10) is unavailable. Neither result evaluates the surviving angular scattering map.

## 5. All short-orbit tubes and extension of the geometric coarse-cycle deletion

Use actual F, bare hyperbolic matrix L=[[3,-4],[-2,3]], λ=3+2√2, and the maintained bi-Hölder conjugacy hF=Lh. TRACE556 `physical_native_gabor_shadow_variation_20261211.md` SHA256 d758764c6fd28f510d51f2c5c3ae97a9db64727ae31e1d032b7d26bc1567e82c, §2 gives exact native one-step Gabor entries |K_{wz}|≤C N^-1 exp(-c N dist(w,Fz)^2) and uniform cyclic shadowing for good links. The number of all rooted points of periods ≤r is ≤C λ^r by conjugacy and |det(L^d-I)|. Use the grid aperture union of balls of radius D_0√(log N/N) about every such rooted point (all periods≤r, no multiplicity in the union). The grid counting bound for one ball is C log N times N fine labels. Thus B≤C λ^r log N for any r, even when tubes overlap. At r=⌊(1-ε)log N/log λ⌋, B/N≤C N^-ε log N. Apply the exact combined deflation (1),(3) to this SINGLE aperture. This gives the claimed positive and complex L¹ rates; pure internal deletion in log and in probability follows from (8), not a pure-component statement. This argument uses no coherent short time estimate or separation of roots with growing periods. It preserves all mixed excursions in the frozen exterior scattering.

For an independent uniform all-cycle deletion at logarithmic support count, the special Pell arithmetic of this literal L improves short-period separation. Write (1+√2)^d=u_d+v_d√2 (positive integers, coprime by norm (−1)^d), so L^d has diagonal A_d=u_d²+2v_d², offdiagonal -2B_d,-B_d with B_d=2u_d v_d. For even d, u_d²−2v_d²=1 implies A_d−1=4v_d², gcd(A_d−1,B_d)=2v_d (u_d odd); for odd d, u_d²−2v_d²=−1 implies A_d−1=2u_d² and gcd=2u_d. The determinant absolute value is 2(A_d−1). By the adjugate formula every coordinate of any bare period-d point has a common integer denominator dividing 4v_d in the even case or 2u_d in the odd case, both ≤C λ^{d/2}. Indeed divide both adjugate entries and determinant by the indicated gcd. Distinct bare points of periods≤r thus have some torus coordinate separation ≥c λ^-r, regardless of whether their periods agree. If h has fixed Hölder exponent β>0 in actual-to-bare direction, the actual separation is ≥c' λ^{-r/β}. For any 0<κ<β/(2 log λ), put r=⌊κ log N⌋. This separation is much larger than D√(log N/N). Hence the individual geometric short-orbit tubes, thickened by any fixed multiple of this radius and by the coarse cell diameter, are pairwise disjoint (and individual distinct points within them are separated too). All periods are allowed; no prime-power assumption is used.

Let T_O be the label aperture of the entire thickened tube of one such geometric orbit O, including any coarse cells intersecting the radius. Its effective mass B_O≤C d(O) log N=O(log²N), and the sum over these disjoint tubes is ≤C λ^r log N. By (10), the product of inverse internal ratios has log sup norm ≤C N^-1 λ^r log N log²(2+log²N)=N^{-1+κ logλ+o(1)}. In the formal exact closed-history expansion of log F_K, deleting EVERY history whose vertices are wholly within any one tube therefore gives the analytic ratio

 F_trim(z)=F_K(z) ∏_O F_{Q_{T_O}}(z)^(-1),                       (11)

with uniform absolute error O(N^{-1+κ logλ+o(1)}) on |z|≤1. At each finite formal coefficient the traces are the full complex loop sums (ordinary orientation column→row), including every repetition and multiplicity as specified by log determinant. The disjointness ensures no loop is counted twice; no absolute full graph expansion on physical radius is used. Conjugate/shifted ratio products follow by the same uniform bounds.

To connect with coarse support geometry, first perform a small fixed Gaussian bad-link trim at radius d_N=D_1√(log N/N), with D_1 chosen large so ||K̃−K||≤N^-12 by TRACE556. The full determinant ratio of K̃ differs uniformly from that of K by O(N^-9): use linear matrix interpolation, norm ≤1+N^-12, resolvent ≤C_{a,b}N for A,C radii, trace norm error ≤N²N^-12, determinant logarithm derivative and exponentiation. The same proof holds for every principal compression. More explicitly Q̃_S powers at the t of §4 differ from Q_S^t by ≤t N^-12(1+N^-12)^t, so ||Q̃_S^t||≤1-1/(64t) eventually for B=O(log²N), and ||Q̃_S||_1≤B+|S|N^-12≤B(1+N^-11). Thus (10)–(11) with changed fixed numeric constants remain valid for the trimmed physical frame matrix; it is not assumed to be rank N or exactly contractive. The full/completing log ratios are defined on the physical disk because C(1+N^-12)<1.

Partition the torus into any orthogonal coordinate grid cells of diameter O(1/√N). Consider an occupied connected balanced directed coarse support with ≤r cells and nonzero fine edge contributions using only the good links of K̃. Every coarse edge lies in a directed simple cycle of length ≤r. Indeed balanced connected finite directed multigraph is strongly connected (its condensation acyclic graph cannot have a nontrivial source with net outgoing flow), and an edge followed by a shortest directed return path yields such a cycle. Each coarse path center is an O(d_N) pseudo-orbit for actual F by Lipschitz comparison of fine labels to coarse centers. TRACE556 cyclic shadowing/periodic Green estimate gives a true point of the corresponding period d≤r within O(d_N), with constant independent of d. If two cycles share a cell, their rooted reference points within O(d_N) of that cell are identical by the separation just proved. Since their cycle edge sets cover the connected graph, all centers lie in the prescribed thick tube of one actual short orbit, taking its radius factor greater than the shadowing constant. This is the geometric support recovery used in `native_quantitative_coarse_planck_cell_logarithmic_deletion.md`, strengthened here to κ log N (for κ strictly below the displayed constant) by the Pell denominator and a different cycle-level deletion.

In (11) all log monomials wholly contained in that tube are removed. A formal directed edge monomial whose Eulerian graph has one such connected component cannot be obtained from the exponential of any surviving closed-history collection, because every cycle stays within one connected component of its edge support, and no internal cycle of that component survives. Accordingly all such full graph monomial coefficients become ZERO in this explicit analytic representative. Other coefficients can also change when a surviving larger component previously admitted internal cycles: (11) is NOT the exact pure connected-component trim that would leave every other coefficient unchanged. The comparison secures the broader explicit all-internal-cycle deletion with its controlled collateral changes, not equality of different signed partitions. No graph coefficient or tube label is equated with an individual corrected primitive/W6 term. This is an actual deterministic ratio theorem at the literal physical pin, and not a claim that the rest of the full signed unmatched residual (large near-simple histories and intertube excursions) is small or that BGS or J₂ is closed.

## 6. Sharp abstract block-loss scale and a necessary scattering countercontrol

The order 1/t loss for the abstract compressed t-step comparison in §4 is sharp. On a two-dimensional real Hilbert space take K a rotation through π/(2t) and P the first axis. Then PK^tP=0 exactly while Q=cos(π/(2t))P, so ||Q^t||=1−π²/(8t)+O(t^-2), and ∑_{j≥0}||Q^j||=(1−cos(π/(2t)))^-1∼8t²/π². This example tests the abstract contraction proof only, not the native coherent input.

The S(w)-dependence in the actual frozen ratio cannot be dropped even for B of order one. Take the nonnative N-dimensional clock unitary U=diag(e(j/N)) and J=(√e_N I, √(1-e_N)I)^T with e_N=d/N for any fixed d>0, N>d. The aperture P onto the first N coordinates has E=e_N I and B=d. The unscattered complement D=(1-e_N)U has ratio

 F_D(z)=[1-(1-d/N)^N e^{-(b-a)}z^N]/[1-(1-d/N)^N e^{-(b+a)}z^N],

whereas F_U has the same expression with (1-d/N)^N replaced by 1. Their common-origin L¹ difference tends to a strictly positive constant, since z^N is Haar on the circle, the two distinct limiting rational functions differ identically, and both are bounded. The positive squared-modulus ratio difference also has positive L¹ limit: at z^N=1 the positive ratio (1-r e^{-(b-a)})/(1-r e^{-(b+a)}) is strictly decreasing in r∈(0,1], hence their moduli differ on an open arc. This does not contradict (1), which retains the exact scattering (2); discarding both internal residence and mixed excursions would be an invalid much stronger statement. The example uses large redundant rank but sparse TRUE effective mass exactly as in the theorem.
