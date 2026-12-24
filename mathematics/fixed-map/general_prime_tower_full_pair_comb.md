# Complete clock-scale pair law and arithmetic inverse theorem for symplectic quantizations

**Claim:** BGS-TRACE-1157.

## Status and scope

Proved standalone theorem with exact inputs and no unproved dynamical estimate. This is a distinct class of actual hyperbolic toral maps and their exact Weil quantizations, NOT the BGS literal fixed nonzero kick, and NOT a counterexample for a generic nonlinear fixed kick. The arithmetic period, trace formula, and nonuniversal spectra of unperturbed cat maps are classical. Candidate contribution worth integrating only with honest priority caveat: the explicit all-odd-prime, all-dimensional Smith-data pair-comb law with uniform-in-displacement error (including primes with nonsimple reduction and orders divisible by the prime), complete weighted limit, higher-dimensional weak-empty vs divergent second factorial mass dichotomy, and exact selected example. No claim of literature priority or journal-scale novelty without further review.

## Theorem and definitions

Fix an odd prime p, g>=1 and a hyperbolic S in Sp(2g,Z). Put q_n=p^n, N_n=q_n^g, H_n=l^2((Z/q_n Z)^g). Use finite Weyl quantization: for z=(a,b), let W_n(z) psi(x)=exp(2pi i b·(x+2^{-1}a)/q_n) psi(x+a), where inverse 2 is taken modulo q_n. The Weyl operators form an orthogonal basis of End(H_n). Their multiplication has symplectic cocycle and adjoints W(z)^*=W(-z). Symplectic permutations of this basis yield *-automorphisms of End(H_n), hence are inner, implemented by a unitary U_n unique up to phase. Equivalently choose U_n with exact Egorov U_n^* W_n(z) U_n=W_n(S^T z) if the frequency labels are in physical (position,momentum) order. Transposition and reordering do not alter kernel cardinalities or Smith data. No ambiguity from scalar phases remains in squared traces or differences of eigenphases.

Let D=ord(S mod p). Let s_1<=...<=s_{2g} be the p-adic Smith exponents of S^D-I (all finite and >=1, because S is hyperbolic and S^D=I mod p). Set s=s_1.
For n>=s the true projective period is T_n=D p^{n-s}. Let alpha_j=p^{-sum_i (j-(s_i-s))_+}, j>=0 (alpha_0=1). The eigenphases theta_a in R/Z, repeated with multiplicity, lie on a common translate of the T_n-th roots grid.

Define the complete periodized pair measure in clock units (includes diagonal labels)
eta_n=(T_n/N_n^2) sum_{a,b=1}^{N_n} sum_{ell in Z} delta_{T_n(theta_a-theta_b+ell)}.
It is supported on Z. Uniformly for ALL k in Z,
eta_n({k})=w(k)+O_{S,p}(n p^{-n}),
where
w(k)=sum_{j>=0}(alpha_j-alpha_{j+1}) p^j 1_{p^j|k}.
Every coefficient is nonnegative; the series converges absolutely and uniformly. This is the full pair law on this microscopic scale; it describes not a subsector, but every pair. Its Cesaro occupation average is 1, and w(0)=sum_{j>=0} alpha_j phi(p^j), with phi(1)=1.

In standard mean-spacing units define
nu_n=(1/N_n) sum_{a,b} sum_ell delta_{N_n(theta_a-theta_b+ell)}.
For g=1, let l=p^s/D. Then nu_n converges vaguely to l sum_{k in Z} w(k) delta_{lk}. Excluding identical eigenvalue labels subtracts exactly delta_0 on any fixed bounded interval for large n. In the common case g=1 and s_1=s_2=s, w(k)=(1+1/p)(1-p^{-(v_p(k)+1)}) with v_p(0)=infinity. If g>=2, the zero atom of nu_n equals (N_n/T_n)(w(0)+O(n p^-n)) and tends to infinity, even after subtracting the identical-label atom. With a uniformly chosen spectral origin the unfolded point process nevertheless converges weakly to the empty process, because the support grid is too sparse. Thus its unit mean density does not pass to its weak limit: lack of uniform integrability is explicit.

## Full proof

1. Finite Weyl trace identity. For nonzero z, trace W(z)=0: nonzero shift a gives no diagonal entries; if a=0 and b!=0, orthogonality of finite additive characters gives zero. Products reduce to W(z-z') times a phase, so the Weyl basis is orthogonal with N_n^2 vectors, hence spans End(H_n). The prescribed finite symplectic action preserves its multiplication and adjoint and yields a *-automorphism. An automorphism of a full complex matrix algebra is inner: it carries a complete family of rank-one matrix-unit projections and matrix units to another such family; choose an orthonormal basis matching these matrix units, giving a unitary implementer. On End(H_n), exact adjoint action of U_n^m permutes the Weyl basis, with trace exactly the number of fixed labels. On the eigenbasis of U_n, eigenvalues of the same action are exp(2pi i m(theta_b-theta_a)), whose sum is the squared modulus of the trace of U_n^m. Thus
a_n(m):=|Tr U_n^m|^2/N_n^2 = p^{-2gn} #ker(S^m-I mod p^n).
Moreover U_n^m is scalar iff it acts trivially on every Weyl operator, iff S^m=I mod p^n, since distinct Weyl labels are orthogonal. Therefore the projective period equals the classical modular order.

2. Matrix lifting, including ramified primes and nonsemisimple mod p. With X=S^D-I in p Mat_{2g}(Z_p), and integer k not divisible by p, (I+X)^k-I=X(kI+X R), with the parenthesis p-adically invertible. If k=p, the binomial expansion gives (I+X)^p-I=p X Q with Q=I+sum_{r=2}^{p-1} (binom(p,r)/p) X^{r-1}+X^{p-1}/p congruent to I mod p (p is odd). Apply this repeatedly, replacing X by the higher power minus I, and then treat the coprime part. For every k>=1,
S^{Dk}-I=p^{v_p(k)}(S^D-I) Q_k, Q_k in GL_{2g}(Z_p).
Consequently all p-adic Smith exponents are exactly s_i+v_p(k). For n>=s, the condition S^m=I mod p^n first forces D|m (reduction mod p); writing m=Dk, it then forces v_p(k)>=n-s. Thus T_n=D p^{n-s} exactly, even if p|D.

3. Non-D-divisible modes have negligible total normalized trace energy over one period. For any m>0 with D not dividing m, S^m-I has at least one unit Smith divisor, because it is not the zero matrix modulo p. Since
S^{mD}-I=(S^m-I)(I+S^m+...+S^{(D-1)m}),
the image of the product is contained in the image of S^m-I over Z_p; the cokernel of S^m-I is a quotient of that of S^{mD}-I. The latter is annihilated by p^{s_max+v_p(m)} by step 2 with k=m. Every Smith exponent of S^m-I is therefore <=s_max+v_p(m), where s_max=s_{2g}. For v=v_p(m),
a_n(m)<=p^{-2gn+(2g-1)min(n,s_max+v)}.
The number of positive m<T_n with valuation v is <=T_n p^{-v}=O(p^{n-v}). For v<n-s_max the summed bound is a fixed constant times p^{-(2g-1)n} sum_{v=0}^{n-s_max-1} p^{(2g-2)v}; this is O(n p^-n) for g=1 and O(p^-n) for g>=2. For v>=n-s_max, the bound per mode is p^-n and the number of modes is O(1), since sum_v p^{n-v}=O(1) beginning at n-s_max. Thus the entire non-D part has l^1 norm O(n p^-n). Constants depend only on S,p.

4. Fourier inversion. Let r_n(t) count phase differences congruent to t/T_n modulo 1. Since eigenphases lie on a common translated T_n-grid, discrete Fourier transform gives
(T_n/N_n^2) r_n(k mod T_n)=sum_{m=0}^{T_n-1}a_n(m) exp(-2pi i m k/T_n).
The left side equals eta_n({k}) precisely (the periodized pair law, not a window approximation). The m=0 term is 1. For m=Dl (0<l<p^{n-s}), write uniquely l=p^{n-s-j}u with 1<=j<=n-s, 1<=u<p^j, p not dividing u. Step 2 shows a_n(m)=alpha_j. The exponential is exp(-2pi i u k/p^j), whose sum in u is the Ramanujan sum c_{p^j}(k)=p^j 1_{p^j|k}-p^{j-1}1_{p^{j-1}|k}; this follows by subtracting the sum over p-divisible residues from the full geometric sum. Hence the finite Fourier law is
eta_n({k})=1+sum_{j=1}^{n-s} alpha_j c_{p^j}(k)+O(n p^-n).
For j>=max_i(s_i-s), alpha_j=C p^{-2gj}, C=p^{sum_i(s_i-s)}. Since |c_{p^j}|\le p^j, the remaining infinite tail is O(p^{-(2g-1)n}), uniformly in k. Telescoping the Ramanujan terms yields exactly the positive comb expression w(k). The average over integers of 1_{p^j|k} is 1/p^j, so uniform absolute convergence permits averaging and gives sum_j(alpha_j-alpha_{j+1})=1. At k=0 the Ramanujan sums are phi(p^j); formula follows. When g=1 and s_i=s, alpha_j=p^-2j and summing (1-p^-2)p^-j for j=0,..,v_p(k) gives the stated closed formula.

5. Standard unfolded scale. nu_n is (N_n/T_n) times pushforward of eta_n under x -> (N_n/T_n)x. For g=1, N_n/T_n=l constant, bounded windows contain finitely many grid sites, and the uniform atom estimate gives vague convergence. For g>=2, N_n/T_n=p^{(g-1)n+s}/D tends to infinity, proving zero atom divergence and its persistence after subtracting self labels. For root uniform in R/Z, a fixed unfolded interval of length L can contain any eigenphase only if root belongs to union of at most T_n arcs of length L/N_n. Its probability is <=L T_n/N_n ->0, proving weak convergence on compact sets to empty process. Expected count, however, equals L exactly by translation averaging (count multiplicity). For g=1 the weak local process cannot converge to sine_2: choose two sufficiently short disjoint positive-length intervals whose difference interval misses l Z. Their simultaneous occupancy is impossible for every n and every origin. The sine_2 process has strictly positive two-point intensity between these intervals, hence positive simultaneous-occupancy probability. This contradiction can be tested by product of bounded continuous functionals (1-exp(-<bump,xi>)) supported in the two interval interiors, continuous in vague topology. No uniform-integrability assumption needed.

## Complete weighted form factor

Let f in C_c((0,infinity)) be real. Extend a_n(m) periodically to all integer m by scalar period. Define V_n(f)=sum_{m>=1} f(m/N_n) a_n(m).
For g=1 write a=D/p^s=T_n/N_n. The D-part of every period exhibits exact coefficients above, and non-D modes have total absolute energy O(n p^-n) per period. The compact support meets O_f(1) periods (since T_n/N_n=a>0). Sorting all D-divisible positive times (including all multiples of T_n) gives
lim V_n(f)=sum_{k>=1}f(a k)+sum_{j>=1}alpha_j sum_{k>=1,p not dividing k} f(a k/p^j).
For each j, the number of k in support is O_f(p^j+1); the tail therefore is O(p^{-(2g-1)j}) and permits truncation/convergence (here g=1). This is a full-statistic limit without any assumption on omitted pairs/clocks.

For g>=2, a=T_n/N_n ->0. Uniformly across r=0,...,T_n-1, the shifted Riemann sums
(T_n/N_n) sum_{k in Z} f((kT_n+r)/N_n) -> integral f.
This follows from uniform continuity of f on a compact interval covering its support, with mesh T_n/N_n. Terms with m<=0 are zero by support. Sum over residue classes weighted by a_n(r)>=0, which have total sum eta_n({0}) -> w(0) by step 4. It follows
V_n(f)/(N_n/T_n) -> w(0) integral f.
In particular the weighted form factor diverges like p^{(g-1)n} for any nonnegative nonzero f, not the CUE plateau.

## Exact example on a genuinely hyperbolic arithmetic map

Take g=1, S=[[1,2],[2,5]], p=7. S has trace 6 and determinant 1, hence hyperbolic. S is I mod2, so also admits ordinary zero-boundary torus Weyl exact quantization. S^3-I=[[28,70],[70,168]], determinant=-196, and S,S^2 not I mod7. Therefore D=3, s_1=s_2=1, a=3/7, alpha_j=7^{-2j}; Hilbert dimensions 7^n. Choose exactly the same test shape as canonical BGS:
f(t)=16(1-4|t-3/2|)_+^2
(support [5/4,7/4], integral 8/3, CUE limiting expected plateau on this support 8/3). The full limit of V_n(f) is the exact rational 187432/114095 = 1.6427713747315833..., strictly less than 2 and 8/3.

Exact derivation (root computation independently audited): define S_f(Q)=sum_{k>=1}f(3k/Q). For odd Q=7^r, reflect k to Q-k (left/right contributions equal); hence
S_f(Q)=32/Q^2 sum_{ceil(5Q/12)<=k< Q/2}(12k-5Q)^2.
If Q=12m+1, this finite sum before factor is sum_{r=0}^{m-1}(7+12r)^2=48m^3+12m^2-11m, yielding S_f(Q)=(8/9)Q-32/Q+280/(9Q^2).
If Q=12m+7, put c=m+1=(Q+5)/12. It is sum_{r=0}^{c-1}(1+12r)^2=48c^3-60c^2+13c, yielding S_f(Q)=(8/9)Q-32/Q-440/(9Q^2). Since 7^r is 1 mod12 for even r and 7 mod12 for odd r,
S_f(7^r)=(8/9)7^r-32*7^{-r}+[-80/9+40(-1)^r]7^{-2r}.
S_f(1)=0. The coprime restriction in the complete limit subtracts S_f(7^j) from S_f(7^{j+1}); this holds also at j=0 since S_f(1)=0. Thus V_infty=sum_{j>=0}7^{-2j}(S_f(7^{j+1})-S_f(7^j)). Four elementary geometric sums give
(8/9)(7-1)/(1-1/7)-32(1/7-1)/(1-7^-3)+(-80/9)(7^-2-1)/(1-7^-4)+40(-7^-2-1)/(1+7^-4)=187432/114095.
The complete arithmetic class nonuniversality is long known; this is a new candidate explicit closed benchmark for this specific window rather than evidence about literal BGS.

## Nonlinear (conjugate) class

For S=I mod2, ordinary integer-frequency torus Weyl operator W_phys uses phase b·(x+a/2)/q rather than modular inverse 2; W_phys(a,b)=(-1)^{a·b}W_fin(a,b). The congruence S=I mod2 preserves this parity, so finite exact Egorov is also exact on W_phys, with natural Fourier labels in position/momentum coordinates. For any fixed real C^\infty periodic V(q_position), define phi(q_position,p_momentum)=(q_position,p_momentum+grad V(q_position)), symplectic smooth shear (analytic if V analytic), and D_n psi(x)=exp(2pi i q_n V(x/q_n)) psi(x). Set U_n(F)=D_n U_n(S) D_n^*, F=phi∘S∘phi^{-1}. This is a semiclassical quantization of F: for fixed Weyl Fourier mode exp(2pi i (a·p+b·q)), conjugation D_n^* W_phys(a,b) D_n acquires multiplier exp(2pi i q_n[V((x+a)/q_n)-V(x/q_n)]). Midpoint Taylor expansion gives the multiplier of Op of the mode composed with phi up to bounded O(||a||^3/q_n^2), with exact midpoints. For fixed smooth symbol, summing via rapid Fourier decay gives operator norm O(q_n^-2) (quantizing the smooth coefficient of q using Fourier expansion); similarly for phi^-1. Exact Egorov for S and composing the three conjugations proves fixed-symbol Egorov for F with O_a(q_n^-2). Example S=[[1,2],[2,5]], V(q)=epsilon cos(2pi q), epsilon nonzero: first component of F is q+2(p-V'(q)), hence nonlinear. Classical hyperbolicity and mixing are inherited by smooth symplectic conjugacy. U_n(F) has exactly the same spectrum as U_n(S); all the laws above follow without approximation. This is a nontrivial nonlinear class but conjugacy spectral invariance itself is standard. It is a delineated class of quantizations, not an assertion that arbitrary quantizations of F share this spectrum, nor that an independent nonlinearly kicked map is conjugate to S.

## Primary literature and priority audit

- J. P. Keating, The cat maps: quantum mechanics and classical motion, Nonlinearity 4 (1991) 309–341, DOI 10.1088/0951-7715/4/2/006, official publisher search abstract and university record. Explicitly derives exact spectral statistics via periodic orbits, recognizes arithmetic dependence and non-RMT semiclassical limits. Abstract verified; primary full PDF unavailable via browser search tool. https://iopscience.iop.org/article/10.1088/0951-7715/4/2/006 ; https://research-information.bris.ac.uk/en/publications/the-cat-maps-quantum-mechanics-and-classical-motion/
- S. Zelditch, Index and dynamics of quantized contact transformations, Ann. Inst. Fourier 47 (1997) 305–363, especially p.315, full primary PDF inspected: explicitly states scalar quantum period, translated root grids, irregularity, degeneracies, and arithmetic pair-correlation problem, refers to Keating. https://www.numdam.org/item/10.5802/aif.1568.pdf
- S. Bhakta and I. E. Shparlinski, On quantum ergodicity for higher dimensional cat maps modulo prime powers, arXiv:2507.00325, full primary PDF inspected §§2–3, Lemma 3.1. Their scalar order-lifting formula is identified as classical; they study eigenfunction equidistribution and use irreducibility/split primes for reductions, not the explicit pair-comb formula. https://arxiv.org/pdf/2507.00325
- P. Kurlberg and Z. Rudnick, On quantum ergodicity for linear maps of the torus, arXiv:math/9910145, concerns order of cat matrices and quantum ergodicity, including a density-one lower bound. https://arxiv.org/abs/math/9910145
- P. Kurlberg, A. Ostafe, Z. Rudnick, I. E. Shparlinski, On Quantum Ergodicity for Higher Dimensional Cat Maps, arXiv:2411.05997, treats eigenfunction localization and order relevance, including known scars. https://arxiv.org/abs/2411.05997

This is a conservative scope and novelty assessment. The underlying arithmetic phenomenon and exact finite trace mechanism are not new. The inspected primary sources establish arithmetic nonuniversality, exact finite trace data and period/Fourier multiplicities. In particular Keating's phenomenon and much of the two-dimensional arithmetic input are prior results; the all-odd-prime, all-dimensional uniform Smith atom formulation and its inverse interpretation are the specific contribution here, without a claim of priority. See also A. M. F. Rivas, M. Saraceno and A. M. Ozorio de Almeida, *Quantization of multidimensional cat maps*, [arXiv:chao-dyn/9904042](https://arxiv.org/abs/chao-dyn/9904042), §4 equations (4.22)–(4.31), and §6. The mathematical derivation is self-contained and no unproved hypothesis on spectral statistics is inserted. The direct derivation, exact finite controls and the stated priority boundaries passed independent review.

## Independent finite replay and higher-order consequence

Directly enumerated every fixed vector of every clock 0<=m<T_n at p=7, S=[[1,2],[2,5]], n=1,2,3 using modular 2×2 matrix powers, without relying on Smith or the limit formula in counting. All fixed-kernel cardinalities agree with the theorem; S^T_n=I and exactly one clock in each examined complete residue system has the full q^2 kernel. For n=1,2,3 respectively T=3,21,147 and complete finite V_n(f) values are exactly 2368/2401 (~0.9862557268), 8947072/5764801 (~1.5520174938), 22558718912/13841287201 (~1.6298136571), approaching the exact rational limit 187432/114095. Non-D-divisible clock contributions are respectively .3331945023, .0364585005, .0051835572. This is an arithmetic verification, not a replacement for the full proof.

For g>=2 the same weak-empty/nonintegrable dichotomy occurs in every ordered distinct-label factorial mass of order k>=2: if d_j are multiplicities at the T_n possible positions, the zero-relative-gap mass is (1/N_n)sum_j(d_j)_k -> infinity. Here (d)_k=d(d-1)...(d-k+1). To prove, discard d_j<2k, which removes <=2k T_n=o(N_n) labels. On remaining positions (d_j)_k>=(d_j/2)^k. Hölder gives sum d_j^k >= (sum remaining d_j)^k/T_n^{k-1}. After division by N_n the lower bound is 2^{-k}(1-o(1))^k(N_n/T_n)^{k-1} -> infinity. In contrast, absence of any point in compact unfolded windows has probability tending to one, as previously proved. This higher-order assertion is a simple but sharp scope consequence of the short projective period.

Notation clarification: in the explicit W(a,b) representation a is shift and b is position multiplier; the physical Fourier frequency in (position,momentum) ordering is z=(b,a). Exact Egorov by S^T on z preserves the above argument. Counting directly via S versus S^T is equivalent; modular Smith exponents are unchanged under transposition.

## Inverse-spectral recovery and robustness

**Scope.** Same class and assumptions as the all-odd-prime Smith-comb theorem, not the literal fixed nonlinear kick. For the limiting clock pair atom function w(k) on Z, the multiset of relative p-adic Smith exponents d_i=s_i-s, and therefore rank 2g, can be recovered uniquely. We make no claim that absolute s or D can be separately reconstructed. The relative descriptors are invariants of the pair-comb limit; no spectral phase or one-eigenvalue multiplicity is required.

**Proof.** Write α_j=p^{-Σ_i(j-d_i)_+}, α_0=1, with min_i d_i=0. Set C_j=w(p^j) for j≥0 and C_{-1}=0. The established series w(k)=Σ_{l≥0}p^l(α_l−α_{l+1})1_{p^l|k} gives C_j=Σ_{l=0}^j p^l(α_l−α_{l+1}), since v_p(p^j)=j. Hence

α_{j+1}=α_j−p^{-j}(C_j−C_{j-1})=1−Σ_{l=0}^j p^{-l}(C_l−C_{l-1}).

Every α_j>0. For j≥0, (j+1-d_i)_+−(j-d_i)_+ is 1 exactly when d_i≤j and 0 otherwise. Thus the recovered ratios give the integer counts

r_j=log_p(α_j/α_{j+1})=#{i:d_i≤j}.

Put r_{-1}=0. The multiplicity of relative exponent j is precisely r_j−r_{j-1}, and eventual constant r_j=2g recovers rank. These are exact identities and no evaluation of primitive traces in the literal nonlinear model is involved. The eventual constant exists because all d_i are finite by hyperbolicity.

**Optional detection of p from the clock atom sequence.** Because some d_i=0, α_j strictly decreases for every j; all comb coefficients p^j(α_j−α_{j+1}) are strictly positive. Consequently w(k)>w(1) for a nonzero integer k iff p divides k. Thus p itself, if not supplied, is the smallest integer k≥2 with w(k)>w(1). This concerns the limiting clock-scale function w, not the unrescaled standard mean-spacing measure when g≥2. For g=1 the positive comb support also reveals the mean-spacing lattice spacing l=p^s/D, but this ratio alone need not reveal s and D separately. No priority beyond the inspected literature is asserted.

**Finite recovery robustness (optional).** If estimates of atom values have uniform absolute error E_n=O(n p^{-n}) as proved, then each reconstructed α_j differs from true α_j by at most 2E_n Σ_{l<j}p^{-l}=O(E_n). For a fixed j the recovered ratio converges, and rounding its base-p logarithm to the nearest integer recovers r_j for sufficiently large n. More generally α_j≥p^{-2gj}, so for fixed ε>0 and 0≤j≤(1/(2g)−ε)n, the relative error tends uniformly to zero. This adds an explicit stability of exact integer identification from asymptotic pair data, not identification of absolute p-adic depth.

The independently maintained [integer replay](../../computations/verification/replay_general_prime_tower_pair_comb.py) passes 759 complete modular clocks, including nonsimple mod-3 examples with unequal exponents and a four-dimensional block sum; both Python modes pass. This finite check is separate from the analytic theorem.


## Exact pair homometry and distinct higher correlations in split and inert prime towers

The result is a separate arithmetic class theorem, not a result on the literal nonlinear fixed kick.

### H1. Main theorem

Let p be odd. Let A_+ and A_- be two hyperbolic matrices in SL(2,Z), both congruent I mod p, and assume L_±=(A_±−I)/p invertible modulo p. Assume A_+ is diagonalizable over Z_p (e.g. arises as a power of split regular semisimple mod p matrix) and A_- belongs to the norm-one torus of an unramified quadratic Z_p algebra, embedded in Mat_2(Z_p) injectively mod p (e.g. a power of a matrix whose characteristic polynomial is irreducible mod p). Use exact finite Weyl quantizations U_± on H_n=ℓ²(Z/p^n Z), with q=N=p^n. If both matrices are I mod2, these are ordinary zero-boundary physical Weyl quantizations, not just abstract finite representations.

Both projective periods equal T=p^{n−1}, and for every n and every clock m one has exactly
|Tr U_+^m|²=|Tr U_-^m|²=p^{2 min(n,1+v_p(m))},
where v_p(0)=∞ (and the formula holds also for negative clocks by adjoints). Therefore their complete periodized full pair correlations are exactly the same, not merely asymptotically, at every finite n. Removing identical labels gives exact equality also for complete factorial pair correlations. Both have residue order D=1 and s_1=s_2=1, hence identical Smith and projective-period data.

Nevertheless their complete clock-scale higher correlation laws differ. Let d_n(j) count multiplicity at the eigenphase offset j/T after arbitrary common rotation; j∈Z/TZ. Up to separate global phase rotations, their normalized multiplicity profiles R_{n,±}(j)=(T/N)d_{n,±}(j) have finite explicit formulas and limit p-adic profiles
R_+(x)=(1−1/p)(1+v_p(x)),
R_-(x)=(1+1/p) 1_{v_p(x) even}, x∈Z_p\{0}.
With Haar probability measure dx on Z_p, for any r>=2 and fixed integer shifts h_0=0,h_1,...,h_{r−1}, the complete joint clock-scale higher atom has limit
lim_n (T^{r−1}/N^r) sum_{j mod T} prod_i d_{n,±}(j+h_i)
= integral_{Z_p} prod_i R_±(x+h_i) dx.
For the ordered distinct-label factorial atom, group equal shifts h with multiplicities m_h and replace each contribution (R_±(x+h))^{m_h} by p^{−m_h}(pR_±(x+h))_{m_h} (falling factorial). These are limits of the full all-label/factorial measures, with no omitted sectors. Vague convergence follows on R^{r−1}, because atoms are supported on Z^{r−1} and each compact set contains finitely many lattice sites.

At triple coincidence (h_1=h_2=0), the normalized ordered distinct-label factorial atom limits are exactly
A^F_{3,+}=1+1/p and A^F_{3,−}=1−1/p.
Thus pair equality (even at every finite n), common clock period, and relative and absolute Smith data are insufficient for recovering higher factorial correlations. The distinction is trace phase (split positive and inert alternating across p-adic depth, modulo one linear phase).

### H2. Exact finite conventions and pair equality

For odd q use W(a,b) psi(x)=e_q(b(x+2^{-1}a))psi(x+a), modular half. These q² operators are an orthogonal basis of End(H), since nonzero shift gives no diagonal entries and a nonzero phase modulation alone has trace zero by geometric sums; differences give orthogonality. Symplectic permutation of Weyl labels preserves cocycle and adjoints, thus gives a *-automorphism and an inner unitary unique up to phase. If using physical frequency ordering z=(b,a), apply S^T. Counts are unaffected by transposition. Physical Weyl uses ordinary half a/2 and differs by (-1)^{a b}; I mod2 ensures parity preservation and exact Egorov on all integer-frequency physical Weyl modes.

Trace of conjugation on End(H) equals the squared modulus of ordinary trace, and by exact Weyl permutation equals #ker(A^m−I mod p^n). The matrix lifting identity (p odd) proves for A=I+p L, L invertible mod p,
A^m−I = p^{1+v_p(m)} L Q_m
with Q_m invertible over Z_p. For m>0 coprime to p factor the binomial expression; for p-power use (I+X)^p−I=pX Q with Q=I mod p, induct, then coprime part. Thus both Smith exponents of A^m−I equal 1+v_p(m). Count of fixed Weyl vectors immediately gives trace magnitude formula. Also U^m scalar iff conjugation trivial iff A^m=I mod p^n. This proves period T exactly. DFT of |Tr U^m|² over one period is the complete pair atom count r_n(k)=sum_j d_j d_{j+k}, up to factor T/N². Thus pair measures equal at each n; excluding identical labels changes the k=0 atom only by T/N=1/p (and periodic copies at k∈T Z), identically both.

### H3. Split multiplicity profile

A_+ is conjugate over Z_p by element of SL(2,Z_p) to diag(u,u^−1); adjust basis determinant by scaling one eigenvector with a p-adic unit. If diagonalizable by construction, A_+−I=pL with invertible L implies v_p(u−1)=1. Mod p^n the quantum propagator is therefore, up to unitary conjugation and scalar, the permutation psi(x) -> psi(u x) (or inverse, same multiplicities), by the Weyl intertwiner uniqueness. Shell gcd(x,p^n)=p^{n−ell}, ell=1,...,n, has phi(p^ell) elements; the scaling permutation orbit length on that shell is p^{ell−1} by elementary scalar lifting. Exactly p−1 orbits on each shell, plus one fixed point x=0. Each cycle of length L contributes simple L-th roots as its spectrum. Hence, at j≠0 mod T,
d_{n,+}(j)=(p−1)(1+v_p(j)),
because admissible shells have n−ell<=v_p(j). At j=0, d_{n,+}(0)=(p−1)n+1. This is exact at every n.

### H4. Inert multiplicity and phase rigidity (self-contained)

Choose a norm-one element B of the unramified quadratic algebra, lifting a generator of its residue norm-one group. Its residue is not scalar (if p=3 it has order four). Via the given embedding, B is a matrix over Z_p with irreducible characteristic polynomial modulo p and determinant one. The rank-two module is regular: a nonzero residue vector gives a basis over F_{p²}, which lifts to a basis over the unramified algebra by Nakayama's lemma. The algebra R_n=(Z/p^n Z)[B] is free rank 2 and reduces to F_{p²}; independence follows since I,B independent mod p. Equivalently use the quotient by the monic degree-two polynomial. Its determinant is the quadratic algebra norm; identity follows from the usual conjugation/symmetric polynomial, or over an unramified quadratic splitting field and reduction. Let C_n be its norm-one unit group. At mod p, the kernel of norm F_{p²}^*→F_p^* has size p+1 and is cyclic. For each norm-one element mod p^ell, lifts to level ell+1 are multiplied by (1+p^ell z), z∈F_{p²}; norm changes by (1+p^ell Tr(z)), so exactly p lifts are norm-one because field trace is onto (p odd, trace(1)=2). Consequently |C_n|=(p+1)p^{n−1}, and kernel of reduction C_n→C_l has size p^{n−l}. The principal kernel C_n→C_1 is generated by A_− since it has order p^{n−1} by matrix lifting. C_n is cyclic: lift generator mod p and strip its p-primary part by an appropriate power (order p+1, possibly after changing generator), then combine with the cyclic principal kernel of coprime order. We only need cyclicity at the finite level, not a global metaplectic phase convention.

Choose a generator G of C_n, and normalize its exact finite Weyl unitary so U(G)^{|C_n|}=I. Its powers give a genuine unitary representation of the cyclic torus and exact Egorov; every exact quantization of A_− agrees up to scalar with the corresponding power. For beta∈C_n, define depth l by beta≡1 mod p^l but not p^{l+1}; l=n for identity, l=0 allowed. For beta≠1, dividing beta−1 by p^l gives invertible multiplication in R_n because its residue in F_{p²} is nonzero. Thus |Tr U(beta)|²=p^{2l}. The total squared magnitude over C_n is
p^{2n} + sum_{l=1}^{n−1}(p^{n−l}−p^{n−l−1})p^{2l} + (|C_n|−p^{n−1}) = p^n |C_n|.
By character orthogonality this divided by |C_n| equals sum_chi multiplicity(chi)^2. But sum_chi multiplicity(chi)=p^n. Since nonnegative integers, each multiplicity is 0 or 1. This multiplicity-free result is classical, see Kelmer Lemma 3.2.

The following phase rigidity argument is also a self-contained proof of the classical trace sign law (Kelmer Prop.3.3). If K_n⊂dual(C_n) is a subset of size p^n, and its Fourier character sums have magnitudes p^l at each depth l, then there is a single character chi_0 with
sum_chi in K_n chi(beta) = chi_0(beta) (-1)^{n-l}p^l
for each beta. At identity this is automatic. For n=1, complement in p+1 possible characters consists of just one char, and all character sums vanish at beta≠1; formula follows. For n≥2, complement has size p^{n−1}. At a generator beta of deepest subgroup C_n→C_{n−1} (order p), the occupied Fourier magnitude is p^{n−1}; the complement magnitude equals that by full character orthogonality. Equality in triangle inequality forces every missing character to have the same restriction to the deepest subgroup. Translate the character set by a single character so complement lies in annihilator of that subgroup. It identifies with a set in dual(C_{n−1}) of size p^{n−1}, with same Fourier magnitudes at every depth l<n−1: beta projects to nonidentity of depth l and original occupied sum is negative the complement sum. At quotient identity the size condition gives magnitude p^{n−1}. Thus induction applies to the complement in quotient, with phase character lifting back to C_n. For l<n−1, negate the quotient formula, producing factor (-1)^{n-l}; for l=n−1, the translated complement sum is p^{n−1}, so occupied sum is its negative, consistent with same formula (lifted character trivial on deepest subgroup); restore initial phase rotation. This proves full sign formula.

Restrict to A_− and rotate U(A_−) by chi_0(A_−)^−1. For nonzero clock m<T, depth l=1+v_p(m). Let h=n−l=n−1−v_p(m); normalized trace is (-1)^h p^{−h}. At m=0 normalized trace is 1. DFT inversion for the normalized multiplicity profile R=(T/N)d gives
R_{n,−}(j)=1+sum_{h=1}^{n−1}(-1)^h p^{−h} c_{p^h}(j),
where c_{p^h}(j)=p^h 1_{p^h|j}−p^{h−1}1_{p^{h−1}|j}. At nonzero j with v=v_p(j)<n−1, terms h<=v equal (-1)^h(1−1/p); h=v+1 equals (-1)^v /p; later vanish. For v even result is 1+1/p, for v odd result is 0. At j=0, sum terminates at n−1; if n odd result 1, if n even result 1/p. Thus the exact inert multiplicities are
d_{n,−}(j)=p+1 when j≠0 and v_p(j) even; =0 when j≠0 and v_p(j) odd; and d_{n,−}(0)=p for odd n, 1 for even n.
In particular d never exceeds p+1.

### H5. All-order limiting law and triple difference

For shifts h_i, fixing clock-grid differences h_i modulo T means the labels must lie at sites j+h_i, with j the first label's site, regardless of common phase rotation. The normalized full atom therefore equals the finite average (1/T)sum_j prod_i R_{n,±}(j+h_i). Group shifts equal as integers (equivalently mod T for large n); for factorial atoms requiring distinct labels within each group, the product of multiplicities is replaced by product of falling factorials, with same scaling and normalization. This proves the exact finite formulas.

Couple j to a Haar uniform p-adic variable X via j=X mod p^{n−1}. For almost every X, none of X+h_i equals 0; their valuations become fixed for large n, so R_{n,±} converge pointwise to stated profiles. Inert finite R bounded by 1+1/p. Split finite R bounded at every n by (1−1/p)(1+v_p(X+h_i))+1/p, even for j+h_i=0 modulo T. The tail v_p(X+h) has geometric law P(v>=k)=p^{−k} and all moments finite; products of finitely many such bounds are integrable by Hölder's inequality. Dominated convergence proves all orders, including factorial polynomials. In particular E R=1, E R²=1+1/p for both profiles. With b=1/p, split E R³=1+4b+b², since E[(1+v)^3]=(1−b) sum_{k>=1}k³ b^{k−1}=(1+4b+b²)/(1−b)^3. Inert R=(1+b) times the even-valuation indicator, with even valuation probability 1/(1+b); hence E R^k=(1+b)^{k−1}. The third factorial scaled zero atom is
E[R³−3bR²+2b²R].
It equals 1+b for split and 1−b for inert, strictly different by 2/p. In particular this is not conflating full cubic and distinct-label cubic, and exact pair equality survives the same diagonal subtraction.

### H6. Explicit actual matrices and verification at p=7

Take
B_+=[[1,2],[2,5]], B_-=[[1,2],[6,13]].
Both have determinant 1, are I mod2, and are hyperbolic (traces 6 and 14). Discriminants 32≡4 mod7 (distinct split roots) and 192≡3 mod7 (inert), respectively. B_+ mod7 has order 3; B_-^2=−I mod7 and order 4. Set
A_+=B_+³=[[29,70],[70,169]],
A_−=B_-⁴=[[2521,5432],[16296,35113]].
Then (A_+−I)/7=[[4,10],[10,24]] det −4, and (A_−−I)/7=[[360,776],[2328,5016]] det −768, both units mod7. The split diagonalization over Z_7 follows from lifting distinct simple roots by Hensel and their primitive eigenvectors via idempotents (the two roots differ by unit). The inert lies in the quadratic algebra of B_−. Therefore all hypotheses hold exactly. For every N=7^n, the complete pair statistics agree for these distinct hyperbolic maps; the full third factorial zero atoms tend to 8/7 and 6/7. No generic quantum map hypothesis is involved.

Exact arithmetic profile replay (not proof replacement): for n=1,...,5, generate both multiplicity profiles from the above formulas; all totals equal N, and direct sums of d(j)d(j+h) agree for every h=0,...,T−1. The ordered distinct-label cubic atoms (split/inert) are:
n=1 T=1: 30/49,30/49;
n=2 T=7: 348/343,288/343;
n=3 T=49: 2682/2401,2046/2401;
n=4 T=343: 19128/16807,14400/16807;
n=5 T=2401: 2742/2401,100830/117649.
The last pair is approximately 1.1420241566 and .8570408588, consistent with the strict limits.

### H7. Primary-literature audit and framing

Dubi Kelmer, On matrix elements for the quantized cat map modulo prime powers, Ann. Henri Poincaré (DOI 10.1007/s00023-008-0394-4), arXiv:0802.3237. Full PDF inspected §§3.1–3.2: Eq.(3.2) and Remark 3.1 already establish split scaling and Hecke-character multiplicity structure; Lemma 3.2 proves inert torus multiplicity-free; Proposition 3.3 proves the alternating character trace phase. https://arxiv.org/pdf/0802.3237. Hence neither phase-sign law nor character multiplicity is novelty claim. The present application takes principal cyclic subgroups of two explicit distinct hyperbolic maps having same absolute Smith data, derives exact pair-homometry and unequal complete higher factorial statistics, and expresses every fixed-shift complete higher limit via two explicit p-adic random profiles. Search for cat map spectral homometry and split/inert three-point correlations yielded no matching primary result, but this does not certify priority. Scientific message: even exact trace moduli on all times and exact two-point arithmetic law do not determine higher correlations; the missing phase can be an intrinsic distinct-torus invariant, not merely an artifact of synthetic spectral models. This is an obstruction/useful benchmark, not a proof for the user's literal fixed-kick map.

### H8. Stronger exact finite pair-homometry obstruction at distinct spectral sites

The cubic distinction is not restricted to coincident spectral sites. Let p>3 and choose pairwise distinct clock-grid sites with shifts (0,p,2p). For every n≥3, not just in the limit, the complete ordered-distinct-label cubic atom normalized by T²/N³ equals
C_+=(1+b)(1+5b)(1−b)²,
C_-=(1−b)(1+b)³,
b=1/p.
Difference C_+−C_-=2b(1−3b)(1−b²)>0. Since sites distinct modulo T, all three labels are automatically distinct; no diagonal factorial correction is involved.

Proof: with j uniform mod T (T divisible by p²), if p does not divide j all three valuations are zero. This branch has probability 1−b; profiles are (1−b) for split, (1+b) for inert. If j=p y, at most one of y,y+1,y+2 is divisible by p; at least two valuations of j,j+p,j+2p equal exactly 1, therefore the inert product vanishes. Split values in those positions are 2(1−b). On this second branch, probability no y+u divisible by p is 1−3b; each of the three exceptional possibilities has probability b, and the one larger-valuation factor has exact finite conditional mean 3−2b. To see the latter, the global mean normalized multiplicity R_{n,+} is 1 exactly; event v=0 has probability 1−b and value 1−b, event v=1 has probability b(1−b) and value 2(1−b). The remaining event j=0 mod p² has probability b²; its conditional mean is [1−(1+2b)(1−b)²]/b²=3−2b, independent of n. Thus
C_+=(1−b)^4+b[(1−3b)8(1−b)^3+3b (2(1−b))²(3−2b)]
=(1+b)(1+5b)(1−b)².
For inert C_-=(1−b)(1+b)^3 from the unit branch alone. Algebra gives the positive difference.

At p=7 in the explicit hyperbolic pair, C_+=3456/2401 and C_-=3072/2401, difference 384/2401; these are exact complete cubic atoms at shifts (0,7,14) for *every* n≥3, despite exact full pair equality at every n. Arithmetic profile replay at n=3,4,5,6 gave exactly these values. This is a stronger scientific obstruction than the coincident-label comparison, because it applies at three different phase sites and does not rely on factorial diagonal ambiguity.

Optional generalization (for n≥s): replace depth-one condition by A_±−I=p^s L_± for any fixed s>=1 with L_± invertible mod p (e.g. power both explicit maps to p^{s−1}). Then D=1 relative and absolute Smith data coincide, T=p^{n−s}, N=p^n, normalization a=p^-s. The normalized profiles at nonzero j remain exactly R_± as above; split j=0 gives 1+(n−s)(1−1/p), inert j=0 gives 1 if n−s even and 1/p if odd. This follows from scalar shell orbit count for split (all shells ell<=s fixed plus p^{s−1}(p−1) cycles on each higher shell), and restriction of the exact inert torus trace phase to the depth-s subgroup (depth of nonzero clock s+v_p(m), hence Fourier level h=n−s−v_p(m) and same normalized coefficient (-1)^h p^−h). Pair measures again equal exactly. Distinct-site cubic formulas remain exact for n≥s+2; triple coincidence factorial correction becomes −3a w(0)+2a², the same on both sides, so difference 2/p persists for all s. This makes an infinite family of explicit maps with the same genuine failure of recovering triple correlations from all-time squared trace data.

## Exact third-correlation sufficiency by bispectral inversion

**Scope.** A portable corollary closing the split/inert exact pair-homometry example. Bispectral inversion with nonvanishing Fourier coefficients is classical; no priority claim for the general inversion principle. The new application is to the exact arithmetic homometry class and its legitimate principal cyclic p-adic profiles. It does not establish nonvanishing traces or any canonical limit for the original nonlinear fixed kick.

### I1. Exact arithmetic spectra

Let \(\mu=\sum_{j=1}^{N}\delta_{\theta_j}\) be the labelled eigenphase measure (counting multiplicities) on \(\mathbb R/\mathbb Z\). Write \(p_m=\int e^{2\pi im\theta}\,d\mu(\theta)\) for all integers m. For an exact finite Weyl quantization of a symplectic linear toral automorphism at odd dimension, the Weyl operators give an orthogonal basis of matrix Hilbert--Schmidt space. Conjugation permutes this basis exactly, so the trace of conjugation gives \(|p_m|^2=\#\ker(A^m-I)\) at the finite modular label space; in particular at least the zero label is fixed. Hence \(p_m\ne0\) for every integer m, with no need for the split or inert assumptions.

Define the full oriented third difference measure on the square torus
\[
 C_3=\sum_{a,b,c}\delta_{(\theta_b-\theta_a,\theta_c-\theta_a)}.
\]
Its Fourier coefficient with characters indexed by \(u,v\in\mathbb Z\) is precisely
\[
 \widehat C_3(u,v)=p_u p_v p_{-u-v}.
\]
Indeed each of the three finite label sums factors. Taking \(v=0\) gives \(N|p_u|^2\). Suppose two spectra with the same N (one with all traces nonzero) give identical such third difference measure. Then both have identical nonzero trace moduli. Let \(r_m=p'_m/p_m\), so \(|r_m|=1\), \(r_{-m}=\overline{r_m}\) and \(r_0=1\). Equality of the bispectrum gives \(r_u r_v r_{-u-v}=1\) and therefore \(r_{u+v}=r_u r_v\) for all integers. Thus \(r_m=r_1^m=e^{2\pi im\alpha}\) for some \(\alpha\in\mathbb R/\mathbb Z\). Uniqueness of Fourier coefficients of finite measures on a compact circle yields \(\mu'=(\theta\mapsto\theta+\alpha)_*\mu\). This uniqueness follows directly by density of trigonometric polynomials among continuous functions.

The same conclusion follows if the two spectra have equal **third factorial difference measure**, formed only from triples of pairwise distinct label indices. For \(N\ge3\), its first marginal is exactly \((N-2)\) times the second factorial difference measure: each ordered distinct pair a,b permits exactly \(N-2\) labels c. Hence the second factorial measure is recovered. Restore to the third factorial measure the disjoint cases \(a=b\ne c,\ a=c\ne b,\ b=c\ne a\), which are the second factorial measure embedded into the two axes and the diagonal, and the \(N\) all-equal-label terms at the origin. This recovers the full third difference measure, with no generic simplicity assumption or geometric diagonal approximation. For \(N=1\) all spectra are trivially equal up to rotation; for \(N=2\) one needs the second factorial measure since the third factorial measure is identically zero. For the odd-prime-power arithmetic maps of the companion theorem N is always at least three.

Thus for the exact arithmetic class third factorial correlation determines the whole finite phase multiset up to rotation, whereas second factorial correlation is insufficient: the explicit split/inert example at \(N=7^n\), \(n\ge2\) (indeed already \(n=2\) by its finite cubic atom), has equal complete second difference measures but unequal third factorial measures. The distinction and the inversion are statements about phase spectra, not recovery of the classical matrix itself.

### I2. Limiting principal cyclic p-adic profiles

Let \(R,R'\in L^3(\mathbb Z_p)\) be nonnegative normalized densities, each of Haar mean one. Suppose \(\widehat R(\chi)\ne0\) for every continuous character \(\chi\) of the compact additive group \(\mathbb Z_p\); in particular this holds for both principal split/inert profiles below. Define the full two-shift third limit
\[
 T_R(h,k)=\int_{\mathbb Z_p}R(x)R(x+h)R(x+k)\,dx.
\]
These integrals are finite and continuous in \((h,k)\). For example translations are strongly continuous in \(L^3\) (approximate by continuous, or locally constant, functions and use invariance of Haar), and Hölder bounds the difference of products by the translated \(L^3\) differences times fixed \(L^3\) norms. Thus equality of \(T_R\) on a dense set of integer shifts suffices for equality over the entire p-adic square.

Fubini and character multiplication on the compact group give the Fourier coefficient with characters \(\chi,\psi\) in the two shift variables as
\[
 \widehat T_R(\chi,\psi)=\widehat R(\chi)\widehat R(\psi)\widehat R(-\chi-\psi).
\]
Here one may take positive-character Fourier integrals throughout, writing the character group additively. Fubini is justified by nonnegative integrability of the full product over three independent Haar variables, since translations to \(x+h,x+k\) preserve Haar. Taking \(\psi=0\) recovers \(|\widehat R(\chi)|^2\). Hence if \(T_R=T_{R'}\), the quotient characters \(r(\chi)=\widehat R'(\chi)/\widehat R(\chi)\) have modulus one and satisfy \(r(\chi+\psi)=r(\chi)r(\psi)\), as in the finite phase proof. The dual character group of \(\mathbb Z_p\) is \(\mathbb Z[1/p]/\mathbb Z\): at order \(p^\ell\) its generator is \(\chi_\ell(x)=e^{2\pi i (x\bmod p^\ell)/p^\ell}\), with \(p\chi_{\ell+1}=\chi_\ell\). Since \(r(\chi_\ell)\) is a \(p^\ell\)-th root of unity, write it as \(e^{2\pi ia_\ell/p^\ell}\). Multiplicativity gives \(a_{\ell+1}\equiv a_\ell\bmod p^\ell\), hence a coherent \(a\in\mathbb Z_p\). Then \(r(\chi)=\chi(a)\) for every character. Fourier uniqueness yields \(R'(x)=R(x-a)\) almost everywhere (Fourier uniqueness can also be seen via the locally constant functions on the finite quotients, dense in continuous functions and determining finite measures).

In the exact homometry theorem's p-adic profiles
\[
 R_+(x)=(1-1/p)(1+v_p(x)),\qquad
 R_-(x)=(1+1/p)1_{\{v_p(x)\ {\rm even}\}},
\]
the Fourier coefficients at every character of order \(p^\ell\), \(\ell\ge1\), are \(p^{-\ell}\) and \((-1)^\ell p^{-\ell}\), respectively. This follows directly from the finite normalized trace coefficients in that theorem at the clock of order \(p^\ell\): for a Haar variable \(X\), its residue modulo \(p^{n-1}\) gives the exact finite character integral, which converges by the \(L^1\) dominated bounds already proved. Both means are one and all coefficients are nonzero. Moreover \(R_+\) is positive almost everywhere and \(R_-\) has a zero set of positive Haar measure, so no p-adic translation identifies them despite the identical full pair laws.

Finally the limiting factorial third atoms of that theorem at distinct integer shifts \(0,h,k\) agree with \(T_R(h,k)\), since different clock sites already use distinct labels. The subset of such integer pairs \(h,k\) with \(h\ne0,k\ne0,h\ne k\) is dense in \(\mathbb Z_p^2\) (each removed equality relation has empty interior, and each nonempty open product contains infinitely many integer lifts). Hence equality even just of these noncoincident factorial third-shift data determines the full limiting third profile by continuity, and then determines the normalized density up to translation by the preceding argument. All other fixed-order factorial correlations are consequently determined by that density via the already established falling-factorial integral formula for the principal cyclic profiles, with the common p normalization. This is a legitimate p-adic limit inversion, not a statement of uniform reconstruction rates from approximate finite spectral moments.

### I3. Attribution and boundary

The general bispectral completeness principle for nonvanishing Fourier data is classical, e.g. Ramakrishna Kakarala, *The bispectrum as a source of phase-sensitive invariants for Fourier descriptors: a group-theoretic approach*, arXiv:0902.0196, https://arxiv.org/abs/0902.0196 (compact-group completeness mechanism). The elementary Abelian proof above is included for self-containment and for atomic spectra. The contribution here is explicitly a corollary for the arithmetic spectral class via its exact Weyl fixed-vector identity and the factorial/p-adic normalizations, alongside the paired split/inert necessity example. It is not a claim of a new general bispectral inversion theorem or a solution to the native nonlinear BGS statistic.
