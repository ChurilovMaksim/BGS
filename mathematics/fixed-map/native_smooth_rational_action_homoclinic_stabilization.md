# Exact arithmetic homoclinic stabilization and separated-excursion additivity for smooth realizable rational primitive action shifts

**Stable claim:** BGS-TRACE-1243

**Independently audited scoped theorem.** Let F be the actual real-analytic area-preserving Anosov torus map of the literal fixed BGS model, and let P=P_F(-phi/2)>0 be its classical half-density pressure (phi unstable log derivative). Consider a *nonnative* dimension-independent primitive action comparison whose real shifts are realizable modulo 1 by periodic sums of ONE real C² observable f on the fixed map F:
    Delta S_gamma = sum_{j=0}^{d-1} f(F^j x_gamma) mod 1
for every primitive geometric orbit gamma of period d. Suppose the shifts satisfy the same exact pointwise protected-prefix 41-primary rational denominator condition derived in the dimension-compatible rational rephase theorem:
    Delta S_gamma in 41^{-k(d)} Z/Z,
    k(d)=ceil(P(d+1)/log41).                              (1)
This is precisely necessary if a common dimension-independent shift protects every primitive of d<floor(log N/P) at every sufficiently large tower dimension N=41^n, with the possible modification of finitely many d by a fixed larger denominator if protection begins only at a later level. The proof below also handles grid k(d)+C_fixed, so such finite modifications are harmless.

For the actual F choose the fixed point z=(0,0) of the native classical convention (or its equivalent fixed point under a stated global conjugacy). Let chi=-log a>0 be its stable contraction exponent, equal to its unstable expansion exponent by area preservation. We verify chi>2P below. For every homoclinic orbit Gamma to z and every choice of fixed finite excursion connecting its local unstable and stable tails, define
    A_f(Gamma)=sum_{j in Z} [f(F^j x)-f(z)] .
The sum converges absolutely and is unchanged by time re-rooting. We prove:
1. The periodic approximants obtained by inserting a long stationary local passage into this fixed homoclinic excursion have adjusted action sum **exactly equal** to A_f(Gamma) at every sufficiently large integer passage length n. In particular every such homoclinic action is a 41-primary rational number. This uses only chi>P.
2. For any two fixed homoclinic excursions Gamma_1,Gamma_2, their actual composite homoclinic excursions obtained by gluing the two with a long local passage of length L exist for every sufficiently large integer L. Their homoclinic action is **exactly additive** for all sufficiently large L:
    A_f(Gamma_{1,2;L}) = A_f(Gamma_1)+A_f(Gamma_2).        (2)
This uses chi>2P and is a new exact smooth/rational compatibility constraint, not mere exponentially accurate shadowing. Constants and thresholds may depend on the excursions, f and the fixed native map; the actual pressure-exponent gap may be extremely small, so no useful finite onset or canonical-clock estimate is claimed.

This is conditional on one smooth *local periodic-sum* realization on the same fixed native F. It does not apply to arbitrary independent primitive phase choices, to arbitrary geometric deformations of F (which may change the orbits), or to all continuous/Hölder cocycles. It does not show f is cohomologous to a constant, nor does it estimate actual physical BGS. Its significance is an additional rigorous arithmetic obstruction to treating rational compatible rephasings as physically smooth local action changes. The actual long scalar primitive reconstruction uses fixed physical phases, not such reassignments.

## 1. Actual strict exponent slack and real arithmetic grid

The native nonzero-kick FM006 proof in mathematics/fixed-map/nonlinear_bracket_pressure.md §3 gives exactly, at the four actual fixed roots (q,p) in {0,1/2}², for G_kappa=S composed with Phi_g^kappa and kappa=tau/(2pi)>0,
    tr DG_kappa(q,p)=6-4 kappa g_qq(q,p),
with g_qq(0,0)/pi²=-19606/125 and distinct fixed-point values. Consequently at (0,0) the expanding positive eigenvalue exceeds lambda=3+2sqrt2 (trace>6, determinant1). F=G_kappa^-1 under the native Egorov convention has the reciprocal eigenvalues and the same expanding modulus at these fixed roots. Thus chi>log lambda. The unstable potential is not cohomologous to a constant, because its fixed-point orbit sums are distinct. Strict convexity of pressure for the Hölder potential phi follows from the standard pressure variance/cohomology criterion used in the same FM006 theorem. As area preservation gives P_F(-phi)=0 and topological conjugacy gives P_F(0)=log lambda, strict midpoint convexity yields
    2P_F(-phi/2)<P_F(-phi)+P_F(0)=log lambda.
Hence chi>2P as asserted, without evaluating the tiny positive gap by a first-order perturbative approximation. F has a mixing Anosov homoclinic structure as in FM001.

For reference, real representatives of (1) satisfy the actual real integer-grid constraint: if a real periodic sum belongs to 41^-k Z/Z modulo 1, the real sum itself belongs to 41^-k Z (since the integer correction is included). A periodic orbit of total (not necessarily least) period D has a sum in the finer grid 41^-k(D) Z, because its least period d divides D, k(d)<=k(D), and repetitions multiply by an integer. Thus no proof of primitiveness of the periodic approximants is needed. Likewise the fixed value f(z) lies in the period-one grid, fixed independent of D. Any differences of two adjusted sums of periods ≤D lie in grid 41^-k(D) Z. Their minimum nonzero real magnitude is at least
    41^-k(D) >= 41^-1 exp[-P(D+1)].                      (3)
Multiplication by one fixed power of 41 in all denominators changes only the constant in (3).

## 2. Local analytic mixed-boundary segment with rate arbitrarily close to chi

Use analytic local stable and unstable manifolds at the hyperbolic fixed point (standard analytic stable manifold theorem for the real-analytic map, restricted locally to the analytic coordinate curves). Flatten both axes simultaneously by a local analytic coordinate chart, using the transverse tangent directions and the inverse function theorem. The restrictions along the two invariant axes are real analytic one-dimensional diffeomorphisms with positive multipliers a and a^-1. They may be linearized analytically near zero: for the stable contraction h(s)=a s+O(s²), the sequence a^-j h^j(s) converges normally in a sufficiently small complex disk, since choose a<eta<sqrt(a), ||h^j(s)||<=eta^j|s| and consecutive differences bounded C a^-j eta^{2j}|s|². Its derivative at zero equals 1, and its functional equation gives the claimed local analytic linearization; for the unstable axis use the contracting inverse restriction. Extend these independent changes in the two local coordinates. Thus in a small complex polydisk F has the exact form
    F(s,u)=(a s+s u A(s,u), a^-1 u+s u B(s,u)),          (4)
with A,B holomorphic bounded there: axis invariance and linearity imply divisibility of each nonlinear coordinate by both s and u. The same argument works with absolute multipliers in a signed convention; the actual selected fixed point has positive multipliers.

Choose once any kappa with a<kappa<1, and set chi'=-log kappa; choose sufficiently close to a so chi'>2P for part 2 (or chi'>P for part 1 only). For small delta>0 and every integer n>=1, prescribe mixed endpoints s_0=s, u_n=u with |s|,|u|<=delta. A unique nearby length n orbit segment is supplied by solving the exact recurrences (4) with these endpoints. Indeed with N_s=s u A, N_u=s u B write
    s_j = a^j s + sum_{i=0}^{j-1} a^{j-1-i} N_s(s_i,u_i),
    u_j = a^{n-j} u - sum_{i=j}^{n-1} a^{i-j+1} N_u(s_i,u_i).
On the space of finite complex sequences with sup norm, the right side maps the closed radius-2delta box to itself and is a contraction with Lipschitz constant <1/2, uniformly in n: nonlinearity is bounded C delta² and Lipschitz C delta, times geometric sum ≤(1-a)^-1, and delta may be chosen sufficiently small. This yields actual recurrences and fixed endpoints. Uniform contraction iteration in s,u gives holomorphic dependence on their open polydisk. Because the first and second coordinate recurrences in (4) are multiplicative in s and u, respectively, by shrinking delta further the exact solution obeys
    |s_j|<=delta kappa^j,   |u_j|<=delta kappa^{n-j}.
For the second, use |a^-1+s_j B|>=a^-1-C(2delta), whose positive reciprocal is ≤kappa. Therefore all products |s_j u_j|<=delta² kappa^n, and substitution into the geometric formulas gives
    s_j=a^j s+O(kappa^n),  u_j=a^{n-j}u+O(kappa^n)        (5)
uniformly all j,n,endpoints. Define endpoint maps S_n(s,u)=s_n, U_n(s,u)=u_0. They have sup O(kappa^n), and by Cauchy on a fixed smaller polydisk their first derivatives also O(kappa^n). The whole local-segment coordinates have derivatives uniformly bounded on that smaller polydisk by their uniform sup 2delta and fixed-radius Cauchy. Thus changing the mixed endpoints by O(epsilon) changes every segment point by O(epsilon), uniformly in its length. All real endpoint data give real orbit segments by uniqueness and conjugation symmetry.

For any real C² observable f, in these real coordinates and uniformly in the local segment,
    f(s_j,u_j) = f(a^j s,0)+f(0,a^{n-j}u)-f(0,0)
                   + O_f(kappa^n).                       (6)
Indeed the mixed difference is bounded by sup|partial_s partial_u f| times |s_j u_j| by the integral fundamental theorem in both variables, and (5) plus Lipschitz f handles the two axis comparisons. The use of two derivatives, rather than only Hölder estimates, permits the full product rate kappa^n rather than a half-length shadowing rate. Sum (6) over n local times to get O(n kappa^n) total error. This is why the grid threshold is the full hyperbolic exponent.

## 3. Single homoclinic excursion: exact stabilization

Let x_-=(0,u_*) on the local unstable axis and x_+=(s_*,0) on local stable, both inside the smaller coordinate chart, be two points of the chosen homoclinic orbit with x_+=H(x_-), H=F^ell for a fixed positive integer ell. Such a choice is possible for every homoclinic orbit by taking sufficiently remote past and future. The relevant finite iterate, between endpoint charts, is analytic on a small neighborhood of x_-. Transversality of stable and unstable manifolds of an Anosov diffeomorphism gives partial_u H_u(0,u_*) !=0. Indeed DH takes the initial unstable axial tangent to the unstable tangent at x_+, transverse to the stable axis there.

Close by a length n local segment from its stable-near endpoint to its unstable-near endpoint. Unknown mixed coordinates s,u solve
    H(S_n(s,u),u)=(s,U_n(s,u)).                           (7)
The limit n→infty has H(0,u)=(s,0), exact solution (s_*,u_*). Its Jacobian in (s,u) of the difference is [[-1, partial_u H_s],[0, partial_u H_u]], invertible. The finite equations are a C¹ O(kappa^n) perturb on a fixed neighborhood by §2. A quantitative local inverse argument gives for all sufficiently large n a solution with
    |s-s_*|+|u-u_*|<=C_H kappa^n.                         (8)
For clarity: fix the invertible limit Jacobian J, restrict to a small ball where J^-1 times the derivative of the limit difference is within 1/4 of I; the same within 1/2 for n large. Map parameters to themselves minus J^-1 times the finite difference. It contracts the ball and has displacement O(kappa^n) at the center, so its unique fixed point gives (8). Real data imply real solution. This forms an actual periodic orbit of total period n+ell, possibly repeated; no formal symbolic approximate orbit is substituted.

Write its adjusted action A_n=S_(n+ell) f(x_n)-(n+ell) f(z). Its finite excursion portion, starting at (S_n(s,u),u), differs from that of x_- by O(kappa^n), since H's finitely many intermediate iterates have bounded derivatives on a fixed neighborhood and (8),(5) hold. Its n local points have sum given by (6), and replacing s,u by s_*,u_* costs at most O(n kappa^n) (indeed geometric sum suffices). The two finite axial tails correspond exactly to forward iterates of x_+ and strictly backward iterates of x_- respectively; the missing tails beyond their finite lengths cost O(a^n) by exponential contraction and Lipschitz f. Together they and the finite excursion are precisely the absolutely convergent homoclinic action A_f(Gamma). Hence
    |A_n-A_f(Gamma)|<=C (n+1) kappa^n.                   (9)
This is a full-length exponential rate, with no unproved half-rate shadowing assertion.

By §1, A_n is in grid 41^-k(n+ell) Z. For two consecutive n its difference is in the finer grid of period n+ell+1 and by (9) has absolute magnitude <=C'(n+1) exp(-chi' n). If chi'>P this is, for all sufficiently large n, strictly smaller than the nonzero mesh bound (3) at D=n+ell+1, as ell fixed. Therefore A_(n+1)=A_n exactly for every sufficiently large consecutive n. Its limit (9) is A_f(Gamma), so the sequence is eventually identically that real 41-primary rational number. This establishes stabilization for every such excursion to z.

## 4. Two separated excursions: uniform estimates and arithmetic exact additivity

Take two fixed excursions H_i=F^ell_i mapping (0,u_i*) to (s_i*,0), i=1,2, as in §3. They can be the same excursion; transversality holds for each. For every sufficiently large integer L construct a genuine composite homoclinic orbit by taking its start on the unstable axis, following H_1, then a length L mixed local passage, then H_2, then remaining in the stable axis. Solve in the four unknowns s_1,u_1,s_2,u_2:
    H_1(0,u_1)=(s_1,U_L(s_1,u_2)),
    H_2(S_L(s_1,u_2),u_2)=(s_2,0).                     (10)
As L→infty this decouples into the two independent equations of §3, with invertible block-diagonal Jacobian at the reference four coordinates; its C¹ perturb is O(kappa^L). The same fixed-Jacobian contraction proof yields an exact real solution within O(kappa^L) of the reference four coordinates, uniformly L large. This defines Gamma_{1,2;L}, with exact past and future axial tails. Denote its action by A_L. The mixed local segment estimate (6) with length L and finite excursion endpoint errors O(kappa^L), together with the two axial tail comparisons, shows
    |A_L-A_f(Gamma_1)-A_f(Gamma_2)|
        <= C (L+1) kappa^L.                             (11)
To see the tail accounting explicitly: in the two original homoclinic actions take each fixed finite excursion and its two axial tails. In the composite the exterior tails are the unstable tail before H_1 and the stable tail after H_2; their small coordinate changes alter the infinite sums by O(kappa^L) because geometric decay makes them summable. The interior stable tail after H_1 and backward unstable tail before H_2 are paired by the local-segment formula (6); the lost portions beyond length L cost O(a^L). All shifts of fixed finite excursion points likewise cost O(kappa^L). Thus (11) depends only on the two fixed excursions, not on a growing derivative of F^(ell_1+ell_2+L).

We also need stabilization of A_L with a closing length n depending on L and a constant uniform in L; one must NOT apply (9) naively with the growing composite excursion treated as a single fixed iterate. Instead insert a second local passage of length n after H_2 and before H_1, and solve the four equations
    H_1(S_n(s_2,u_1),u_1)=(s_1,U_L(s_1,u_2)),
    H_2(S_L(s_1,u_2),u_2)=(s_2,U_n(s_2,u_1)).            (12)
At n,L→infty the same fixed block Jacobian is invertible. For all L,n large, the solution is within the same fixed neighborhood by C¹ errors O(kappa^L+kappa^n) and the uniform fixed-Jacobian contraction. Its parameter difference from (10) at the given L is O(kappa^n), uniformly in L: evaluate the finite-n fixed-point map at the open-composite fixed point, whose displacement is O(kappa^n) by §2, and divide by (1-contraction constant). This gives an actual closed periodic orbit of total period D=L+n+ell_1+ell_2.

Let A_{L,n} be its adjusted action (subtract D f(z)). The fixed excursions differ from the open composite by O(kappa^n). The local length-L segment changes in its mixed endpoints by O(kappa^n), so each of its points changes by O(kappa^n) uniformly in L by the uniform Cauchy derivative bound of §2 (not by iterating a potentially expanding error L times). Total first-segment error is O(L kappa^n). The new local length-n segment replaces the open composite's two exterior axial tails; its cost to compare their sum by (6), endpoint errors and geometric tail estimates is O((n+1) kappa^n). Therefore we have the needed uniform comparison
    |A_{L,n}-A_L| <= C (L+n+1) kappa^n
uniformly for all sufficiently large L and n.             (13)

By the grid constraint, A_{L,n} is in grid 41^-k(D) Z; successive n differences lie in the next finer grid with D+1. Since chi'>2P, choose a fixed real r with
    P/(chi'-P) < r < 1 .
For all sufficiently large L and every integer n>=ceil(r L), (13) bounds the successive action difference by C'(L+n+1)e^-chi' n, strictly below the nonzero mesh c e^-P(L+n+ell_1+ell_2+1) from (3): their ratio is bounded by a constant times (L+n+1) exp[P L-(chi'-P)n], tending uniformly to zero in that range because the chosen inequality in r is strict. Thus each of the sequences A_{L,n} is already exactly stabilized at n_0=ceil(r L) for such L. Its limit is A_L. Therefore A_L itself belongs to the explicit grid of period
    D_L=L+ceil(rL)+ell_1+ell_2,
with exponent ≤P(1+r)L+O(1) in the mesh estimate. The two individual homoclinic actions in (11) have fixed 41-primary denominators by §3, and these divide the finer grid for D_L for all large L. Hence the action difference in (11) is a rational-grid element with minimum nonzero magnitude at least c exp[-P(1+r)L]. Because chi'>2P>P(1+r), its absolute bound C(L+1)e^-chi' L is strictly smaller for large L. It MUST vanish exactly. This proves (2) for every integer L sufficiently large.

Scope and significance: the earlier protected-prefix comparison constrains arbitrary phases only at the denominator scale. For any comparison additionally generated by a single C² local observable on the native map, the arithmetic grid plus native dynamical exponent now forces exact homoclinic action equalities, including every pair of fixed homoclinic excursions at sufficiently long separation. The strict exponent chi_z>2P follows from the actual nonlinear fixed-point derivative and strict pressure convexity. No effective L threshold promised, no assertion that all such f are constant/cohomologically trivial, and no inference about the actual unweighted canonical BGS value. The proof is independent of all-twist K=1 constraints; both are separate restrictions on physically compatible rational phase comparisons.

**Independent audit requested:** actual chi>2P from noncohomology/strict pressure; analytic axes chart and contraction plus uniform holomorphic endpoint derivative; exact single-pulse periodic gluing and arithmetic grid for nonleast periods; two-pulse uniform mixed-boundary equations and difference estimate without derivative growth as L increases; actual denominator comparison r window; no full cohomology claim.
