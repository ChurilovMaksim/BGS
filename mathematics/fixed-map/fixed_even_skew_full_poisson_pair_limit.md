# Fixed nonlinear Anosov skew maps with exact limiting Poisson pair correlations

**Stable claim:** BGS-TRACE-1166.

**Scope.** This is an independently audited full two-point limit theorem for an explicit family of fixed nonlinear symplectic Anosov maps preserving a Lagrangian fibration. For Lebesgue-almost every fixed coefficient vector in the stated real finite-dimensional potential family, along the entire prime tower, the complete averaged form-factor measure is flat and the full factorial pair measure converges to Lebesgue measure, including after resolving inversion parity. No all-order or point-process Poisson theorem, generic Anosov claim, result for the literal mixed-kick pin, or priority claim is asserted.

## 1. Exact model, theorem and cycle reduction

Fix p=11, q=p^n, N=q², A=[[1,2],[2,5]]∈SL(2,Z), B=A^−T. Phase space T^4 with x,xi∈T². Let k_1=(2,2), k_2=(4,12), h_j=1+11j (j=0,…,7), and for fixed real alpha=(alpha_{s,j})∈R^16 define
V_alpha(x)=sum_{s=1}^2 sum_{j=0}^7 alpha_{s,j} cos(2pi h_j k_s·x),
F_alpha(x,xi)=(Ax,B xi+grad V_alpha(Ax)).
Quantization at q is U_q(alpha)=D_{q,V} P_A on ℓ²((Z/qZ)^2), with P_A psi(y)=psi(A^−1y), D psi(y)=e_qV(y):=exp(2pi i q V_alpha(y/q))psi(y). This is standard zero-boundary torus Weyl quantization, fixed-symbol Egorov O(q^-2) (direct midpoint Taylor for D, exact Egorov P_A), classical F_alpha Anosov and Haar mixing for every fixed smooth potential by invariant graph construction for triangular derivative and continuous Haar-preserving fiber conjugacy. Full proofs of these standard claims in prior nonlinear skew note; brief details: derivative cocycle [[A,0],[C(x),B]] with uniformly bounded C, stable graph determined by making B-unstable forced sum of future exponentially decaying A-stable components vanish; unstable graph analog by past forcing. Finite graph series converge uniformly, stable and unstable complementary, yielding exponential contraction (polynomial t factor times rho^t harmless), and continuous fiber shear g(Ax)−B g(x)=grad V(Ax) exists by summing B-stable past and B-unstable future, preserving Haar by fiber translations. The map is NOT C¹ affine-conjugate for a.e. alpha: (0,0) is fixed because potential even, and derivative lower-left Hess V(0)A yields nontrivial Jordan block at repeated expanding eigenvalue lambda whenever cross Hessian <u_−,Hess V(0)u_+>≠0 (orthonormal eigenvectors of symmetric A). This is complement of a proper linear hyperplane in parameter space, since k_1 dot each eigenvector nonzero (k_1 is not an eigenvector of A), so one cosine coefficient alone witnesses nonzero functional. Homology forces linear part of any affine conjugate similar to diag(A,A^−T), which is diagonalizable. These maps preserve Lagrangian fibration, nongeneric among all Anosov maps.

Let f≥0 be fixed compactly supported piecewise C^1 (bounded variation suffices) on (0,∞), e.g. f(t)=16(1−4|t−3/2|)_+². Define
V_N(alpha;f)=N^−2 sum_{m>=1} f(m/N) |Tr U_q(alpha)^m|².
We prove for Lebesgue-a.e. fixed alpha in any bounded box of positive side lengths, V_N(alpha;f)→∫f. Canonical f yields exactly 8/3. By intersecting countably many full measure sets one may handle any prescribed countable test family; claim for requested f already sufficient.

Let J=A−3I=[[-2,2],[2,2]], J²=8I; 8 nonsquare mod11. Identify ring R_l=(Z/PZ)[sqrt8], P=p^l, with vector grid by z=a+b sqrt8↔(a−2b,2b), invertible basis mod p. A multiplication by 3+sqrt8, norm1. Mod p order12 (A^6=−I mod11, A^4≠I, A^3≠I). A^12 mod121=[[12,110],[110,111]], so (A^12−I)/11 mod11=[[1,10],[10,10]], det9 mod11 unit. Matrix p-adic lifting gives exact order T_l=(p+1) p^{l−1}=c_p P, c_p=(p+1)/p. Norm-one group of R_l size T_l (norm onto units: finite field norm onto, each successive lift changes norm by field trace, onto p odd). Therefore A generates full norm-one group.

Nonzero position x in Z/qZ² has common valuation n−l, x=p^{n−l} y with primitive y mod P, l=1,…,n. Primitive ⇔ z∈R_l^× because irreducible modp. Every such cycle has exact T_l and is classified by its unit norm t∈(Z/PZ)^× because norm-one acts transitively on each norm fiber. Cycle count φ(P), total positions φ(P) T_l=(1−p^-2)P². Plus zero fixed cycle.

For each cycle o at level l, write vector of orbit sums a_o=(sum_{y∈o} cos(2pi h_j k_s·y/P))_{s,j}. Its unitary cycle phase is exp(2pi i q alpha·a_o). Weighted permutation trace exactly
Tr U_q(alpha)^m = sum_{o:T_o|m} T_o exp(2pi i (m/T_o) q alpha·a_o)
(including zero cycle T_o=1 with its sampled V phase). Thus absolute all-clock and Heisenberg statistic reduce to finite sums over actual cycles, with no Egorov approximation. Note q rather than P multiplies every orbit phase even for lower shells.

## 2. Exact orbit actions from norm Kloosterman

The linear characters k_1·x and k_2·x correspond to Tr(c_s z) with c_1=1 (norm1) and c_2=2+sqrt8 (norm−4 nonsquare mod11): Tr(c z)=2u a+16v b for c=u+v sqrt8; k·x=k_x a+2(k_y−k_x)b, confirming k1,k2. Harmonic h multiplies c and squared norm by h². On t norm fiber character sum equals G_l(t Norm(c_s) h²), where
G_l(t)=sum_{N(z)=t} e_P(Tr z), e_P(x)=exp(2pi i x/P).
This is real since orbit inversion z→−z, and cosine sum equals G.

Prove exact formula for l>=2. Orthogonality of norm indicator gives
G_l(t)=P^-1 sum_{u mod P} e_P(−u t) sum_{z mod P} e_P(u N(z)+Tr z).
If p|u, inner sum vanishes: translate z by p^{l−1} w, quadratic part change divisible by P while trace translation gives nontrivial additive character modp (Tr onto, choose w), forcing zero. If u unit, complete square N(z+u^-1)=N(z)+u^-1 Tr z+u^-2, so inner sum e_P(−u^-1) times quadratic Gauss product Σ_a e_P(u a²) Σ_b e_P(−8u b²). Standard odd-prime Gauss recurrence g_{p^l}(v)=p g_{p^{l−2}}(v) (split last p-adic digit and force x divisible p when l>=2); base g_p(v)=χ(v) ε_p sqrt p, χ Legendre and ε_p=i for p≡3 mod4, g_1=1. Thus the product is (−1)^l P because χ(8)=−1. Consequently
G_l(t)=(−1)^l sum_{u unit} e_P(−t u−u^-1).
For even l=2h (h>=1), write u=u0+p^h v, u0 mod p^h, v mod p^h. Sum v forces derivative −t+u0^-2 ≡0 mod p^h. If t nonsquare modp no solutions; otherwise two simple roots ±1/r for r²=t mod P (Hensel), and each full lifted root may serve as u0 because changing by p^h only reparameterizes v, quadratic terms vanish. Thus G_l(t)=sqrt P [e_P(−2r)+e_P(2r)].
For odd l=2h+1>=3, use u=u0+p^h v, v mod p^{h+1}. Decompose v=v0+p v1 first to force same derivative condition mod p^h; use full lift u0=±1/r. Taylor through quadratic is exact modP since 3h>=2h+1; derivative zero at lift, quadratic coefficient −u0^-3 gives contribution p^h e_P(∓2r) g_p(∓ r³). Choose the unique square root r with χ(r)=+1 (χ(−1)=−1 for p11). At u0=1/r, Gauss factor −i sqrt p; at −1/r +i sqrt p. Multiply (−1)^l=−1 yields G_l(t)=2 sqrt P sin(4pi r/P). Thus
G_l nonsquare=0; square even l=2√P cos(4pi r/P), odd l=2√P sin(4pi r/P).
Classical Salié formulas, independently derived here.

For each l>=2 and orbit norm t exactly one class s active (Norm c1,c2 opposite square classes), other 8-vectors zero. For active class choose square root r of t Norm(c_s) with χ(r)=+1. Since h_j≡1 modp, root for h_j² multiplier is h_j r modP, also χ=+1. Write z=e_P(2r), ζ=z^p. Then action vector components j=0,...,7 are moments of a two-atom complex signed measure:
even l: a_{o,s,j}=√P [z ζ^j+bar z bar ζ^j],
odd l: a_{o,s,j}=√P [(z/i) ζ^j−(bar z/i) bar ζ^j].
All moments real, each atom coeff magnitude √P. ζ has exact order p^{l−1}. The chosen r runs bijectively through all units with χ=+1 for each active class, one orbit per r, and each ζ angle has at most p aliases z. This supplies explicit frequency encoding.

## 3. Metric integration preliminaries and first harmonic gap bounds

Use normalized Lebesgue probability on any fixed bounded box of positive side lengths in R^16. Constants may depend on box, p, f, not n. For vector beta≠0,
|E e(alpha·beta)| <= C min(1,1/||beta||∞)
by conditioning other coordinates and integrating largest component on interval. Also for K>=2,
E min(K,||alpha·beta||_{R/Z}^{−1}) <= C log(2K)(1+1/||beta||∞).
Indeed the integral of min(K,||t||^-1) over one period O(log K), and an interval of length L contains at most L+2 intersecting period copies; after division by L=get factor 1+1/L. Uniform over interval offset. Weighted finite sums over k with weights f(k T/N) bounded variation uniformly; Abel summation / geometric sum therefore
|sum_k f(k T/N)e(k alpha·beta)| <= C_f min(K,||alpha·beta||^-1)
when number of supported k=O(K), K=N/T.

For distinct cycles o,o' in same level P, same active class, first harmonic differences are nonzero. In even level, cos(4pi r/P) equal cos(4pi r'/P) means r=±r' modP, impossible distinct because χ r=χ r'=1 excludes −. In odd level sin equality likewise requires same r, or sum giving half-period (impossible P odd). Moreover
sum_{o≠o' same class} ||a_o−a_o'||∞^-1 <= C P^{3/2}(log P)^2.
Use first harmonic difference cos(x)−cos(y)=−2 sin((x+y)/2)sin((x−y)/2) or sin diff =2 cos((x+y)/2)sin((x−y)/2). Here half angles 2pi(r±r')/P, and linear map (r,r')→(r+r',r−r') invertible mod odd P. Relevant sin never zero for allowed indices, cos never zero on odd grid. Elementary sum of reciprocals of |sin(2pi k/P)| over nonzero residues, and |cos| over all residues, O(P log P): distance to each zero at integer or half/quarter lattice increments, sum reciprocal harmonic, nearest nonzero distance c/P. Multiply pair bound by (2√P)^−1 from action. Different active classes have disjoint blocks; first harmonic of each nonzero and magnitude≥c√P/P=c/√P, so inverse gap bound per pair C√P, summed C P^{5/2}. Combine same layer all distinct cycles:
sum ||a_o−a_o'||∞^-1 <= C P^{5/2}(log P)^2.
No independence of phases used.

## 4. Discarding low levels and internally bad cycles in full weighted trace norm

Let ||Z||_f²=N^-2 sum_m f(m/N)|Z(m)|², a positive semidefinite norm on finite supported clocks. Split trace into contributions. Low levels l<n/2 (and zero fixed point) can be removed deterministically: for level P, |trace_level(m)|≤C P² 1_{T_l|m}, at most O(N/P+1) support clocks, hence ||trace_level||_f²≤C P³/q². Summing square-root bounds geometrically through P<=√q gives O(q^-1/4) for norm; zero cycle contributes O(q^-1) norm. For high levels l≥n/2 (for large n all l>=2), fix δ=q^-1/100. Remove cycles with internal roots |ζ−bar ζ|<δ. Count at level P is at most C(δ P+p), since ζ on P/p roots grid and for each ζ there are ≤p aliases and arcs where |ζ−ζ^-1|<δ have length O(δ). Let s_l denote number removed cycles.

For ANY subset of level-l cycles of size s_l, exact per-level trace formula and metric expectation give
E ||trace_subset||_f² <= C (P s_l/q² + P^{9/2}(log P)^2/q^5).
Proof diagonal terms: coefficient T_l²/N², O(N/T_l) clocks, times s_l, yields first term. Cross terms at m=k T_l, k≈q²/P (since f supported away zero), exponent frequency k q (a_o−a_o'), use absolute E e bound ≤ C/[k q gap]. Sum over k of 1/k bounded uniformly because support compact away zero and mesh small; combine exact inverse gap estimate of §3 with T_l²/q^4 to get second term. No conditional expectation on other cycles. For removed subset, s_l<=C(δ P+p). Minkowski in L²(parameter × clocks) sums square roots:
(E||removed_all||_f²)^1/2 <= C [√δ +q^-1/2 +q^-1/4 log q],
plus low-level bound O(q^-1/4). Hence E removed norm² decays a fixed power of q times log factors, summable over q=p^n. Markov/Borel-Cantelli gives removed norm→0 for almost every fixed alpha.

Remaining good individual cycles have internal roots separated ≥δ; their total label mass /N tends1 deterministically: removed high cycle mass ≤Σ T_l s_l /q²≤C(δ+q^-1), low positions sum O(q)/N and zero negligible.

## 5. Cross-pair removal for support-near pairs

For remaining good individual cycles, ordered distinct pair (o,o') is near if active class same and at least one root among {ζ,barζ} within δ of a root of other cycle. Different classes no near-pair condition (two separate parameter blocks). All other pairs called good.

Near pairs at respective levels P,P' have count <=C(δ PP'+p min(P,P')): fix one root, count grid roots from other level within O(δ) arc, with at most p aliases, then choose the bound by either fixing level. Let T_max=max(T_l,T_l') since all periods form divisibility tower. Common clocks are m=k T_max with k≈q²/P_max. Pair trace contribution weighted sum is
(T_l T_l'/N²) sum_k f(k T_max/N) e(k alpha·beta),
beta=q (T_max/T_l) a_o − q(T_max/T_l') a_o'.
Apply Abel + integrated absolute estimate of §3. For same-level near pairs, β=q(a_o−a_o'); sum of 1/||β||∞ across ALL same-class distinct pairs <=C q^-1 P^{3/2} log² P. Their absolute expected contribution after multiplying coefficient P²/q^4 and logq, summing levels, O(q^-3/2 log³ q) for inverse-frequency portion; count portion O(δ logq+q^-1 logq).

For cross-level near pairs we show uniformly ||β||∞ >= c A0 δ³>1 for large q, where A0=max(q T_max/T_l √P, q T_max/T_l' √P') grows ≥q√P_max. This uses separate two-atom supports in same block, internal separation δ and amplitude mismatch (ratio of these amplitudes equals sqrt(P_max/P_min)≥sqrt p). Rigorous elementary moment lemma: let μ=c1 δ_z1+c2 δ_z2, ν=d1 δ_w1+d2 δ_w2 with internally δ-separated roots, |c_i|=A0, |d_i|=A1<=A0/√p. Let s=max_{j=0..7}|μ_j−ν_j|. If no w-root is within δ/3 of z1, polynomial (t−z2)(t−w1)(t−w2) isolates c1 times product of distances; coefficients l¹≤8, so 8s>=c A0 δ³. Otherwise unique w1 within δ/3, other distance>=2δ/3, polynomial yields |z1−w1|<=C s/(A0 δ²). If s small enough vs A0 δ³, apply same to z2, matched to w2. Linear Lagrange polynomial L(t)=(t−z2)/(z1−z2) isolates c1, and has coefficient l¹<=2/δ; |L(w1)−1|,|L(w2)|<=C s/(A0 δ³). Thus |c1−d1|<=C s/δ³. But |c1−d1|>=A0−A1>=c A0. Therefore s>=c A0 δ³. If s not small previous case already proves. This establishes beta bound from our action moments (signs/parity absorbed weights). In high levels P_max>=√q, A0>=c q^{5/4}, δ³=q^-0.03, so beta large. This argument uses mismatch of amplitudes of cross-level cycle actions, not phase independence.
Summing count ×T_l T_l'/q^4 over all near pairs/levels yields O(δ+1/q): geometric series ΣP_l²~q², and ΣPP' min(P,P')~q³. Multiplying logq, and adding inverse same-level bound, shows E|total_near_cross|≤C(δ logq+q^-1 logq+q^-3/2 log³q), summable. Thus near cross contribution tends zero a.e. by Fubini/Markov/Borel-Cantelli.

## 6. Good cross terms: exact moment embedding and frequency separation

For every good distinct ordered pair and common clock m in support, define full frequency
F=q (m/T_l) a_o − q (m/T_l') a_o'.
Good pair definition means within each active block, F is vector of moments j=0..7 of u∈{0,2,4} distinct roots separated by δ. Different classes separate blocks. Each atom coefficient modulus exactly q (m/T_l)√P_l = (p/(p+1)) q m/√P_l. Since m≈q² and P_l≤q, lower bound c q^{5/2}; upper bound O(q^{11/4}) by P_l>=√q. Roots on common nested grid of (q/p)-th roots of unity. Coefficients include ± signs of ordered-pair difference and even/odd factors, then an alias z or bar z as in section 2.

We prove that distinct good frequency vectors are q^ε-separated in sup norm with ε=1/10 for large n, with bounded multiplicity of equal vectors. Suppose F,F' within h=q^ε. In any parameter block, moments of μ and ν differ by ≤h, each support has u,v<=4 roots internally δ-separated and each nonzero weight magnitude A>=c q^{5/2}. For any root z_i of μ take polynomial
P_i(t)=prod_{k≠i}(t−z_k)prod_j(t−w_j)
degree at most7, l¹ coefficients ≤2^7. Integration against μ−ν yields |c_i| prod_other_z |z_i−z_k| prod_j |z_i−w_j| ≤2^7 h. If no w-root within δ/3, left ≥c q^{5/2} δ^{u+v−1}, contradiction. If v=0, same contradiction. Thus unique nearest w-root within δ/3; all other w-roots distance≥2δ/3. Therefore actual nearest distance ≤C h q^{-5/2} δ^{−(u+v−2)} <=C q^{.1−2.5+.06}≪1/q. Since roots lie on common q/p-grid distinct roots have distance ≥c/q; matched root must equal exactly. Repeat in reverse, giving identical root sets blockwise (including empty blocks).

With identical root sets, isolate each coefficient via Lagrange polynomial ∏_{k≠i}(t−z_k)/(z_i−z_k) degree≤3, l¹ norm≤C δ^-3. Thus matched coefficient difference ≤C h δ^-3 =C q^.13. Each fixed root ζ has exact order p^{l−1}, hence determines level P_l uniquely. Its coefficient magnitude for F is (p/(p+1)) q m/√P_l, likewise for F' replacing m'. If m≠m', magnitude gap ≥c q/√P_l≥c √q, contradiction. Hence m=m'. For fixed root, possible unit coefficient phases are among finitely many z satisfying z^p=ζ times {1,−1,i,−i} (includes possible conjugate orientation, order signs), with distinct choices separated by positive constant depending only p. Since magnitude at least c q^{5/2}, the small coefficient difference forces phases exactly equal. Thus all coefficients equal and F=F'. This proves separation. If F=0, polynomial isolating one root in any nonempty block contradicts nonzero weight, so no good zero-frequency term (not needed for L² but noted).

Multiplicity bounded by C_p: identical F establishes same clock and all root sets/coefficient values by the same zero-difference argument. Each cycle contributes one conjugate root pair, no coincidences within the same good block, so these support pairs determine layer and active norm class. There are at most 2p choices of root representative z for each conjugate root pair (p aliases and orientation), and fixed norm t determined by square r and class. At most 2 ways to assign ordered two cycles. Hence at most 8p² terms can yield the same F (any loose fixed Cp sufficient).

Good cross sum equals Σ_F c_F e(alpha·F) with coefficients from f(m/N)T_l T_l'/N², bounded per term by C/q². The number of terms before grouping is O(q³): for P<=P', pair count O(P P'), common clock count O(q²/P'), total O(q²P). Sum l<=l' geometrically first over P<=P', then over P'<=q, gives O(q³). Multiplicity bounded therefore Σ_F |c_F|²<=C/q. To bound parameter L² norm, choose nonnegative smooth compactly supported bump rho≥1 on chosen parameter box, with Fourier transform rapid decay. Then ∫box |Σ c_F e(alpha F)|²≤Σ c_F conj c_G hat rho(G−F). Uniform row sums of absolute kernel bounded: distinct F separated by q^ε>=1 in R^16, so packing bound gives O((1+R)^16) points within radius R, and rapid Fourier decay power >16 makes annular sum finite uniformly. Schur bound gives integral <=C Σ|c_F|²=O(1/q). Divide box volume for expectation. Summable along p-tower, so good cross sum→0 a.e. (Markov on squared absolute + Borel–Cantelli). This uses explicit arithmetic frequency encoding of actual orbit actions, not replacement by independent random phases.

## 7. Complete limit

For trace of remaining good individual cycles, expand full square. Diagonal same-cycle terms give
Σ_o (T_l²/N²) Σ_{k>=1} f(kT_l/N)
= Σ_o (T_l/N) [ (T_l/N) Σ_k f(kT_l/N)].
Uniform Riemann convergence bracket→∫f because mesh T_l/N<=C/q→0; sum T_l/N over retained cycles→1 by deterministic label mass bound. The near pairs and good pairs off-diagonal tend zero a.e. by §§5–6. Therefore V_N(retained trace)→∫f a.e. Finally removed weighted trace norm→0 a.e. by §4, so triangle/reverse triangle in weighted trace ℓ² proves V_N(full trace)→∫f a.e. For canonical test ∫f=8/3 exactly. The limit assertion includes all labels and all clocks in the full Heisenberg window; no pointwise trace approximation was made. At each α exceptional set independent of n, potential fixed; integration over parameters used only to prove almost-everywhere deterministic statement. This establishes the full specified weighted form factor; the pair-Poisson conclusion below is different from Sine₂.

## 8. Primary attribution and scope

Classical Salié Kloosterman stationary phase at prime powers verified via primary neighboring results:
- A stationary phase formula for exponential sums over Z/p^m Z and applications to GL(3)-Kloosterman sums, Acta Arithmetica, https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8011.pdf (explicit history of Salié evaluation and stationary phase).
- R. Evans, Kloosterman sums for prime powers in p-adic fields, J. Théorie des Nombres de Bordeaux 21 (2009) 175–190, https://www.numdam.org/item/JTNB_2009__21_1_175_0/; treats norm-constrained/twisted Kloosterman generality. Our completion of square / Salié evaluation itself not priority claim.
- M. Degli Esposti and B. Winn nonlinear quantum cat symmetries, 2005 and S. Kuznetsov weighted-permutation spectral orbit mechanisms 2000 are relevant prior context as cited in earlier odd skew note. Weighted permutation cycle formula, Fourier separation/Schur estimate, Borel–Cantelli are standard techniques. Potential contribution is exact fixed nonlinear family with complete Heisenberg weighted 8/3 limit via explicit orbit-action moment separation and metric parameter proof, not a claim of proof priority without further specialist review.
Preserved Lagrangian fibration and special arithmetic dimensions N=11^{2n} are essential hypotheses. This is a different fixed-map theorem, not native BGS and not a generic Sine₂ universality result. Nonlinear class contrasts prior odd-potential exact-divergence class and shows that same general skew geometry may exhibit either complete weighted plateau or extensive divergence, depending on controlled orbit phase arithmetic.

## 9. Independent-style self-check, exact action replay, and full averaged form-factor measure

Finite exact replay: at P=11² and 11³ enumerated every (a,b)∈(Z/PZ)², counted trace residues 2a in each unit norm fiber t=a²−8b². For each square unit t subtracted predicted cyclotomic polynomial (even level p^h(ζ_P^{2r}+ζ_P^{-2r}); odd level −p^h times both complete p-Gauss expansions with coefficients at ±2r and quadratic offsets −/+p^{l−1}r³ v²), and for nonsquare t compared to zero. For polynomial degree<P, vanishing at primitive ζ_P is equivalent to divisibility by Φ_P=1+X^{P/p}+...+X^{(p−1)P/p}; this holds iff coefficients are constant across all exponent classes r+jP/p, j=0,...,p−1 for each base r<P/p. All 110 unit t at P=121 (55 square,55 nonsquare) and all 1210 at P=1331 (605 each) passed exactly by integer counts. This checks even and odd formula signs and normalization independently of the stationary-phase derivation.

Self-check of analytic bounds: near pair count δPP'+p min from root-grid aliases, coefficient-weighted count sum O(δ+q^-1), same-shell inverse-frequency weighted sum O(q^-3/2 log²P), additional Abel log q as stated. Cross-layer beta amplitude ratio sqrt(p^|l−l'|)≥√p with A0≥c q√P_max, and two-atom polynomial matching bound c A0 δ³, large for P_max≥√q. Low-level norm bound P^{3/2}/q, high bad subset Minkowski roots sum O(√δ+q^-1/4 logq), hence summable expectation squared norm. Removed label fraction O(δ+q^-1); retained diagonal Riemann mesh T/N≤C/q. Good pair Prony isolator degree≤7, near match error q^{.1−2.5+.06}≪1/q, exact root matches fix layers by order, same coefficient moduli force equal integer m because slope gap≥c√q while isolate error q^.13; fixed p-alias phase choices discretely separated, multiplicity ≤8p². Cross pairs all clocks and layers count O(q³), weights O(q^-2), Schur row sum bounded by Euclidean separated-frequency packing. No uniform numerical lower bound on spectral quantities needed. These estimates have passed independent audit.

Scientific stronger statement: define locally finite positive measure of full normalized traces on (0,∞),
sigma_N(alpha)=N^-2 sum_{m>=1} |Tr U_q(alpha)^m|² delta_{m/N}.
The proof applies to each nonnegative compact BV (in particular piecewise-linear continuous) weight supported in [a,b]⊂(0,∞). No special property of the canonical weight or support t>1 was used: common clock k in [aN/T,bN/T] gives a positive harmonic sum bounded independently of n; BV yields Abel bound; Riemann sums converge. Take a countable dense family of nonnegative rational piecewise-linear functions on rational compact intervals away from zero, together with nonnegative compact majorants ≥1 on each such interval. Intersect their individual full-Lebesgue-measure parameter sets. For an arbitrary continuous real compactly supported function f on (0,∞), approximate uniformly by differences of these piecewise-linear functions on a fixed compact rational interval. Positivity and the corresponding majorant's uniformly bounded integral against sigma_N show the approximation error uniformly bounded by sup norm error times that majorant integral. Thus on one full-measure parameter set simultaneously for ALL f∈C_c((0,∞)), integral f d sigma_N→integral f dt, i.e. vague convergence sigma_N→Lebesgue measure dt on positive time axis. The same implies convergence for fixed compact BV weights, whose discontinuity set is at most countable and hence dt-null (or use their direct proof). In particular indicator bands with endpoints a,b>0.

Interpretation: the full Heisenberg-scale averaged form factor is FLAT, Poisson-like, not the CUE ramp min(t,1). For any nonzero nonnegative test supported entirely in (0,1), this family gives integral f dt strictly exceeding CUE limit integral t f dt. For high canonical window [1.25,1.75], both targets coincide at 8/3. Therefore one high-window 8/3 plateau does not alone certify BGS/Sine₂; this is an actual fixed analytic nonlinear family with complete all-positive-time flat averaged form factor, not merely a selected nonuniversal contribution. Prior odd potential families diverge in analogous geometry, so the arithmetic impulse phase texture determines sharply different complete laws. No generic Anosov or native claim.

## 10. Stronger full microscopic factorial pair-Poisson law (uniform-band extension; independently audited)

The same metric estimates yield enough low/high-frequency control to derive the actual local pair law, not just sigma_N vague away zero. Set gamma=1/1000, error tau_N=q^-1/200, J_N=floor(q^gamma), R_N=floor(gamma log_2 q). Consider disjoint half-open indicator bands [j,j+1), 1<=j<=J_N, and dyadic bands [2^-r,2^{-(r−1)}) for r=1,...,R_N covering [2^-R_N,1). All have length <=1 and lower endpoint >=q^-gamma. At most O(q^gamma+logq) bands. Test weights f_B=1_B have uniform sup and total variation ≤2.

**Uniformity check.** For each such band the clock count per common period T_l or T_max is O(N/T_l) or O(N/T_max) (even if band narrower), since N/T_max≥c q. The ratio of its upper to lower time endpoints ≤2, and minimum clock index k=m/T_l≥c q^{1−gamma} so sum_{k supported} 1/k=O(1) uniformly, exactly what §4 first moment requires. Abel Dirichlet bound uses K=N/T_max and uniform BV, independent of large j. Near-pair beta unchanged. Good frequency encoding coefficients are now ≥c q^{5/2−gamma}, with no harmful upper-bound use in polynomial root isolation. Matching root error ≤C q^{.1−2.5+gamma+.06}≪q^-1; coefficient isolation and integer m gap ≥c √q unchanged. Good frequency separation and constant multiplicity survive. Number of good cross terms per band still O(q³), weight O(q^-2). Thus all three estimates (with constants uniform in B) hold:
E||removed||_{f_B}² ≤ C(q^-1/100+q^-1/2 log²q),
E|near_cross_B| ≤ C(q^-1/100 logq+q^-1 logq+q^-3/2 log³q),
E|good_cross_B|² ≤ C/q.
Use Markov on removed energy and near absolute value and Chebyshev on good cross, threshold tau_N=q^-1/200 for all three. Failure probability per band ≤C q^-1/200 logq+C q^-99/100. Union over O(q^gamma+logq) bands is summable since gamma=.001<1/200=.005. Therefore for a.e. fixed alpha, eventually all these bands simultaneously satisfy removed squared norm, near and good-cross absolute values ≤tau_N.

The retained diagonal for indicator B equals |B| times retained label fraction plus O(T_max/N)=O(q^-1) mesh error, uniformly location and width of B (interval Riemann sums count at most two endpoint discrepancies). Since removed deterministic label fraction O(q^-1/100+q^-1), retained energy = |B|+O(tau_N). It is ≤2 for all bands eventually. Weighted norm triangle then bounds full-energy minus retained-energy by 2 sqrt(2 tau_N)+tau_N. Hence on a.e. fixed alpha eventually
sigma_N(B)=|B|+O(q^-1/400)
uniformly over these high integer and low dyadic bands.

**Very small positive times.** Consider indicator 0<m/N<2q^-gamma (covers the missing interval t<2^-R_N since 2^-R_N<2q^-gamma). For level P≥p² use all its cycles and per-level expectation bound as in §4: diagonal ≤C q^-gamma P²/q² by counting floor(2N q^-gamma/T_l) multiples; cross sum now has k≥1 with sum_{k≤2N q^-gamma/T_l}1/k ≤C log q (no support-away-zero assumption); inverse gap sum gives cross ≤C P^{9/2} log³q/q^5. For l=1 and zero cycle finite numbers of positions, deterministic energy ≤C q^-2 (since number clocks ≤N and trace bounded), no phase evaluation needed. Minkowski and geometric sum over levels yield
E sigma_N((0,2q^-gamma)) ≤ C(q^-gamma+q^-1/2 log³q+q^-2),
summable. Thus this missing very-low-time mass tends zero a.e. by Tonelli (sum expectations finite). For any fixed ε>0, cover (0,ε] by very-low-time region plus dyadic bands up to smallest dyadic upper endpoint not less than ε (≤2ε). Uniform error O(q^-1/400) times O(logq) vanishes. Consequently limsup sigma_N((0,ε])≤2ε a.e.; in particular no limiting atom at scaled time zero from positive clocks.

**High-time tails.** For every Schwartz test ψ on R, high positive tail from integer j>=K to J_N bounded by 2 C_M sum_{j>=K} (1+j)^−M on a.e. eventual set, since sigma_N([j,j+1))≤2. Beyond J_N deterministic bound per band is ≤N+1 (|Tr|≤N, at most N+1 clocks in length-N integer window, normalized each ≤1). Thus beyond-J_N tail bounded by C_M(q²+1)(q^gamma)^{1−M}→0 by choosing M>1+2/gamma, available for Schwartz. Combining with small-time mass control and vague convergence on (0,∞) from §9 shows ∫ψ d sigma_N→∫_0^∞ ψ(t) dt for every Schwartz ψ, on a single full-measure parameter set (uniform band controls and countable compact family suffice, then deterministic estimates cover every Schwartz ψ).

**Physical microscopic pair law.** Define full unfolded pair measure
nu_N=(1/N) sum_{a,b=1}^N sum_{ell∈Z} delta_{N(theta_a−theta_b+ell)}.
For any g∈C_c^∞(R), Fourier convention hat g(t)=∫g(x)e^(-2pi i t x)dx, periodized Poisson summation gives
nu_N(g)=sum_{m∈Z} hat g(m/N)|Tr U_q^m|²/N²
=hat g(0)+∫_0^∞ [hat g(t)+hat g(−t)] d sigma_N(t).
For fixed N absolute convergence is valid since hat g Schwartz and |Tr|≤N. From preceding uniform tails and convergence, limit=hat g(0)+∫_R hat g(t)dt=∫_R g(x)dx+g(0). Excluding identical labels subtracts sum_{ell}g(N ell), exactly g(0) eventually for compact g. Thus complete microscopic factorial pair measures converge vaguely to Lebesgue dx a.e. fixed alpha: pass from smooth compact tests to continuous compact tests by uniform approximation and positive smooth majorants (giving uniform local mass bounds). Full pair limit dx+delta_0. This is genuine Poisson TWO-POINT local law, strictly non-CUE/Sine₂; not a full Poisson point-process or all-order correlation theorem. It follows for deterministic fixed analytic maps in the stated parameter family, with no random word or independent-phase model. An alternative moving Abel-weight and positive-kernel uniqueness derivation is supplied below.

Additional primary-literature caveat for full pair result: Steve Zelditch, Level Spacings for Integrable Quantum Maps in Genus Zero, CMP 196 (1998) 289–318, DOI 10.1007/s002200050422, https://arxiv.org/abs/math-ph/0002010, and its Addendum, CMP 196 (1998) 319–329, https://arxiv.org/abs/math-ph/0002011, already prove metric Poisson pair laws for integrable two-parameter quantum-map families along sparse subsequences / Cesàro averages. This is a close conceptual precedent for using fixed-parameter almost-everywhere arguments, but a different integrable classical model. Gamburd, Lafferty, Rockmore, Eigenvalue spacings for quantized cat maps, J.Phys.A 36 (2003), DOI 10.1088/0305-4470/36/12/336, https://iopscience.iop.org/article/10.1088/0305-4470/36/12/336, examines arithmetic special linear group actions and Poisson-type numerical spacing; not our complete local pair theorem for fixed analytic nonlinear skew maps. Marklof's explicit Diophantine Poisson pair laws for inhomogeneous quadratic forms (https://arxiv.org/abs/math/0210197) are similarly established for integrable spectral contexts. Targeted primary search did not find identical nonlinear Anosov skew mechanism and complete pair theorem; no categorical novelty/first-example claim without further review. The exact orbit-action estimates, metric proof and two-point extensions have been independently audited. External peer review and publication priority remain separate questions.

## 11. Parity symmetry sectors separately satisfy Poisson factorial pair law

The even potential commutes with the inversion operator P psi(y)=psi(−y), as does the base permutation. The two parity sectors H_q^± have dimensions N_±=(q²±1)/2, since odd q has one inversion-fixed position zero. We prove the same flat averaged form factor and Poisson two-point result separately in each sector using its OWN mean-spacing normalization, not just after superimposing both sectors.

For a nonzero orbit at primitive level P=p^l, T_l=(p+1)p^{l−1} even and A^{T_l/2}=−I mod P by the prime-tower inversion lemma (A^6=−I mod11, A^{T_l/2} mod p=−I, factor its square minus I). Therefore inversion shifts every such cycle by half its period. Put L_l=T_l/2 and choose basis of parity ± on this orbit:
e_j^±=(δ_{A^j y}±δ_{A^{j+L_l}y})/√2, 0<=j<L_l.
Let d(x)=e(q V_alpha(x/q)), d(−x)=d(x). U sends e_j^± to d(A^{j+1}y)e_{j+1}^± for j<L_l−1, and sends e_{L_l−1}^± to ±d(y)e_0^±. Thus restriction is a weighted L_l-cycle with product phase exactly ± e(q alpha·a_o/2), because even V makes the full orbit sum twice the half-cycle sum. Its trace at clock m equals exactly
L_l 1_{L_l|m}(±1)^{m/L_l} e((m/T_l) q alpha·a_o).
For any two contributing nonzero cycles at a common m, ratios L_l/L_l' are odd powers of p (L_l=6·11^{l−1}). Hence parity of m/L_l and m/L_l' is the same, and in the minus sector common-clock signs cancel in every trace cross product, including between different levels. Equivalently the minus sign at a fixed clock is common to all its contributing nonzero cycles, so their total trace modulus is identical in plus/minus sectors. The plus sector additionally contains the zero-cycle trace e(q m V_alpha(0)), of modulus 1; it is treated in all weighted estimates as before, negligible on main scales and bounded in tails.

For each sign define sigma_{N_±}^±=N_±^-2 sum_{m>=1}|Tr_{H_q^±} (U^m)|² delta_{m/N_±}. All sections §§3–7 and §10 remain valid with sector trace prefactor L_l instead of T_l, common divisibility L_l|m instead of T_l|m, denominator N_±² instead of N²=q⁴, and time m/N_± in the test. These are fixed factor changes: N_±≈q²/2, L_l≈P, supporting m≈q² on fixed positive time windows, common-clock counts O(q²/P_max). The harmonic argument frequency for each orbit is STILL q m a_o/T_l, so good moment atom modulus q m√P/T_l and magnitude difference for distinct integer clocks at least c√q unchanged up to fixed constants; nested roots and count/multiplicity proofs identical. Near pair β now uses q(L_max/T_l) a_o−q(L_max/T_l')a_o'=one-half previous beta, leaving nonzero mismatch/gap bounds and integrated Dirichlet estimate unchanged up to constant. Absolute single-level expectation likewise uses m=k L_l giving q k a_o/2 in exponent, fixed half factor; inverse gap sums unchanged. Low levels removed deterministic P³/q², good/bad count fractions unchanged. Sector retained label fraction tends1, since nonzero orbits contribute half their original labels and zero fixed label occurs only plus: sum_{nonzero o}L_l=(q²−1)/2. Diagonal Riemann mesh L_l/N_±=O(1/q), limit ∫f. Common parity sign cancels in every norm square/cross term (plus zero excluded as low); thus no new phase issue or dependence on α. Uniform-band extension §10 (or positive Abel route) uses the same exponent estimates after replacing m/N by m/N_±, and gives Schwartz-tail control, near-zero energy summability etc. The plus zero cycle contributes at most O(1/N_+) energy on bounded bands and very small time region, negligible.

Therefore after intersecting two additional full-measure parameter sets, for the same a.e. fixed analytic V_alpha,
sigma_{N_±}^± → dt vaguely on positive times, with all tails as above, and unfolded factorial pair measures in EACH sector,
ν_{N_±}^{±,F}=(1/N_±) sum_{a≠b} sum_{ell∈Z} delta_{N_±(theta_a^±−theta_b^±+ell)},
converge vaguely to Lebesgue measure dx by exactly the same Poisson summation normalization (full limit dx+δ0, identical-label subtraction). Canonical V_{N_±}(f)→8/3 in each parity sector. This shows the Poisson two-point law is not an artifact of simply superimposing the obvious inversion-even and inversion-odd spectra. It does not remove the preserved Lagrangian fibration or prove anything about arbitrary further desymmetrizations, higher factorial correlations, Poisson point process, or native BGS.


## Alternative positive-Abel proof of the complete pair-Poisson limit

**Scope.** Independently extends the fixed even-potential theorem the preceding even-potential theorem, same p=11, q=p^n, Hilbert dimension N=q², literal 16-dimensional analytic potentials, fixed α chosen once. We prove the full mean-spacing two-point correlation measure tends to Poisson (diagonal plus Lebesgue), not just canonical plateau, for Lebesgue-a.e. fixed α. This is a distinct special T⁴ symplectic Anosov class preserving Lagrangian fibration, not CUE or the original BGS map. It neither proves higher-order Poisson laws nor weak Poisson point process, nor identifies a specific exceptional/algebraic α. Use the previously audited exact orbit/tower and moment-separation machinery.

### A1. Small-clock estimate including zero and low levels

Fix a bounded coefficient box with normalized Lebesgue probability and ε=1/10. M₀=floor(q^(2−ε)). For each level P=p^l, l≥2, let Z_l(m) be full trace contribution of that level (all φ(P) cycles; T_l=c_p P). For m≤M₀, its normalized square-sum expectation satisfies

E [q^-4 Σ_{m=1}^{M₀}|Z_l(m)|²] ≤ C [M₀ P²/q⁴ + P^(9/2) (log q)^3/q⁵].

Indeed diagonal term q^-4 T_l² φ(P) floor(M₀/T_l) ≤C M₀ P²/q⁴. For off-diagonal, m=kT_l, the integration bound of §3 gives ≤C/(k q ||a_o−a_o'||∞) and the all-pairs reciprocal gap sum ≤C P^(5/2)(log P)². Sum k≥1 to M₀/T_l using ≤C log q; multiply by T_l²/q⁴. Empty clock range contributes zero. No lower time cutoff or independence needed for this estimate. Level l=1 and zero cycle treated deterministically, since P=p fixed and |Z_l|≤CP² on T_l|m; their combined square-root bound is O(√M₀/q²).

By the triangle inequality in L²(parameter×clocks), summing square roots geometrically over P≤q gives

(E [q^-4 Σ_{m≤M₀}|Tr U_q(α)^m|²])^1/2
 ≤ C [√M₀/q + q^-1/4(log q)^(3/2)].

The expectation is O(q^-ε+q^-1/2(log q)^3), summable across q=11^n. By Markov and Borel–Cantelli (countable fixed positive error thresholds), this initial trace energy tends to zero a.e. It follows for all bounded weights on these clocks, e.g. Abel.

### A2. Moving main Abel weight

For each fixed s>0 put B_n=(4/s)log q and w_n(t)=exp(−st)1_{q^−ε<t≤B_n}. Its sup norm ≤1 and total variation after extension by zero ≤2 uniformly. Support upper endpoint B_n=O_s(log q), lower physical clock m>q^(2−ε). The proof of §§4–7 of the fixed even potential theorem applies with these explicit changes:

- Low-level deterministic weighted norms at P≤√q are bounded by C√B_n P^(3/2)/q (at most O(B_n N/P) support clocks). Geometric sum O(√log q q^-1/4), zero cycle negligible.
- For a high-level subset of size s_l, E weighted norm² ≤C [B_n P s_l/q² + P^(9/2)(log q)^3/q⁵]. Diagonal uses upper support, off-diagonal uses sum_{k≤B_n N/T}1/k=O(log q) instead of bounded away-from-zero sum. Bad internal-root cycles remain s_l≤C(δP+p) with δ=q^-1/100. Summing square roots gives E total removed norm² ≤C[B_n δ+B_n/q + q^-1/2(log q)^3] plus deterministic low-level squared norm, summable. Retained label mass /N→1 unchanged, a.e removed norm→0.
- Near cross terms: at common m=k T_max, Abel summation uses sampled w_n uniformly bounded BV and O(B_n N/T_max) supported k; metric reciprocal-norm integral costs O(log(2 B_n N/T_max))=O(log q). All original near-pair counts, reciprocal same-level gaps, cross-level amplitude mismatch β=q(T_max/T_l)a_o−… independent of w_n. Therefore original summable O(δ log q+q^-1 log q+q^-3/2 log³q) expectation remains valid.
- Good cross terms: each moment atom coefficient magnitude =c q m/√P≥c q^(5/2−ε); all δ-separation and nested root-grid conditions unchanged. In recovery lemma, suppose two frequencies differ in sup norm h=q^0.1. The 7-degree isolation polynomial first forces a matching root; nearest distance ≤C h q^−(5/2−ε)δ^−6 =O(q^(.1−2.4+.06))=o(1/q). Thus identical roots exactly by common grid. Lagrange isolates matched coefficients within C h δ^-3=O(q^.13), smaller than magnitude change ≥c√q between distinct integer clocks and phase-alias gap ≥c q^(5/2−ε), so identical m and coefficients. Separation remains h and multiplicity bounded by 8p². Good terms count O(B_n q³), since for P≤P' common clock count ≤C B_n q²/P', summing PP'×that over levels geometrically. Each coefficient ≤C/q² since w_n≤1, hence grouped square-sum O(B_n/q). Fixed smooth majorant of coefficient box and rapid Fourier decay with uniform separated packing gives L² expectation O(B_n/q), summable. Good cross contribution tends zero a.e.
- Diagonal weight equals Σ_retained (T_l/N)[(T_l/N)Σ_{k≥1}w_n(kT_l/N)]. The bracket differs from ∫w_n by O(T_l/N) uniformly, because Riemann-sampled error for compact BV weight extended by zero is bounded by mesh times its total variation, not by support length. Mesh ≤C/q, ∫w_n→1/s. Summed retained label mass/N→1 gives diagonal→1/s.

Consequently weighted norm² of retained trace tends 1/s; reverse triangle and removed norm o(1) transfer to full trace. Tail m>B_n N costs at most Σ_{m>B_n N}e^-sm/N≤C_s N e^-sB_n=O_s(q^-2) deterministically from |Tr U^m|≤N. Initial m≤M₀ energy o(1) from §1. Hence on almost every fixed α,

A_N(s):= N^-2 Σ_{m≥1} exp(−sm/N)|Tr U_q(α)^m|² → 1/s.      (A)

Take a countable intersection over s∈Q_{>0}; because A_N(s) decreases in s and 1/s continuous, squeeze each real s>0 between rational parameters to obtain (A) simultaneously. Countable box cover extends to Lebesgue-a.e. α in R^16. Exclude affine conjugacy hyperplane from the previously proved generic nonlinear property as desired. This proof uses only parameter integration to establish a deterministic almost-everywhere result with fixed coefficients and all q=11^n.

### A3. Exact positive Poisson test and gap measure

For unfolded eigenangles x_j=N θ_j with θ_j∈R/Z, define principal-lift ordered gap measure ν_N=N^-1 Σ_{j,k} δ_{[x_j−x_k]_N} on [−N/2,N/2). Includes diagonal labels and multiplicities. Its periodic extension ν̄_N=Σ_{r∈Z}(translate by rN)_*ν_N has identical integrals on every fixed compact real interval for all sufficiently large N, so the two have the same vague limits despite different total masses. Principal ν_N has total mass N, periodic ν̄_N locally finite and infinite total mass; keep principal for following global kernel integrals. Principal measure is even away from possible antipodal seam, whose location escapes every compact.

Put r=e^(−s/N). Poisson kernel P_r(θ)=(1−r²)/(1−2r cosθ+r²)=Σ_{m∈Z} r^|m| e^{imθ}. For K_{N,s}(y)=N^-1 P_r(2π y/N),

∫ K_{N,s}(y) dν_N(y)
 = N^-2 Σ_{m∈Z} e^(−s|m|/N)|Tr U^m|²
 = 1+2 A_N(s) → 1+2/s.       (B)

Exact equality by finite spectral expansion and absolute summability for fixed N. Do not integrate this periodic kernel against ν̄_N over the entire line (would diverge). On principal |y|≤N/2,

K_{N,s}(y)= sinh(s/N)/[N(cosh(s/N)−cos(2π y/N))] → k_s(y)=2s/(s²+4π²y²),

uniform on each fixed compact in y. For fixed s and N≥s, sinh(s/N)≍s/N; cosh(s/N)−1≍s²/N², and 1−cos(2π y/N)=2sin²(πy/N)≍y²/N² throughout shortest lifts, with uniform constants. Therefore K_{N,s}(y)≍s/(s²+y²) on entire principal interval, with constants independent of s when N≥s.

For any R fixed, K_{N,1} has positive lower bound on [−R,R] uniformly for large N; (B) bounds ν_N mass there. Thus every sequence admits a vaguely convergent further subsequence ν_N→ν positive locally finite, even. We must exclude escaped weighted mass, not assume global tightness. For any R≥s'≥s>0, N≥s', and principal |y|>R, comparison gives

K_{N,s}(y)/K_{N,s'}(y) ≤ C(s/s') (s'^2+y²)/(s²+y²) ≤2C s/s'.

Hence limsup_N ∫_{|y|>R}K_{N,s} dν_N ≤C(s/s')(1+2/s') by (B) for s'. Take s'=R and then R→∞, giving O_s(1/R). With fixed compact continuous cutoff φ_R equal to one on |y|≤R and zero on |y|≥2R, uniform compact kernel convergence and vague convergence first transfer ∫φ_R K_{N,s} to ∫φ_R k_s. Choose cutoffs increasing to one; the preceding tail estimate and monotone convergence then give

∫_R 2s/(s²+4π² y²) dν(y)=1+2/s,   all s>0.      (C)

No hidden loss of mass at moving seam or vanishing microscopic scale.

### A4. Stieltjes uniqueness and conclusion

Lebesgue measure dy plus δ₀ has (C): ∫_R 2s/(s²+4π²y²)dy=1 and atom at 0 contributes 2/s. To see uniqueness among even positive locally finite ν satisfying (C), push forward by x=(2π y)² to μ on [0,∞). Then ∫(s²+x)^−1 dμ(x)=1/(2s)+1/s². The candidate μ₀ from dy+δ₀ has the same transform. Since a=1 gives ∫(1+x)^−1 dμ<∞, define finite ρ=(1+x)^−1 μ and similarly ρ₀. Under u=(1+x)^−1∈(0,1], push ρ to finite measure ρ̃ on [0,1] assigning no mass at u=0. The recovered Stieltjes transform for a=s²>0 is

∫(a+x)^−1 dμ(x)
= ∫ (1+x)/(a+x) dρ(x)
= ∫_{[0,1]} [1+(a−1)u]^−1 dρ̃(u).

For |a−1|<1 the integrand geometric series in (a−1) converges uniformly, so equality of transforms implies equality of all moments ∫u^k dρ̃ by power-series uniqueness. Polynomials uniformly dense in C([0,1]), hence finite measures ρ̃=ρ̃₀, then ρ=ρ₀ and μ=μ₀ by multiplying by 1+x. Since ν even, μ determines ν uniquely (symmetric lift, separating zero). Thus ν=dy+δ₀. Every subsequential vague limit is the same, so full sequence ν_N and periodic ν̄_N converge vaguely to dy+δ₀. On subtracting identical labels, ν̄_N−Σ_{r∈Z}δ_{rN} (or principal ν_N−δ₀) converges vaguely to Lebesgue measure. This is the complete mean-spacing pair-correlation law of Poisson rather than CUE, simultaneously for every continuous compactly supported real test. It does not give higher correlation orders or Poisson process convergence.

At the canonical window >1, form-factor plateau equals CUE, and V_N→8/3 as previously established. On tests inside (0,1) the weighted law ∫f differs strictly from CUE ∫t f. The explicit fixed nonlinear Anosov family is thus a genuine **pair-Poisson** theorem, not Sine₂ universality and not the literal original BGS model. No claim of publication priority beyond separate literature audit. The independent direct norm-fiber cyclotomic replay at P=121 and 1331 for every unit norm t confirmed the exact Salié sign and formula used in the original theorem (all 110/1210 units).

**Independent exact replay and related result.** The [norm-action replay](../../computations/verification/replay_fixed_even_skew_norm_actions.py) compares the integer cyclotomic residue-class coefficients for all 110 and 1210 unit norm values at (P=121,1331), respectively. The [odd-skew isospectral theorem](fixed_nonlinear_odd_skew_exact_isospectral.md) establishes the contrasting divergent canonical law on a different explicit odd-potential family. All proofs at their stated scope passed independent mathematical review; neither external journal acceptance nor publication priority is asserted.

Exact additional symmetry identity: every half-cycle length is 6·11^{l−1}; a phase rotation by 1/12 turn changes every even nonzero-cycle product by −1. Therefore the odd spectrum equals the even spectrum with the zero-position eigenvalue removed and rotated by 1/12 turn. Independent parity proof and this relation passed audit.

**Prior attribution.** D. Kelmer, *Scarring for Quantum Maps with Simple Spectrum*, Compositio Math. 147 (2011), 1608–1612, [arXiv:0801.2493](https://arxiv.org/abs/0801.2493), Proposition 3.1, gives the cotangent skew-Anosov cycle spectral grids. The present conclusions concern independently derived spectral statistics, not novelty of that model or cycle formula.
