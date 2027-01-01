# Sharp complex positive-effect factor norm and signed heterogeneous coefficient envelope

**Scope and provenance.** General deterministic finite matrix extension of Theorem 12.1 and Corollary 12.2 of the exact publication snapshot BGS-publications 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, article 11a (historical directory papers/17p-arithmetic-fractal-uncertainty/paper.pdf), printed pp.32–34, PDF SHA256 8e854d2bbb558cd0f7ba8cee11f6831bdc0a182616663a936a3ad6651838c3ea, Git blob 48e8228dbc734e1044bcec564c9241f883d69449. The article already proves the occurrence-pattern Bernoulli **cost envelope**, the bound sqrt(1+ε) on the complement, leading coefficient sharpness, and heterogeneous Chernoff cost. We retain those results, strengthen the factor estimate to an exact optimal complex norm, and use actual signed generating-coefficient cancellation. No assertion that arbitrary W6 histories have this positive-effect factorization, and no implication for the full unmatched signed sum unless that dictionary and a sufficient coefficient budget are proved.

## 1. Exact universal norm (complex strength)

Let A be unitary on a finite physical space, P an orthogonal projection, C a positive contraction, E=C A P, and ||E||≤ε≤1. For complex w define
    G_w(t,a)=λmax([[1−2 Re(w) a+|w|²t², |w|√(t²−a²)],
                  [|w|√(t²−a²), 1]]),
    U_w(ε)²=max_{0≤t≤ε, t²≤a≤t} G_w(t,a).                         (1)
Then ||A−wE||≤U_w(ε). The supremum over all finite A,C,P with ||E||≤ε is EXACTLY U_w(ε), already attained on a two-dimensional space.

Proof. Left multiply by A*, put B=A*CA (positive contraction). Decompose a unit input f=x+y into P and perpendicular, lengths u,v. If x≠0, set e=x/u, t=||Be||, a=<e,Be>. Positivity, B²≤B and Cauchy give t²≤a≤t≤ε. Also ||(I−P)Be||²≤t²−a², since Pe=e. Expand
    ||(I−wBP)f||²
    = (1−2 Re(w)a+|w|²t²)u²+v²−2 Re⟨w Bx,y⟩
    ≤ (1−2 Re(w)a+|w|²t²)u²+v²+2|w|√(t²−a²)uv.
The Rayleigh bound gives (1); x=0 has norm one. Conversely for every 0<t≤ε and a∈[t²,t], write b=√(t²−a²). A positive contraction matrix B=[[a,b],[b,c]] exists: choose c anywhere in [b²/a, 1−b²/(1−a)], which is nonempty since b²≤a(1−a) by t²≤a. Endpoint a=0,1 use diagonal choices. Take P first coordinate, A=I and C=B; the squared norm equals G_w(t,a) (offdiagonal phase removable by a diagonal unitary), with ||BP||=t. Compactness gives exact maximum. No dimension dependence or assumed sign relation between different factors enters.

If Re w≥0, the first diagonal and the offdiagonal magnitude are both nonincreasing in a≥0, so maximal at a=t². Consequently
    U_w(ε)²=max_{0≤t≤ε} [1+ (|w|²−2 Re w)t²/2
                + 1/2 sqrt((|w|²−2 Re w)²t⁴+4 |w|²t²(1−t²))].   (2)
In particular the exact sharp miss norm at w=1 is
    U_1(ε)²=1−s²/2+(s/2)√(4−3s²), s=min(ε,1/√3).                (3)
Indeed derivative with respect to t vanishes inside (0,1) only at t=1/√3 (solve (2−3t²)=t√(4−3t²)); sign positive before, negative afterwards. At saturation U_1=2/√3. For small ε, U_1=1+ε/2−3ε²/8+O(ε³). The publication's sqrt(1+ε) and leading coefficient sharp example follow, but the exact universal larger-ε curve is additional.

## 2. Actual signed coefficient, not positive independent-path replacement

Let A_1...A_m be any cyclic product of dimension D physical unitaries; some dates j have chosen exact two-way decomposition E_j+(A_j−E_j), each qualifying E_j=C_j A_j P_j as above. Sum any internal event labels before forming E_j. For occurrence S the exact signed trace term c_S uses E_j on S and A_j−E_j otherwise; intermediate data, phases, unmarked factors remain unchanged. As in 11a, for nonnegative u_j≥||A_j−E_j||, ε_j≥||E_j||,
    Σ_{S∈A}|c_S|≤D ∏(u_j+ε_j) P_cost(A),
where P_cost is an auxiliary product Bernoulli with p_j=ε_j/(u_j+ε_j). This is only an absolute cost inequality; no probability law for actual paths.

Now use instead the COMPLETE signed generating polynomial
    T(z)=Tr∏_j[(A_j−E_j)+z^{k_j} E_j]=Σ_S c_S z^{Σ_{j∈S}k_j}
for positive integer occurrence costs k_j. Unmarked factors fixed in product. For any r>0 and any integer k≥0,
    |Σ_{S:Σ k_j=k} c_S|
       ≤ D r^{−k} ∏_j V(r^{k_j},ε_j),                           (4)
    V(R,ε)=max_{|z|=R} U_{1−z}(ε).
This is ordinary Cauchy coefficient extraction, submultiplicativity and (1), with no triangle inequality over the individual signed occurrence terms. It applies as well to several separate indeterminates on a product torus by multivariate Cauchy, and to signed swap trace Tr(S T) for a fixed unitary S (dimension D of actual trace space). Dates with generic decompositions can simply use the triangle estimate for the actual factor and arbitrary Cauchy radii. Arbitrary families of overlapping terms not expressible as a coefficient or controlled coefficient combination of this one exact polynomial do not qualify.

For 0<R≤1, Re(1−z)≥0 and |1−z|²−2 Re(1−z)=R²−1 independent of argument. In (2), only offdiagonal factor varies, with its maximum at z=−R (w=1+R). Thus
    V(R,ε)²=max_{0≤t≤ε} [
      1+(R²−1)t²/2
       +1/2 √((R²−1)²t⁴+4(1+R)²t²(1−t²))].                  (5)
For each fixed R∈(0,1], as ε↓0 this equals 1+(1+R) ε+O_R(ε²) after squaring, i.e.
    V(R,ε)=1+ (1+R)ε/2 +O_R(ε²).
The absolute envelope with sharp miss factor would give u_1(ε)+Rε=1+(1/2+R)ε+O(ε²), so the genuine signed bound saves Rε/2 at first order in the local prefactor. At any fixed R∈(0,1], if max ε_j→0, equal k_j=1, and Σ ε_j→∞, the product bound (4) improves the corresponding absolute product estimate (with same r=R) by exp(−(R/2+o(1))Σ ε_j), with or without a global swap trace. Even when Σ ε_j stays bounded, exact factor (5) is available. For radii R>1 use the exact finite optimization (1) without incorrectly maximizing at a=t² for Re(1−z)<0; no exponential high-hit improvement is claimed automatically. The bound is for signed total coefficients, not absolute sum of coefficients sharing a degree or arbitrary physical label patterns after partial sums.

## 3. Native scope, previously registered neighboring result

Main fa83288b, TRACE2022 / native_reversible_memory_sparse_failure_locations.md gives genuine low-cost failure location deletion in its local expansion. The exact publication also describes a rectangular or anti-Wick positive aperture local event; the new bound is only applicable if the actual chronological kernel has each factor E_j=C_j A_j P_j with a *single* positive output effect C_j and orthogonal input projection P_j, after the correct internal coherent sums, not if multiple interfering rectangles are replaced by fictitious positive probabilities. It can sharpen power coefficient budgets for an exact marked pulse family and its complements. It does not produce small ε_j on the actual coherent complement, evaluate the full signed trace, or establish that a small-r contour optimizes the native residual. The improvement is a constrained signed algebraic estimate rather than a new stochastic model.

## 4. All fixed Cauchy radii: exact leading signed gain

Independent signed-cycle audit proves a further extension of (5). For every fixed R>0 (including R>1),
    V(R,ε)=1 + (1/2) max(R+1, 2R−2) ε + O_R(ε²).                    (6)
The expansion is uniform on the fixed circle |z|=R. In (1) write a=t u, u∈[t,1]. For bounded w the squared norm equals 1+t f_w(u)+O_R(t²) uniformly, where
    f_w(u)=−Re(w)u+√(|w|²−Im(w)² u²).
The O_R(t²) follows directly from the Lipschitz bound on the largest eigenvalue for the O(t²) diagonal perturbation; permitting u=0 in the leading optimization costs O_R(t²) by taking u=t. If Re(w)≥0, maximum is |w| at u=0. If Re(w)<0 put B=|Re w| and I=|Im w|. Differentiating gives a maximum 2B at u=1 when B≥I (including I=0); when B<I the critical u=B/I gives |w|²/I. These formulas are continuous at the seams. For |z|=R and w=1−z, Re w≥0 yields ≤1+R, attained at z=−R. For Re w<0 the branch B≥I yields ≤2(R−1), attained at z=R if R>1. On the intermediate branch put x=cos arg z∈[1/R,x0], where x0 is the unique equality B=I; the value is
    (1+R²−2Rx)/(R√(1−x²)).
Its derivative has sign ((R²+1)x−2R), so its maximum is at an endpoint, bounded by max(R+1,2R−2). This proves the leading global maximum; t=ε and an attaining u (adjusted minimally to u≥t) give the lower asymptotic. Taking the square root yields (6).

In contrast absolute occurrence-cost generating prefactor uses U_1(ε)+Rε=1+(1/2+R)ε+O(ε²). Therefore the first-order signed gain equals min(R/2,3/2) ε at every fixed R>0, not just small-radius probes. At any fixed R, if max ε_j→0 and Σ ε_j→∞, the signed bound improves the corresponding absolute factor at the same R by exp(−(min(R/2,3/2)+o(1))Σ ε_j). No uniformity for R growing with N is asserted; in particular a rare-hit Chernoff optimizer that diverges in N still requires the exact two-variable (1) and a separate uniform estimate.
