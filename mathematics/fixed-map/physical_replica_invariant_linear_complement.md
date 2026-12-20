# Physical projection of the native linear-marker complement onto full replica invariants

Registered scope: **BGS-TRACE-964**.

Scope: ORIGINAL odd-N U=K_N M_N at literal τ=10^-80, original zero boundary, m/N in [5/4,7/4], original squared tent. The physical marked complement is linearized before projecting, using the proved TRACE-959 bound for the full tracked trace. An exact orthogonal projection of that SAME linear complement contributes N-m at each clock, i.e. canonical −4/3. No bound on the complementary noninvariant trace is proved, and the projected BOOLEAN intersections are not evaluated. This is not a change of coupling or an average of the original statistic.

## 1. Fixed finite spaces, signs, tracking, and the linear marker

At fixed N let H=C^N, F1=ell²(phase mesh), dim F1=N², and B1:H→F1 be the exact Gaussian analysis isometry of TRACE-959, B1*B1=I. Set A=B1 U B1*. Let A_g keep exactly the one-shore links with actual physical tracking at radius C_D sqrt(log N/N), as in that proof. For any prescribed power D0, choose the fixed tracking constant/expansion order so ε_N=||A_g−A||=O(N^−D0); ||A_g||≤1+ε_N.

Use the temporal raw replica space F_m=F1^{⊗m}⊗bar F1^{⊗m}, and physical H_m=H^{⊗m}⊗bar H^{⊗m}. For either shore let S send tensor slot t to t+1 modulo m (so its output slot t is supplied by input slot t−1). It acts by a real permutation matrix even on the conjugate shore. Put S2=S_x⊗bar S_y (same forward cyclic orientation) and B_m=B1^{⊗m}⊗bar B1^{⊗m}. Then the tracked raw cyclic transfer is
  R_g=(A_g^{⊗m}⊗bar A_g^{⊗m}) S2 .
Its diagonal on raw temporal frame labels (x,y) is exactly ∏_t A_g(x_t,x_{t−1}) overline[A_g(y_t,y_{t−1})]. The adjoints used for vec below do not reverse this physical partner chronology.

Let d0(x,y)=∏_t 1{dist(x_t,y_t)≤rho_N}, rho_N=C'_D sqrt(log N/N) in the adapted metric of TRACE-959. Write D_j for the diagonal multiplication by d_j(x,y)=∏_t 1{dist(x_t,y_{t+j})≤rho_N}. With R_j=I⊗bar S_y^j on raw space, D_j=R_j D_0 R_j*: applying R_j* to raw labels places y_{t+j} at t. R_j commutes with R_g exactly because all local negative-shore factors are identical, and there is no complex scalar attached to this cyclic relabeling. Put L_m=Σ_j D_j, W_m=diag(1−∏_j(1−d_j)). TRACE-959 §5 gives
  Tr_{F_m} R_g(I−W_m)=Tr_{F_m} R_g(I−L_m)+O(exp(−c m))
uniformly in the band: this uses its signed weights and termwise ABSOLUTE double-hit bound at the tracked orbit level, not a bound for untracked Boolean errors or a projected version. Henceforth take THIS exact linearized trace as the complement representation. I−L_m need not be positive.

## 2. Physical rotation-vacuum intertwining, not just numerical equality

On a single pair let B=B1⊗bar B1, Ω=N^−1/2 vec I, C=B*P_close B, where P_close is the raw diagonal close projection. By simultaneous Weyl covariance C is diagonal in the exact Weyl basis, positive ≤I, and
  C=a0 Q+C_tf, Q=|Ω><Ω|, a0=1+O(N^−D0), C_tf Ω=0.
Its eigenvalues at centred torus chords outside an aperture E∪{0}, with E of cardinal at most C_D N log N, are O(N^−D0) by Gaussian overlap. These are native Gaussian estimates, independent of any potential inserted unitary.

On temporal physical space put 𝒞_j=B_m*D_j B_m. Here 𝒞_0 is exactly C^{⊗m} after interleaving plus and minus slots, and 𝒞_j=R_j 𝒞_0 R_j* on physical space too (the two isometries intertwine R_j). Its true all-vacuum summand is a0^m Q_j, where Ω_j=R_j Ω^{⊗m}=N^−m/2 vec S^−j, Q_j=|Ω_j><Ω_j|. In particular 𝒞_j≥a0^m Q_j. The physical transfer R=Ad(U^{⊗m}S) fixes Ω_j exactly. For a single aligned mark the physical trace uses C^{⊗m}(Ad U)^{⊗m} with cyclic slot shift. In its exact expansion, each mixed subset of scalar/tracefree slots has zero trace: local transfer preserves both subspaces and S moves the subset by one, so only the empty and full subsets are invariant. The first is a0^m, the second is exactly Tr[(C_tf Ad U)^m], O(N^−D) by the native aperture estimate of TRACE-959. Hence the cyclic vacuum arises as an actual summand of that tag, not simply as a numerically matching trace.

There is also a genuine operator statement for the physical Boolean positive compression 𝒨=B_m*W_m B_m. Because 0≤W_m≤I and W_m≥D_j, one has ||(I−𝒨)Ω_j||²≤1−a0^m. The Gram of the m rotations has entries N^{gcd(m,j−k)−m} for j≠k and 1 on the diagonal, by the cycle trace of a permutation of m tensor slots. Its least eigenvalue is ≥1−(m−1)N^−m/2. If P_rot denotes the orthogonal projection on their span, Cauchy over the coefficient vector yields
  ||(I−𝒨)P_rot|| ≤ sqrt[m(1−a0^m)/(1−(m−1)N^−m/2)] .
The same assertion holds on the lifted raw span with W_m replacing 𝒨 (use that W_m is a projection). Nothing here bounds 𝒨 on P_rot⊥, and the tracked Boolean trace is NOT replaced by an untracked Boolean operator-norm comparison.

## 3. Exact invariant projector inserted into the actual tracked linear complement

Let P_inv be the projection of H_m onto all vectors fixed by (V^{⊗m}⊗bar V^{⊗m}) for every V∈U(N). Equivalently under vec it is the commutant of V^{⊗m}. Define P^f=B_m P_inv B_m*, an actual orthogonal projection in F_m. Consider
  I_m=Tr_{F_m}[R_g(I−L_m)P^f] .
This is an orthogonal-sector trace of the SAME original projected linear complement; it is not the average of an alternative map replacing U in the total target. By exact compact-group projection algebra (averaging unitary representations is self-adjoint idempotent and has exactly the invariant range),
  P^f=∫[(B1 V B1*)^{⊗m}⊗overline{(B1 V B1*)}^{⊗m}] dV .
For this algebraic computation only, use cyclicity to place P^f before R_g. At a fixed V the resulting raw temporal transfer, before marking, is
  [T_g(V)^{⊗m}⊗bar T_g(V)^{⊗m}] S2,   T_g(V)=B1 V B1* A_g .
The SAME V occurs at all dates on both shores; no independence or Bayesian argument. T_g(V) is the same local operator at every negative-shore date, so R_j still commutes. For an unmarked trace this contraction is |Tr T_g(V)^m|². For ANY single D_j, reroot by R_j (with unchanged negative-shore orientation and phases as in §1), and use the exact tensor cyclic-trace identity Tr(S Z^{⊗m})=Tr Z^m to obtain
  Tr_{F1⊗bar F1} [(P_close (T_g(V)⊗bar T_g(V)))^m] .
Thus all needed temporal traces become one-shore or two-shore operators (dimension ≤N⁴), not dimension N^{4m} or rank(P_inv). In particular \|T_g(V)-B1(VU)B1*\|≤ε_N, and \|T_g(V)\|≤1+ε_N. Ordinary power telescoping, in those reduced spaces, costs at most C N⁴ m ε_N exp(2m ε_N) for either trace (for the first one can also use its two-shore trace). This holds UNIFORMLY in V; sum m marks after choosing the input power larger. It would be unjustified to use a temporal rank factor first or to apply this argument to W_m globally.

With this error removed, at W=VU the unmarked integrand is |Tr W^m|². Its integral equals min(m,N)=N. To recall the algebra: Schur–Weyl gives H^{⊗m}=⊕_{λ⊢m,ell(λ)≤N} V_λ⊗M_λ; invariants under the V-action in End are I_{V_λ}⊗End M_λ, and cyclic conjugation gives trace |χ_λ((m))|² on that block. By the m-cycle rule only hooks λ=(m−r,1^r), 0≤r<m, contribute, with χ=(−1)^r (e.g. Murnaghan–Nakayama; equivalently the hook power-sum identity). Of them exactly min(m,N) have length ≤N. Right translation V→VU preserves the group integral; this evaluates a sector projection, not the physical noninv trace. For a single mark the untracked compression by B1 is exactly Tr_End[(C Ad W)^m]. The scalar value is a0^m. The next estimate proves that the group integral of its tracefree term is O(N^−D), using no model of independent Weyl entries.

## 4. Polynomially small Haar-adjoint aperture compression moment, all odd composite N too

Let E⊂(Z/N)²\{0} have cardinal d≤C N log N; P_E is the orthogonal projection onto the normalized nonzero Weyl basis indexed by E. For V Haar only within the projection evaluation set X=P_E Ad(V) P_E. For every fixed integer k≥1,
  E Tr[(X*X)^k] ≤ C_k N^{1−k}(1+log N)^{2k}.                      (1)
Constants can depend on fixed aperture constant. Proof:

Use unitaries D_a as normalized HS basis and X_ab=N^−1 Tr(V D_b V* D_a*). In Tr[(X*X)^k], a_i,b_i∈E, i mod k, multiply \bar X_{a_i b_i} X_{a_i b_{i+1}}. The two ordered factors at slots 2i−1,2i have a_i in opposite signs. The b labels are also in opposite signs, with occurrence pairs one time-aperture index shifted: b_i at slots 2i−1 and 2(i−1) modulo 2k. Let p_a,p_b be those pair partitions of 2k slots. Their join is one alternating cycle (for k=1 a single pair), not k unrelated cells.

The standard fixed-2k Haar integration formula of [Collins–Śniady, Corollary 2.4](https://arxiv.org/abs/math-ph/0402073) follows by projecting the tensor representation onto permutation operators and inverting their Gram G_{σπ}=N^{cycles(σ^-1π)} (N≥2k). It expresses each term as N^−2k Σ_{σ,π∈S_{2k}} Wg_N(σ^-1π) Tr_σ(X_b) Tr_π(Y_a), where Tr_σ is the product of ordinary cyclic traces on σ-cycles, and X_b, Y_a here are the lists of signed D_b and D_a factors above. Possible inverse orientation of a cycle only changes unit Weyl phases, not the signed-sum condition used below. Fixed q=2k gives |Wg_N(ω)|≤C_k N^−2k−|ω|, |ω|=2k−cycles(ω): factor N^{2k} from G and expand its inverse about identity. For every path in that Neumann series the sum of step lengths is at least the endpoint transposition distance, and the tail after sufficiently many fixed steps is at least that order by one power N^−1 per step. Since (2k)! is fixed, this gives the uniform bound. A singleton cycle is zero because every D_a,D_b in use is traceless.

A Weyl product on a cycle has trace zero unless its modular signed label sum is zero, and otherwise its trace modulus is N, including raw half-phases. To count the b assignments, form a graph with one vertex per σ-cycle and one edge per b_i, directed from its − occurrence cycle to its + occurrence cycle. A loop imposes no condition. The equations are precisely incidence sums at vertices in (Z/N)². Its number of components is s_b=|σ∨p_b|, where |.| on partitions means number of blocks. Choose a spanning forest with cσ−s_b edges, cσ=cycles(σ). Fix ALL the other b labels in E. The forest labels are then uniquely determined, if soluble, by leaf elimination with coefficients +1 or −1, so at most d^{k−cσ+s_b} assignments. No inversion of any nonunit modulo N is done; the assertion holds for arbitrary odd composite N (indeed for any modulus where the normalized Weyls used are available). Similarly the a assignment count is ≤d^{k−cπ+s_a}, s_a=|π∨p_a|. Therefore a σ,π contribution is bounded by
  C_k N^[-4k−|σ^-1π|+cσ+cπ] d^[2k−cσ−cπ+s_b+s_a] .

To sum it, replacing π by σ inside |π∨p_a| costs at most |σ^-1π|: each transposition splits or merges two permutation cycles, and the join with a fixed partition changes component count by at most one. For P=σ∨p_b and Q=σ∨p_a the join is one block. The bipartite graph of P and Q blocks has one edge for each nonempty intersection; number of its components is |P∨Q|=1, and number of edges is |P∧Q|≤cσ. Thus |P|+|Q|≤1+cσ≤1+k, using no singleton σ-cycles. Combining:
  s_b+s_a≤k+1+|σ^-1π|.
Substitution d≤C N log N gives power N^(1−k) and at most (1+log N)^{2k}, since s_a≤cπ, s_b≤cσ. There are finitely many σ,π. This proves (1).

In the scalar/tracefree cutoff above, choose E including every nonzero aperture label and set C_E=P_E C_tf P_E. Replacing C_tf by C_E inside a single-width power trace costs m N² O(N^−D0) uniformly in W. The surviving trace is on ran P_E, equal to Tr[(C_E X)^m] with X=P_E Ad(W) P_E. For m≥2k, by noncommutative Schatten Hölder and the singular values of a left contraction:
  |Tr[(C_E X)^m]|≤Tr |C_E X|^m≤Tr |X|^m≤Tr[(X*X)^k].
Thus (1), with arbitrarily large FIXED k and then N large, gives the required O(N^−D) integral. This is not an estimate of the actual unprojected dense complement, nor a generic independence assertion for adjoint coefficients.

## 5. Conclusion and strict scope

Pick D0 and k with fixed slack to handle O(N) terms. The exact physical tracked projection satisfies uniformly at every canonical clock
  I_m = N − m + O_D(N^−D).
Consequently its original normalization is
  N^−2 Σ_m w(m/N) I_m →∫(1−t) w(t) dt=−4/3,
w(t)=16(1−4|t−3/2|)_+². Here ∫w=8/3, ∫t w=4. It is the entire required negative correction in this particular invariant projection of the actual linearized frame complement. The other exact term is Tr[R_g(I−L_m)(I−P^f)] in the SAME frame representation. Its single-origin marked pieces have negligible total signed contribution, since the total and projected single-origin values both equal 1 to arbitrary inverse power; its unmarked part is still the actual noninvariant defect |Tr U^m|²−N (to arbitrary inverse power). It is not bounded a priori by the invariant computation. No estimate was given for P^f with W_m−L_m inserted. Thus no claim that the PHYSICAL Boolean-disjoint pair histories are partitioned by a Haar label, that the native quantum map is randomized, or that its BGS/Sine₂ theorem is proved.
