# Actual all-order complete mesoscopic balanced-partner resummation by a Beta–Schur identity: superlinear signed positive sector

**Literal and precise scope.** Main fa83288b; original N=41^n, τ=10^-80, true W6 distinct-primitive ordered pairs and canonical weight w. Uses the independently geometry-audited return-free mesochart packing and complete proper cell physical cut recovery in c3cdd88afb282619199bcae168e7884b3be5af91c41d5ad671ac0b9959c64929. We retain ALL proper kept cell labels, all lower no-common-directed-edge cyclic orders, and all durations with a fixed fractional minimum described below; k grows slowly beyond every fixed bound. Exact finite duration entropy and the complete long-cycle class-function sum have a new convergent analytic resummation on a small effective duration variable. It gives a genuine direct selected positive contribution of superlinear canonical size, with a precise exponential-in-chart-effective-dimension rate. The negative signed complement necessary for a bounded full pair target is not evaluated. This is not a summation over generic unrelated primitive pairs nor full BGS. We deliberately avoid the unjustified extension of a local power series to the physical t>1 argument.

## 1. Complete cycle class sum: exact Beta–Schur resummation (general finite algebra)

Let Z_ℓ, ℓ≥1, be any real proper-cycle weights with Z_1=0, not assumed positive. Fix σ=(1 … k), and define

    S_k(Z)=Σ_(π a full k-cycle) ∏_(γ cycle of σ^-1π) Z_(|γ|), (1)

which restricts automatically to no common directed edge because the weight of an agreeing edge is Z_1=0. For k=1,2 S_k=0 (unique k-cycle equals σ). These are the exact cycle products of the independent cell connector integrals in the actual chart. Write Schur symmetric functions on the formal power specialization p_ℓ=Z_ℓ. Frobenius expansion p_λ=Σ_ν χ_ν(λ) s_ν and the group character convolution with the class of k-cycles give

    S_k/(k−1)! = Σ_(r=0)^(k−1) s_(k-r,1^r)(Z) / binom(k−1,r). (2)

Indeed averaging χ_ν(σ^-1π) over the class gives χ_ν(σ^-1) χ_ν(k)/dimν by the scalar central class sum in each irreducible representation. At a full cycle only the hooks ν=(k−r,1^r) have nonzero character, equal to (−1)^r by the one-rim-hook character identity. The two character signs multiply to one and hook dimension is binom(k−1,r). These are classical identities; only their combined specialization in the following physical resummation is used.

Define a_k=S_k/[k(k−1)!], H(z)=exp(Σ_(ℓ≥1)Z_ℓ z^ℓ/ℓ), E(z)=1/H(−z). The elementary reciprocal binomial beta integral

    1/[k binom(k−1,r)] = ∫_0^1 u^r(1−u)^(k−1−r)du

and hook generating kernel Σ_{i≥1,j≥0}s_(i,1^j) x^(i−1)y^j=(H(x)E(y)−1)/(x+y) (the same hook identity used in TRACE2423) give the exact formal power-series equality

    G(z):=Σ_(k≥1) a_k z^k = ∫_0^1 [H(z(1−u))/H(−zu) −1]du. (3)

Every coefficient equality is finite before analytic continuation. If H is analytic and nonzero on a fixed disk, both sides agree convergently on a smaller fixed disk; below we prove the needed actual chart determinant control there. This is a true class-function sum over lower full-cycle partners, not a sum over arbitrary relative permutations nor a replacement by separate signs.

## 2. Analytic small-disk complete actual connector loop moment theorem

Use precisely the mesoscopic P_c, trimmed fine interval cells and actual normalized connector F_(N,c) of c3cdd88a §3, with R=log log(N+10) (slow growth choice), effective D_c=N q(c) Δ²∼R², max block norm ρ_c=O(R^-a)→0. All proper cycle weights Z_(ℓ,c) are real by ordered transpose symmetry (no assumption they have same sign). Let C=F*F, D_eff=Tr C=D_c+o(D_c). The previous proof gives ||F||≤1+o(1), Tr C^p=D_c+o(D_c) for every fixed p≥1, and pinched Gram defect ||Δ_des||_2=o(√D_c), trace zero exactly (Δ_des=pinched diagonal Gram − unpinched diagonal Gram on two vertex spaces). All uniform c. Use the actual finite block nonbacktracking/Sylvester identity (TRACE1490) and its trace-class extension at fixed N through finite-rank cell compression (TRACE1495): it gives

    log H_c(z) = −log det(I−s B_NB),    z=s²,                 (4)

as analytic germ, since Tr B_NB^(2ℓ)=2 Z_(ℓ,c) and odd traces vanish. Choose a sufficiently small fixed r>0 so all vertex matrices I−s\mathcal A+s²\mathcal D+E(s), including both pinched/unpinched and their linear interpolation, lie within 1/2 in operator norm of identity on |s|≤r. The actual uniformly bounded ||F|| and ρ suffice by TRACE1490 cell-count-free remainder estimates. Higher edge terms have total trace norm O(D_c ρ) on this disk and hence give O(D_cρ) vertex log error by the convergent trace-log or derivative interpolation estimate; no dimension factor from the many directed edges. The edge determinant log is −D_eff s²+O(D_cρ²), again by exact even powers of the immediate backtrack. To replace the vertex pinching by unpinched Gram, use linear interpolation M_v with derivative s²Δ_des. Its inverse differs from I in HS O(√D_c): M_v−I is HS O(√D_c) because A, Gram and pinching HS have this bound, inverse norm≤2. Since Tr Δ_des=0,

    |Tr(M_v^-1 s²Δ_des)| = |Tr[(M_v^-1−I)s²Δ_des]| = o(D_c)

uniform v in [0,1] and |s|≤r, by HS Cauchy. Integrating gives o(D_c) determinant-log error even without trace-norm closeness of the two pinched Gram operators. The unpinched vertex determinant in singular-value pairs of F is det(I+z C+z² C²) exactly. Combining with edge and high-term corrections, on |z|≤r²,

    log H_c(z)=D_eff z − log det(I+z C+z² C²) + o(D_c).      (5)

All logs analytic with branch vanishing at zero; existence/identity can be justified at finite rank then passed uniformly on this disk using the displayed trace-class comparison, as in TRACE1495. This retains the true nonlinear chart F, not a presumed global unitary Fourier operator. By fixed-power trace moments and uniform bound Tr C^p≤D_eff ||C||^(p−1), the convergent determinant-log coefficient series on a smaller fixed disk gives

    D_c^-1 log H_c(z) → h(z):=z−log(1+z+z²)                  (6)

uniform |z|≤r0>0 and all c. In particular |log H_c(z)|≤C D_c uniformly, and H_c analytic/nonvanishing there. The exact G_c of (3) then analytic on this disk with |G_c(z)|≤C exp(C D_c). No uniform radius near z=1 or continuation to z>1 is used.

For small real z>0, the integral in (3) has positive real integrand before subtracting 1 since H_c real positive on real disk (log with real coefficients). Uniform (6) gives its exponent divided by D_c as

    g(z,u)=h(z(1−u))−h(−zu)
          =z+log(1−zu+z²u²)−log(1+z(1−u)+z²(1−u)²).        (7)

For 0<z≤r0 sufficiently small, g increases strictly in u: ∂_u g=z[f(z(1−u))−f(−zu)], f(a)=(1+2a)/(1+a+a²), and f'(a)=(1−2a−2a²)/(1+a+a²)^2>0 on that compact real interval. Its maximum at u=1 is g(z,1)=z+log(1−z+z²)>0 (since e^−z≤1−z+z²/2). This maximum also increases strictly with z because derivative (z+z²)/(1−z+z²)>0. It follows by elementary fixed-compact integral Laplace bounds that uniformly for any fixed positive z interval within disk,

    D_c^-1 log G_c(z) → g(z,1)>0                             (8)

as N large, G_c(z)>0 eventually. Indeed upper bound max exponent+o(1); for lower bound integrate over any small fixed neighborhood of u=1, then shrink neighborhood after limit. Subtracting 1 irrelevant at the positive exponential rate. This uses REAL positive complete-exponent resummation to evaluate a sum of signed cycle weights, not a positive-phase selection.

## 3. Exact physical duration weighting inside convergence disk and error control

Fix a small ε>0 so z(t)=ε t for t∈[5/4,7/4] satisfies 0<z(t)≤r0/2. For every integer physical clock m in this canonical band and k with 3≤k≤K_N=floor(A R²) for fixed sufficiently large A, take ALL positive duration compositions

    Σ_i d_i=m, d_i≥ceil((1−ε)m/k).                            (9)

Here d_i≫√N uniformly. The residual s_(m,k)=m−k ceil((1−ε)m/k) equals εm+O(k) and is nonnegative. The exact number of allowed duration lists is binom(s_(m,k)+k−1,k−1). All such lists satisfy original source minimum ceil(N^{2/3}/4) for large N, and remain invariant under cyclic relabeling. The return-free physical cut recovery proof c3cdd88a §2 used d_*≫J0=√N and union no-return times T=O(logR), not fixed k. With K_N∼R² and actual d_i≥cN/K_N both bounds even stronger; any 5J0 subrun still intersects only boundedly many source blocks; source goodness excludes false alignments. Thus exactly the same once-counted family construction works uniformly over these growing k. Intrinsic number of long runs identifies k, and chart return-free union excludes any duplicate cuts across charts. Source uniqueness, primitivity, distinctness and k cyclic labeling factor unchanged. All color labels allowed subject to original proper predecessor/successor rule.

The exact corrected connector transfer and local product-area integration of c3cdd88a then give the actual selected signed chart subtotal with this duration restriction:

    W_(N,c)^corr = Σ_m w(t)t² Σ_(k=3)^K [S_(k,c)/(k N^k)] binom(s_(m,k)+k−1,k−1) + negligible
                  = (1/N)Σ_m w(t)t² Σ_(k=3)^K a_(k,c) ∏_(j=1)^(k−1) (s_(m,k)+j)/N + negligible. (10)

The first equality includes exactly m²/k rooted rotations, N^-2 canonical normalization and N^-k actual connector rescaling, not a per-clock coefficient divided later by an extra N. The second uses a_k definition and exact factorial cancellation; this is why the Beta identity applies directly. Since z=εm/N is bounded positively away from zero and s=εm+O(k),

    ∏_(j=1)^(k−1) (s+j)/N = z^(k−1) [1+O(K²/N)]            (11)

uniform m,k. By Cauchy of actual G_c on r0, |a_(k,c)|≤C e^{C D_c} r0^-k. Thus the ABSOLUTE cost of the replacement (11) in (10), after all clocks, is O((K²/N)e^{C D_c})=N^-1+o(1), and the signed generating tail k>K at z≤r0/2 is O(e^{C D_c}2^-K), exponentially small in D_c when A large (all D_c≍R²), since R grows only loglog N. The resulting exact asymptotic is

    W_(N,c)^corr = (1/N) Σ_m w(t)t² G_c(ε t)/(ε t) + O(e^-c D_c)+N^-1+o(1). (12)

To justify the physical negligible in (10) uniformly growing k and all charts: number of duration/upper-lower/color choices per k (crude entropy) at most exp(O(K log N + K log K)), K=O((log log N)²), so exp(o(√N)); graph/root factors polynomial. Original balanced full-source transfer error exp(−c√N+Ck) times polynomial/Hölder costs exp(O(K log N)) remains exponentially negligible. The product-area absolute mass over all proper cell labels is ≤C^k Δ^{2k} since those boxes are disjoint within each chart root-coordinate tuple, without summing a separate exponential color factor. Duration count ≤m^{k−1}/(k−1)!, number lower cycles ≤(k−1)!, rooted m²/N² bounded, clock count O(N); hence total absolute corrected canonical contribution per chart ≤Σ_(k≤K) (C R²)^k=exp(O(K log R))=N^o(1), up to the summed negligible transfer error. The same positive-envelope argument transfers to literal W6 on this selected common-source family: actual principal phase compatible, relative modulus O(m/N²)=O(1/N), first-Planck phase jet difference O(kΔ^γ + m e^-c d_*) by two-ended same-source tracking; multiply 1/N. Uniform k ≤K gives relative O(N^-1+o(1)), so actual corrected-to-W6 error per chart N^-1+o(1). Sum over the at most CN charts remains N^o(1), and the much stronger lower bound below dominates it. These are explicit positive budget bounds on a specific sparse partner family, not a change of arbitrary exponentially many unweighted phases.

## 4. Explicit genuine positive all-order exponential rate

By (7)–(8), on the canonical physical interval the positive exponent maximum is at u=1, t=7/4. The weight w vanishes at the endpoint but is positive arbitrarily close from inside. Uniform convergence and standard upper/lower sums over a fixed small t interval in the interior give from (12)

    D_c^-1 log W_(N,c)^W6 → f_ε := (7ε/4)+log[1−7ε/4+(7ε/4)²] >0, (13)

uniform all selected c, and W_(N,c)^W6>0 eventually. Indeed upper bound uses maximum over compact t and w bounded; lower bound choose fixed t near endpoint with w bounded below, and sum over O(N) clocks (division by N leaves constant). Then send interval endpoint to 7/4. The tiny tail/transfer corrections in (12) do not affect the positive exponential rate. This rate evaluates the **whole signed all-order duration-restricted complete chart partner class**, including all k up to A R², not a positive submask or a low-order term dominance assumption. It shows the signs can be resummed coherently at fixed physical τ once the complete local color integrals are recovered physically.

Sum over the disjoint return-free chart union of c3cdd88a (no double count even across k and charts, due exact intrinsic long-run/cut recovery). Since chart count ≥c N/R^C and D_c≥c R², the aggregate genuine original direct primitive-distinct selected signed canonical contribution is strictly positive and at least

                    c N exp(c' R²)/R^C,                      (14)

which is SUPERLINEAR in N as R→∞. All coefficients are literal physical W6, relative action of common source pieces canceled exactly; no random phase weights inserted. This is a new explicit positive signed compensation requirement beyond the previous fixed hard-box negative order-N sectors. If the full canonical variance has the desired bounded BGS limit, the true unexplained distinct-primitive complement MUST cancel (14) with an equally large negative contribution, despite all terms belonging to the original same-clock Heisenberg band. Although (13) provides a clean analytic resummation of one physically once-counted complete class, it does not locate or bound that negative complement, cannot be continued to the unrestricted free-duration z=t>1 by this small-disk theorem, and does not show the chart family exhausts generic unmatched pairs. No assertion of full J₂ or Sine₂ closure.
