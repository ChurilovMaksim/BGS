# Actual all-distinct Gibbs joining: robust fastest-window occurrence at subpolynomial mass, and a positive-mass failure set

**Scope.** This uses the genuine structural conjugacy and its physical-area Gibbs pushforward μ, not Haar or a substituted full-support equilibrium state on the triple torus. Let ν be the actual atomless relatively independent same-sum joining of TRACE1293: disintegrate ρ=μ⊗μ over S(x_1,x_2)=x_1+x_2 mod Z² with base σ, and set ν=∫κ_t⊗κ_t dσ(t). Label the two shores according to the actual mixed chord signs, e.g. physical positive slots (1,4) and negative slots (2,3). Thus both same-structural-sign marginals are product μ, and all four endpoints are distinct ν-almost surely. The results are classical measure statements for this specific actual joining. They neither assign ν to every quantum near-mode, nor prove relative mixing of ν, nor infer a global quantum gate capture. We show robust fastest-window mass ≥exp[-C sqrt(log N)] at every sufficiently large N, and also a uniformly positive failure mass ≥1/4−ε. The first is a genuine non-Haar occurrence result without a four-coordinate Gibbs hypothesis; the second prevents a claim of compulsory fastest at all typical centers solely from same-sign product marginals.

## 1. Marginal true expansion statistics

In the state orientation of the source moving-gate theorem SHA08c34eac, choose the actual unit unstable tangent e_u and stable tangent scaled by ω(e_u,e_s)=1. Let f(x) be log a at the physical point h^{-1}(x), where h is structural conjugacy to the bare L. It is Hölder: physical stable/unstable cone bundles are Hölder and the physical map smooth, h^{-1} Hölder. Symplecticity and the chosen scale make forward unstable and backward stable expansion logs exactly
\[
 a_i^+(n)=\sum_{j=0}^{n-1} f(L^j x_i),\qquad
 a_i^-(n)=\sum_{j=-n}^{-1} f(L^j x_i).\tag{1}
\]
If using unit stable tangents instead there is a bounded metric coboundary, harmless. Write χ=∫f dμ>0. All increments bounded in [c_0,C_0] with c_0>0. The literal four fixed points represented in structural coordinates by the four 2-torsion corners have distinct unstable multipliers (TRACE1095, TRACE1264, TRACE1268), so f is not cohomologous to a constant: evaluate a coboundary at these physical fixed points. The actual equilibrium μ for the mixing cat is Gibbs for a Hölder potential (TRACE1307). The standard variance and Hölder vector ASIP/FCLT applies, in the same form already verified in TRACE1268 §5 (Melbourne–Nicol, Ann. Probab. 37 (2009), Thm1.3; Parry–Pollicott variance criterion Prop4.12). Unlike TRACE1268 Haar-triple proof, we use only one endpoint or the product of **two same-sign endpoints**, with the actual product equilibrium μ⊗μ; no claim that ν is a mixing Hölder equilibrium on the triple cat. The variance σ_f²>0. For a single endpoint, past/future centered sums divided by sqrt(n) have independent normal limits by the two-sided FCLT (stationarity centers the process at a middle time); uniform centered increment modulus on |j−n|≤C sqrt(n) is o_probability(sqrt(n)). For the pair marginal μ⊗μ the two endpoint processes are independent, so forward difference and backward difference have independent nondegenerate Gaussian limits with variance 2σ_f² each. Union bounds over four one-leg marginals give bounded centered fluctuations and window modulus simultaneously on ν, irrespective of inter-shore dependence.

Fix the small radius s of the moving gate and n=floor[log(s/sqrt(h_sc))/χ], h_sc=(2πN)^−1, so n~c log N. All n below are in this scale. The fastest condition is the source (10): for some endpoint, at its own first forward/backward hitting times of log(s/sqrt(h_sc)), all three competing log expansions are smaller by quantities tending to infinity.

## 2. Positive failure set despite actual atomless all-distinct joining

For one two-endpoint shore define B_n to be the event that the forward and backward larger expansion indices at time n differ, with both pair gaps above b sqrt(n), both endpoints' four centered logs bounded M sqrt(n), and their centered increment moduli over |j−n|≤C_M sqrt(n) at most (b/4) sqrt(n), where C_M is chosen large from c_0 and M. By the pair FCLT, for every ε>0 choose b>0 small, M large so μ⊗μ(B_n)>=1/2−ε for all large n. (The last modulus loses o(1).) On B_n each endpoint cannot win both directions even against its own partner; if its own first hitting time is used instead of n, it lies in that deterministic window because logs positive and centered n-log bounded, and both pair differences retain at least (b/2) sqrt(n) with opposite direction signs. Thus B_n on both shores makes the fastest condition fail for all four candidates, quantitatively.

Under the exact relative-independent ν,
\[
 \nu(B_n\times B_n)=\int\kappa_t(B_n)^2\,d\sigma(t)
 \ge\left(\int\kappa_t(B_n)d\sigma(t)\right)^2
 =(\mu\otimes\mu(B_n))^2\ge(1/2-\epsilon)^2.\tag{2}
\]
The ordering of endpoints within the shore is irrelevant to B_n; no cross-shore CLT or independence of the conditional increments was assumed. The joining's atomlessness ensures these are genuine nonpair centers (all endpoints distinct). Thus the failure mass has liminf at least 1/4. The diagonal invariant joining also has no fastest at any center, although it need not satisfy a hypothetical exclusion of classical pair mass. Quantum low-rank escape alone is not classical pair-mass exclusion; the qualitative mixed product tower realization discussion below makes this distinction explicit.

## 3. Quasi-invariance of the genuine relative-independent joining under vertical/common-factor homoclinic edits

Use the exact TRACE1819 homoclinic shift z_m=Π_s m mod Z², m integer, with d(L^j z_m,0)≤C|m| λ^{-|j|}. For the true μ of Hölder Gibbs potential ψ its translate by z_m has a bounded Radon–Nikodym density both ways:
\[
 K(m)^{-1}\mu\le (T_{z_m})_*\mu\le K(m)\mu,
 \quad K(m)\le C(1+|m|)^{2\operatorname{osc}(\psi)/\log\lambda}.\tag{3}
\]
TRACE1819 derives this directly from two-sided Gibbs Bowen balls and approximate identity, not from Haar absolute continuity. For a tuple of four labels m_i with signed sum zero, translate each coordinate accordingly. The two shore translations T_A,T_B shift their respective sums by the same v, and their translated marginals ρ_A',ρ_B' on the pair space have densities f_A,f_B with K_A^-1≤f_A≤K_A and K_B^-1≤f_B≤K_B, where K_A,K_B are products of the individual K(m_i). The common translated factor is σ'=T_vσ. Its density g=dσ'/dσ exists, satisfying both pairs of bounds K_A^-1≤g≤K_A and K_B^-1≤g≤K_B by pushing the measure inequalities. For σ-a.e. t the new conditional measures are (f_A/g(t))κ_t and (f_B/g(t))κ_t, by disintegration. Translation of ν is still their relatively independent product over σ', since each shore translation has the same factor shift. Hence its density relative to ν is exactly f_A(x_A) f_B(x_B)/g(t), and
\[
 (K_A K_B\max(K_A,K_B))^{-1}\nu\le T_*\nu\le K_A K_B\max(K_A,K_B)\nu.\tag{4}
\]
This permits a common factor shift, not just fixed t. All shifts preserve the exact signed relation and comparison constants apply to arbitrary Borel events. No regularity of σ or conditional mixing was used.

## 4. Optimal-order homoclinic covering and local block editing

We record the required covering, since mere density of homoclinic points without the correct scale would not control the cumulative outside-block perturbation. For every M≥2 and arbitrary target torus translation x, there exists m∈Z², |m|<=C M, with
\[
 \operatorname{dist}(z_m,x)\le C/M.\tag{5}
\]
Take a bounded real lift of x. On each eigenline, the scalar linear form for Π_s k or Π_u n is a fixed nonzero multiple of k_1+α k_2, where α is a real quadratic irrational (swap axes if needed). The convergent denominators of α have bounded successive ratios (quadratic irrational continued fractions are eventually periodic). Choose a convergent p/q with q~M, q<=C M. The q phases αj mod1, 0≤j<q, cover the circle at distance C/q: comparison to pj/q uses |α−p/q|<=q^-2, and the latter residues are a permutation of the exact 1/q grid. For any bounded desired value choose j in that range and an integer first coordinate to match the real lift to C/M, both integer coordinates O(M). Apply independently to find k with Π_s k close to Π_s x, and n' with Π_u n' close to −Π_u x. Set m=k+n'. Then Π_s m−n'=Π_s k−Π_u n' differs from the lift x by O(1/M), proving (5). In particular no isotropic equidistribution estimate of the homoclinic index box beyond this elementary quadratic continued fraction fact is needed.

Let p_i be the four distinct structural fixed corners, ordered to satisfy the mixed signed relation, with p_1 denoting the largest f value. Such assignment is possible since all corners are 2-torsion and their total is zero, so every two-plus/two-minus ordering has the relation. Put ∆=min_{i>1}(f(p_1)−f(p_i))>0. For an arbitrary quadruple x in the relation, select shifts m_i for three of its coordinates by (5), M=λ^k, approximating p_i−x_i. Define the fourth m_i by exact signed integer sum zero; the remaining target approximation then also holds to C λ^-k since both original and target satisfy the exact toral relation and m→z_m is additive. All |m_i|≤C λ^k. Thus the new center x'=Tx lies within C λ^-k of p coordinatewise. For |j|≤k the linear orbit difference to p_i is O(λ^{|j|−k}), so by Hölder
\[
 \sum_{|j|≤k}|f(L^j x'_i)-f(p_i)|≤C.\tag{6}
\]
Outside the replaced block |j|>k the actual homoclinic orbit bound d(L^j z_{m_i},0)≤C λ^{k−|j|} similarly gives
\[
 \sum_{|j|>k}|f(L^j x'_i)-f(L^j x_i)|≤C.\tag{7}
\]
The constants in (6)–(7) are independent of k and x. This is the reason the optimal-order homoclinic covering (5) is important: an uncontrolled much broader outside-block shift could spoil the intended fluctuation gain. In particular for each sign and any j≥k,
\[
 a_i^\pm(j,x')=a_i^\pm(j,x)-a_i^\pm(k,x)+k f(p_i)+O(1).\tag{8}
\]
Endpoint inclusions only add bounded terms. The ordering signs and additive constraints are exact; no orbit modification inside the quantum map itself is being asserted.

## 5. Genuine fastest window occurrence on the actual joining

Choose M_0 large so the simultaneous events |a_i^\pm(n,x)−nχ|≤M_0 sqrt(n) on all four endpoints and both signs have ν-probability at least 3/4 for large n, by the one-leg marginal CLT and union bound. Choose fixed K so K∆>4M_0+10, and k=floor(K sqrt(n)) (eventually k<n). By the marginal FCLT at the shorter window, |a_i^\pm(k,x)−kχ|=o_probability(sqrt(n)) for all these endpoints and signs (tightness as k/n→0). Restrict to ≤sqrt(n), costing o(1). Fix M_1 large enough to bound |a_i^\pm(n,x')−nχ|≤M_1 sqrt(n) via (8), using the above typical bounds and fixed K||f−χ||∞. This M_1 is fixed, possibly very large. Hence any first hitting time t_{i,±}(x') of the moving-gate target log(s/sqrt(h_sc)) must lie within C_1 sqrt(n) of n, with C_1 fixed depending on M_1,c_0. Require in addition on the original x that all centered increment moduli on |j−n|≤C_1 sqrt(n) are <=sqrt(n); by the actual marginal FCLT this costs o(1). Let T_n be this typical set, ν(T_n)≥1/2 for all sufficiently large n.

For every x∈T_n choose an edit as in §4. Equation (8) gives both directional log differences at time n,
\[
 a_1^\pm(n,x')−a_i^\pm(n,x')
 \ge k∆−2M_0\sqrt n−2\sqrt n−O(1)\ge 5\sqrt n \quad(i>1),\tag{9}
\]
after increasing n if needed. The centered increment moduli at the edited center retain the old modulus plus O(1) by (7), throughout that deterministic final window near n, disjoint from the replacement block. Thus at endpoint 1's own first hitting times t_{1,±} both inequalities remain ≥2 sqrt(n), for every competitor. The resulting ratios are ≤exp(-2 sqrt n) exactly of source (10)'s kind. The edited middle centers also converge uniformly to the fixed distinct quadruple, giving fixed macro separation. Let G_n denote the true set of centers with this robust fastest condition and fixed separation (Borel by finitely bounded time tests).

All admissible edits used lie in a **finite** family of at most C λ^{6k} tuples (three independent integer vectors in a two-dimensional box of radius C λ^k); the fourth is determined. By (3) and (4) each edit has comparison cost <=exp(C'k) (enlarge the constant for finite dimensions); signs and common factor shifts correctly preserved. We proved pointwise T_n⊂∪_{edits T}T^-1 G_n. Positivity and quasi-invariance therefore give
\[
 1/2≤\nu(T_n)≤\sum_T\nu(T^{-1}G_n)≤\exp(C'' k)\nu(G_n).
\]
Thus
\[
 \boxed{\ \nu(G_n)\ge c\exp(-C\sqrt n)=\exp[-O(\sqrt{\log N})].\ }\tag{10}
\]
This lower bound is genuinely subpolynomial in N and holds for every sufficiently large N with the literal tiny ∆ fixed. Equation (2) is not contradicted: it describes a different positive-mass failure set, while (10) gives positive occurrence somewhere in the joining, not almost-everywhere success. By the independently audited moving FIO/gate theorem SHA08c34eac, every family of centers in G_n supplies its selected quantum profile-space gate, uniformly in N. The theorem does not show visits to these sets along an arbitrary segment with a uniform conditional lower bound, because the exact relative-independent joining is not asserted mixing or Gibbs. Nor does it force a near-mode to have this particular joining or capture these chosen profile spaces. In particular one cannot turn a small positive ν-mass, even N^-o(1), into an operator-norm loss by unproved coherent partitioning.

## 6. Why qualitative marginal rank conditions do not force fastest windows

The ordinary diagonal self-joining of μ⊗μ, with structural plus tuple (x,y) and minus tuple (x,y), has exact invariant mixed relation and both product marginals. Each physical endpoint has a partner with identical forward/backward growth at every date, so no strict fastest branch exists anywhere. This is not automatically excluded by vanishing finite-rank quantum marginal purities: those are restrictions on density matrices, not on classical equality mass. In fact the already available qualitative product-space route realization and deterministic sign companion (TRACE1812 and `native-realized-nonpair-polynomial-schmidt-companion.md`) can be applied after regrouping actual physical legs into structural positive (1,4) and negative (2,3). The positive pair quantization is U⊗bar U with reflected conjugate coordinate convention; it has the same physical product Egorov and coherent resolutions used there, by tensor telescope, so the exact product unitary completion and same-route sign argument are unchanged. Its exact unitary vectorization has flat positive/negative product densities, and both opposite-structural-sign Schmidt groupings admit the same variance H/N and deterministic sign choice O(H log N/N). The identity joining is one allowed invariant product self-joining, so this construction gives its qualitative actual common-clock and fixed-mixed-holonomy defects by the true character principal symbols. The two scalar flag lines on the original adjoint tapes have o(1) mass by these Schmidt bounds; projection preserves qualitative defects and weak limit. It also retains vanishing mass on any fixed rank subspace, without claiming an inverse-polynomial bound after that projection. This is a rigorously inherited qualitative obstruction, not an inverse-power near-mode construction: route height must grow with arbitrarily slow stage choices, and no polynomial residual rate follows. The actual high-rank power-scale constraints may provide additional information beyond these qualitative measures; (10) does not establish that information.
