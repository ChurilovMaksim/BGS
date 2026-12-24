# Analytic local cohomology and full homoclinic transition-germ rigidity from the arithmetic action constraint

**Stable claim:** BGS-TRACE-1244

**Independently audited scoped theorem.** Keep the literal fixed analytic area-preserving BGS map F and its fixed point z with chi_z>2P. A dimension-compatible rational phase shift is assumed realizable by periodic sums of ONE real observable f on fixed F, satisfying the nested 41-primary grid of that theorem. Then:
- For C² f, its mixed quadratic Taylor coefficient in the standard analytic symplectic hyperbolic normal coordinates at z vanishes exactly.
- If f is real analytic, there exists an analytic local function h such that f=f(z)+h composed with F-h near z (where both points lie in that neighborhood). Every resonant local Taylor coefficient is forced to vanish by the arithmetic homoclinic additivity, not merely the quadratic coefficient.
- Moreover one common analytic choice of local gauge h makes the action transfer for **every transverse homoclinic excursion** to z constant on a full two-dimensional neighborhood of its unstable-axis entrance. Thus every such transition germ obeys d(S_ell f)=d(h composed with F^ell)-dh, not just values on its one-dimensional stable/unstable curves. The proof of this uses three excursions and analytic rigidity in two independent passage parameters, not an assertion of uniform finite-memory symbolic coding.

This is conditional on smooth/analytic local realizability of the rephased orbit actions, and is not a statement of global Livšic cohomology on the torus; that still requires extension/patching. It does substantially restrict physically realizable rational primitive phase changes beyond arbitrary discrete or finite-block assignments. No native Heisenberg trace bound inferred.

**Additional standard input (precisely identified):** Moser's convergent analytic normal form for an area-preserving analytic mapping at a hyperbolic fixed point (J. Moser, The analytic invariants of an area-preserving mapping near a hyperbolic fixed point, Comm. Pure Appl. Math. 9 (1956), 673–692, DOI 10.1002/CPA.3160090404). Applied to the native F and positive reciprocal eigenvalues, this gives local analytic symplectic coordinates with
    F(s,u)=(a(I)s, a(I)^-1 u),  I=s u,  a(0)=a=e^-chi_z in (0,1),      (1)
where a(I) is analytic and nonzero near I=0. In particular both axes are linear and I is exactly conserved locally. We need the convergent hyperbolic normal form, not an elliptic formal Birkhoff series. Choose the coordinate domain small enough that all local passages used below lie in this chart; standard mixed-boundary construction from the preceding theorem ensures that for sufficiently long passages. On a slightly smaller fixed complex disk |I| small, |a(I)|<=kappa<1. For real I there, a(I)>0.

## 1. Exact analytic gluing parameter for a local passage

For a local passage of integer length L with initial stable coordinate s and final unstable coordinate u, exact normal form implies
    q=a(I)^L, I=q s u,
    initial point=(s,q u), final point=(q s,u).            (2)
This is the same actual mixed-boundary segment as in the earlier proof. The coordinates of all jth local points are (a(I)^j s, a(I)^(L-j)u). For large L, q>0 and q<=kappa^L, and q→0. We will use q as an independent analytic endpoint parameter first, and impose the actual length relation afterwards. This is important: no claim that L itself is analytic in q.

For two fixed nontrivial homoclinic excursions H_i=F^ell_i taking local x_{-,i}=(0,u_i*) to x_{+,i}=(s_i*,0), the endpoints of the open composite satisfy
    H_1(0,u_1)=(s_1,q u_2),
    H_2(q s_1,u_2)=(s_2,0).                              (3)
At q=0 these decouple, with invertible block Jacobian exactly as in the audited smooth gluing proof, since partial_u H_{i,u}(0,u_i*)!=0. The analytic implicit function theorem yields analytic functions s_i(q),u_i(q) on one fixed neighborhood of q=0. For the actual large L composite, its definition from the mixed-boundary construction gives exactly these endpoints at its actual q_L from (2), by local uniqueness. In particular
    I(q)=q s_1(q)u_2(q),    I'(0)=s_1* u_2* !=0.          (4)
Nontrivial homoclinics have both stable and unstable axial coordinates nonzero, so this derivative is nonzero. The actual q_L are positive, nonzero, tend exponentially to zero, and give infinitely many distinct values. No approximate replacement of I(q) is needed.

## 2. C² mixed resonant coefficient vanishes

Let c=f(z). For the actual L local segment of the two-excursion composite, its exact I=I(q_L) is constant. Since f is C²,
    f(s_j,u_j)-f(s_j,0)-f(0,u_j)+c
       = I [partial_s partial_u f(0,0)+epsilon_j],
where |epsilon_j|<=omega(max(|s_j|,|u_j|)), omega is a modulus of continuity of the mixed derivative near zero. Along the mixed passage, |s_j|<=C kappa^j and |u_j|<=C kappa^(L-j). Hence sum_{j<L} |epsilon_j|=o(L), by splitting off a fixed number of terms near each endpoint and then letting that number grow. Its mixed interaction sum is therefore
    L I partial_s partial_u f(0,0)+o(L |I|).             (5)

All other corrections to the sum of individual homoclinic actions cost O(|q_L|). Indeed the excursion endpoints in (3) move analytically by O(q_L) from their original locations; the fixed finite excursion sums change by O(q_L), and the infinite exterior axial tails have summably contracted endpoint dependence. For the two interior axial tails, replace a(I)^j by a^j where a=a(0): by telescoping powers on a fixed disk,
    |a(I)^j-a^j|<=C j |I| kappa^(j-1),
whose sum over j is O(|I|)=O(|q_L|). Moving the endpoint coordinates also costs O(|q_L|) after their geometric weights. The missing axial tails beyond length L cost O(a^L). This last bound is O(q_L): because I(q)=O(q), q_L<=kappa^L and a(I)=a(1+O(I)), one has q_L/a^L=exp[O(L |I|)]=1+o(1). Consequently the composite homoclinic action defect has expression (5) plus O(|q_L|)=o(L |I|), using I/q→s_1* u_2* nonzero. Exact additivity for all sufficiently large L, already proved arithmetically, forces partial_s partial_u f(0,0)=0. This derivative is the quadratic local resonant obstruction in normal coordinates; do not infer every C² jet or global cohomology.

## 3. Analytic f: local cohomology via lowest-order analytic resonance

Assume now f is real analytic. In the analytic normal coordinates group its absolutely convergent Taylor series by the difference of s and u exponents:
    f(s,u)=f_0(I)+sum_{k>=1} s^k f_k(I)+sum_{k>=1} u^k f_{-k}(I).
On a fixed sufficiently small polydisk these holomorphic series converge normally, by absolute coefficient estimates on a larger polydisk. Under F in (1), a monomial s^k g(I) is multiplied by a(I)^k, and u^k g(I) by a(I)^-k. Therefore define h by dividing each nonzero-mode coefficient by a(I)^k-1 or a(I)^-k-1 respectively (set the diagonal series of h to zero initially). These denominators are nonvanishing uniformly and their inverses bounded uniformly in k on the small disk: for positive k, |1-a(I)^k|>=1-kappa; for the negative mode use a(I)^k/(1-a(I)^k). The resulting h is analytic by the same normal convergence, real on real coordinates, and exactly
    f(s,u)=f_0(I)+h(F(s,u))-h(s,u)                       (6)
where x and F(x) are in the local chart. There are no small divisors in this hyperbolic scalar equation. In particular f_0(0)=c.

For any fixed excursion H=F^ell between local entrance and exit charts, introduce its analytic action transfer germ
    G_H(x)=sum_{j=0}^{ell-1}(f(F^j x)-c)+h(x)-h(Hx).     (7)
All intermediate points lie on finitely many actual iterates, and only endpoints must belong to h's local domain. At the original homoclinic entrance x_- the stable and unstable infinite axial tails telescope by (6) with I=0, so G_H(x_-)=A_f(Gamma_H).

For the two-pulse composite (3), its finite excursions and local passage telescope exactly as in (6),(7), including its exterior axial tails. Thus its adjusted homoclinic action minus the two original actions is exactly
    L R(q_L)+C(q_L),
    R(q)=f_0(I(q))-c,
    C(q)=G_{H_1}(0,u_1(q))+G_{H_2}(q s_1(q),u_2(q))
                       -A_f(Gamma_1)-A_f(Gamma_2).        (8)
Here R,C are analytic germs independent of L and vanish at zero. The arithmetic additivity theorem states (8)=0 for every sufficiently large integer L. If R were nonzero, let k be its lowest nonzero Taylor degree. If C is nonzero of lower degree l<k, divide (8) by q_L^l; L q_L^(k-l)→0 by exponential smallness, leaving the nonzero coefficient of C, contradiction. If C has equal or larger degree (or vanishes), divide by L q_L^k to get the nonzero coefficient of R, with C now tending to zero after division, contradiction. Therefore R identically zero; then C also zero by its infinitely many accumulating zeros. Since I'(0)!=0, f_0(I)=c identically as an analytic germ. We have proved the claimed exact analytic local cohomology. There is no transfer of finite-period approximate errors into this conclusion; the arithmetic exact vanishing for all long L is essential.

## 4. A common gauge removes analytic boundary action germs for every excursion

Now use h with f-c=h composed with F-h locally. It may be modified by any analytic function of I without changing this local equation.

For each fixed nontrivial excursion H, let A_H=G_H(x_-) and define two one-variable analytic boundary germs:
- Start at x=(0,u) on the unstable input axis near x_-. The outgoing invariant I_out=H_s(0,u)H_u(0,u) has derivative at u=u* equal to s* partial_u H_u(0,u*)!=0. Invert that parameter analytically, and define U_H(I_out)=G_H(0,u)-A_H.
- End on the stable output axis, i.e. require H_u(s,u)=0. Transversality uniquely solves u=u_H(s) analytically near (0,u*). The incoming I_in=s u_H(s) has derivative u*!=0, so invert that parameter and define V_H(I_in)=G_H(s,u_H(s))-A_H.

Both germs vanish at I=0. For the two-pulse composite (3), the exiting invariant of the first excursion equals entering invariant of the second by exact local conservation (1). The identity C(q)≡0 from (8), with I(q) a local diffeomorphism, therefore states
    U_{H_1}(I)+V_{H_2}(I)≡0                              (9)
for EVERY pair of fixed nontrivial excursions. These are analytic germ identities (their domain radii may depend on the excursions). Fix one reference pair. Equation (9) implies there is a single analytic germ U(I), independent of excursion, with U_H=U and V_H=-U for every H. Replace h by h+U(I), a single common local analytic gauge; since U(0)=0, A_H unchanged. The change to G_H is U(I_in)-U(I_out). Thus in the new gauge all U_H,V_H vanish identically:
    G_H=A_H on its local unstable-input curve,
    G_H=A_H on its local stable-output preimage curve.   (10)
This is not yet the full two-variable statement.

## 5. Three excursions force all two-variable transition germs to be constant

Fix any three nontrivial excursions H_1,H_2,H_3. The open triple-pulse composite with two local gaps has analytic endpoint functions of two independent small formal parameters q_1,q_2, supplied by the exact equations
    H_1(0,u_1)=(s_1,q_1 u_2),
    H_2(q_1 s_1,u_2)=(s_2,q_2 u_3),
    H_3(q_2 s_2,u_3)=(s_3,0).                            (11)
At q_1=q_2=0 these decouple into the three invertible fixed excursion systems; analytic IFT gives the endpoint functions on a fixed bidisk about zero. The local invariants are I_1(q)=q_1 s_1(q)u_2(q), I_2(q)=q_2 s_2(q)u_3(q). Actual gaps L_1,L_2 impose q_i=a(I_i(q))^L_i as in (2). By (6) with constant f_0, the composite action defect, for every actual such triple, is exactly the value of the analytic germ
    W(q_1,q_2)=G_{H_1}(0,u_1)+G_{H_2}(q_1 s_1,u_2)
                   +G_{H_3}(q_2 s_2,u_3)-A_1-A_2-A_3. (12)
There is no dependence on the lengths except through q. The first and last terms are already constants by (10).

We prove W≡0 without asserting a new uniform arithmetic threshold for three simultaneous long gaps. Fix any sufficiently large integer L_1. With q_2=0 the first two excursions form the actual two-pulse homoclinic composite of that length, whose action is exactly A_1+A_2 by the earlier theorem; the third is decoupled. Denote its first parameter q_{1,L1}>0. It tends exponentially to zero as L_1 grows. The equation
    q_1=a(I_1(q_1,q_2))^L_1
defines an analytic graph q_1=g_{L1}(q_2) near (q_{1,L1},0), since the q_1 derivative of left minus right differs from 1 by O(L_1 kappa^{L_1-1}) uniformly at the base point, using analytic derivatives of I_1,a. In particular g_{L1}(0)=q_{1,L1}. The first-two composite at fixed L_1 is itself one fixed transverse homoclinic excursion, with its finite orbit map H_2 F^{L_1} H_1 in the appropriate charts. Apply the already proved TWO-excursion arithmetic additivity to it and H_3. For every sufficiently large L_2 (threshold can depend on L_1), the actual triple composite is obtained, and its action equals A_1+A_2+A_3. As L_2→infty its coordinates converge to the decoupled first composite plus third. For fixed large L_1, the intermediate endpoints from that two-excursion construction lie within the common small neighborhood of the analytic equations (11) once L_2 is large, by their convergence and fixed intermediate L_1; uniqueness in (11) identifies the same orbit. Its q_2 is nonzero and tends to zero; its q_1 lies on the graph just proved. Therefore W(g_{L1}(q_2),q_2) vanishes on infinitely many accumulating q_2 values, so is identically zero as an analytic germ in q_2 for this fixed L_1.

Finally expand W(q_1,q_2)=sum_{k>=0} W_k(q_1) q_2^k on a fixed bidisk. If W were nonzero, take first k with W_k nonzero identically as a germ. Along each of the just-proved analytic graphs, the coefficient of q_2^k is W_k(g_{L1}(0))=W_k(q_{1,L1}), since all lower coefficient functions are identically zero. This vanishes for infinitely many nonzero q_{1,L1} accumulating at zero, forcing W_k identically zero, contradiction. Hence W≡0 in two variables. No uniform radius of the individual q_2 graphs or uniform arithmetic L_2 threshold was needed for this argument.

By (10),(12), W≡0 gives G_{H_2}(q_1 s_1(q),u_2(q))≡A_2 for small independent q_1,q_2. The map from these two parameters to the middle input x_2=(q_1 s_1(q),u_2(q)) is locally invertible at zero: its first component derivatives are s_1*!=0 in q_1 and 0 in q_2; differentiating the second coordinate identity H_{2,u}(x_2)=q_2 u_3(q) at zero in q_2 gives partial_u H_{2,u}(0,u_2*) partial_{q_2}u_2=u_3*!=0. Its real two-by-two Jacobian determinant is nonzero. Thus G_{H_2}(x)=A_2 on a full open neighborhood of its original entrance. Since the middle excursion H_2 was arbitrary, taking any fixed nontrivial first/last excursions yields the claimed conclusion for EVERY transverse homoclinic excursion, in the SAME local analytic gauge h. Differentiating (7) gives the exact two-dimensional transition identity
    d(S_ell f)=d(h composed with F^ell)-dh.
This is the promised stronger analytic rigidity, not just vanishing at countably many points. It does not yet imply a globally defined single-valued analytic h; the transition constants and global extension/patching remain to be controlled. No actual high-clock trace inference.

**Independent audit requested:** precise Moser input and definition of analytic scalar cohomology (no small denominators), q-length distinction, leading C² mixed coefficient, analytic lowest-power comparison, universal gauge sign and invariant parametrizations, three-excursion graph limit and power-series contradiction, middle local rank calculation, and honest nonglobal scope.

**Input and source scope.** The proof is conditional on the explicit convergent symplectic hyperbolic chart. Standard Moser normal-form theorem: J. Moser, The analytic invariants of an area-preserving mapping near a hyperbolic fixed point, CPAM 9(4), 673–692 (1956), DOI 10.1002/cpa.3160090404, Theorem 1. The original publisher first page and bibliographic record were inspected; full primary theorem text was gated. The exact normal-form statement was independently located in Gelfreich–Lazutkin, Russian Math. Surveys 56 (2001), p.505 Theorem 1.2.1, and Siegel–Moser, Lectures on Celestial Mechanics, §23, pp.167–169 (latter authorized full pages unavailable). No reproof of the normal-form input or external review of this application is claimed. This entry proves the local conditional implication rather than claiming a newly independently verified external theorem.
