# Local SU(3) star ⇒ all-matrix Lie completion at subpower cost without projector accessibility

**Scope.** General deterministic additive test theorem. For genuine rank-three local su(3) star orbits, the native one-copy tangent uncertainty gap and broad first-design suffice to exclude an extensive degree-two common-horizontal frame. Unlike the rank-one projector theorem, no individual rank-one projector Ward is assumed: only traceless local matrix units and diagonal differences. The actual extraction of such local stars with polynomially small average normalized Ward from literal Wilson curvature remains open. Test labels are auxiliary and all physical slots always use the same gate.

## 1. Setup and exact row Lie filter

Use the balanced complex-linear derivative J of `general_rank_one_markov_Lie_completion.md` with fixed s slots, passive reference, ||J(B)||≤s||B||op, J([A,B])=[J(A),J(B)]. Fix unit Ψ. Let g be a test-label law μ on orthonormal ordered triples u_1(g),u_2(g),u_3(g) in H=C^N. Every index i has first-design, E P_{u_i}=I/N. Let P_g=sum_i P_{u_i}. Assume uniform tangent uncertainty for each index's ray distribution: for traceless complex X,

    E_g(||X u_i||²−|u_i* X u_i|²) ≥ κ tr_N X*X,   κ≥N^{-o(1)}.

For every g define the nonnegative local energy ζ(g) as sum of squared J-costs on normalized √N local su(3) generators: all offdiag √N |u_i><u_j| and the differences √N(P_{u_i}−P_{u_j}), i≠j. Assume e=E ζ(g) is power-small in N. No P_{u_i} itself is assumed additively observable.

For any chosen u in a triple u,v,w take unnormalized D=(P_u−P_v)+7(P_u−P_w). Its eigenvalues on u,v,w, and their complement are (8,−1,−7,0). The ad_D eigenvalues are the scalar differences of these four numbers. The three values (8,9,15) occur precisely on all maps from u-perpendicular to u, and nowhere else. Choose once and for all scalar Lagrange polynomial p on the finite difference set, with p=1 on (8,9,15), p=0 elsewhere (in particular p(0)=0). Exact normal spectral calculus gives the following **Lie-polynomial row extraction**, not multiplication by a generally inaccessible projector:

    ℛ_u(B):=p(ad_D)B=P_u B(I−P_u).                         (1)

Write E_{u,v}=|u><v| and R_{u,v}=ℛ_u(E_{u,v})=E_{u,v}−<v,u>P_u. Thus R is trace-zero, rank≤1, op≤1. For a normalized matrix B of op≤C√N (e.g. all subsequent edges), expansion of iterated commutators and p(0)=0 gives pointwise

    ||J(ℛ_u(B))Ψ|| ≤ C_s (||J(B)Ψ||+√ζ(g)),                (2)

where g is the triple containing u: each term in ad_{J(D)}^j J(B) with at least one right D uses ||J(B)||≤Cs√N and ||J(D)Ψ||≤C√(ζ(g)/N); the all-left term uses bounded ||J(D)||. Degree and all coefficients are absolute since s fixed. This is precisely why three orthogonal directions are used: the opposite su(2) weights alone cannot isolate a single row from the pseudoreal paired complement.

## 2. First transition: weighted row extraction with full 1/N gain

Draw independent triples g,h and choose fixed indices u=u_i(g), a=u_j(h), b=u_l(h) with l≠j. Take normalized B=√N E_{a,b} (a local generator of h). The same expansion of (1) gives **stronger averaged bound**

    E_{g,h} ||J(ℛ_u(B))Ψ||² ≤ C_s e/N.                   (3)

Indeed E_g J(D)^2≤C_s/N I because E P_{u_i}=I/N and D² is fixed combination of the three orthogonal projections. For a term all D on the left of J(B), use J(D)^p op bound for p−1 factors and average J(D)^2 on J(B)Ψ, independent h. For terms with at least one D on the right, condition on g, use uniformly bounded left D powers, E_h J(B)*J(B)≤s² I by the first-design of a,b (Cauchy over slots; opposite slots use transposes of BB*,B*B), then bound the remaining right D action by C||J(D)Ψ||. This is O(e/N) after average. Every expansion term has at least one D since p(0)=0. Repeated D's use conditioning, not fictional independent copies. The finitely many coefficients and squared triangle prove (3).

Since ℛ_u(B)=√N <u,a> R_{u,b}, (3) means the normalized row W_{u,b}=√N R_{u,b} has avg squared Ward ≤C_s e under the weighted edge measure N|<u,a>|² μ(dg)μ(dh). The weight is a probability for each fixed i,j (row AND column integral one by first-design). To cover all neighboring triples, select i,j uniformly in {1,2,3}² and use their associated weight. The resulting triple transition kernel is symmetric and stationary:

    K(g,dh)=(N/9) Tr(P_g P_h) μ(dh).                      (4)

No overlap division is taken; (3) implies the weighted result directly. Both possible targets b in h other than a are available at the same bound, by summing their two positive errors.

## 3. Complete all neighboring row endpoints by local operations

The missing row from u to the chosen a can be recovered using either other b in h. Exact identity (row projection of a bracket) is

    ℛ_u([R_{u,b}, E_{b,a}])=(1−|<u,b>|²) R_{u,a}−<a,u><u,b> R_{u,b}.       (5)

Choose one b among the two orthogonal alternatives with |<u,b>|²≤1/2. Then (5) solves for R_{u,a} with scalar coefficient bounded ≤2; no near-zero overlap divisor. Applying J to (5) after √N normalization, a bracket of normalized row and normalized local edge divided by √N has pointwise cost ≤C_s(sum of their norm defects), since their op norms≤√N. The outer row filter uses (2) and adds C_s√ζ(g). Selection of b costs at most the sum of two candidate errors. This obtains all three rows from u to the triple h at squared cost C_s (the two initial rows' squared cost + ζ(g)+ζ(h)).

For another source v in g (v⊥u), exact identity is

    ℛ_v([E_{v,u}, R_{u,w}])=R_{v,w}−<w,u> E_{v,u}.        (6)

Direct products use u⊥v; R_v=P_v•(I−P_v). The same normalization estimate gives every row from g to h. Thus if A(g,h)=Σ_{i,j} ||J(√N R_{u_i(g),u_j(h)})Ψ||², one has

    E_{g~μ,h~K(g,.)} A(g,h) ≤ C_s e.                     (7)

All local generator costs average to e under the stationary marginals, and random index selection with overlap likelihood is harmless by finite summation. The row endpoints need not be physically read or prepared; they are algebraic test matrices.

## 4. Balanced composition along a stationary triple chain

For any u,v,w (not necessarily orthogonal), write c=<v,u>, d=<w,v>, k=<w,u>, a=|c|². Exact products yield

    R_{u,v} R_{v,w}=(1−a)(E_{u,w}−d E_{u,v}),
    R_{v,w} R_{u,v}=(k−dc)(P_v−c E_{v,u}),
    ℛ_u([R_{u,v},R_{v,w}])=(1−a) R_{u,w}−[(1−a)d+(k−dc)<u,v>] R_{u,v}.   (8)

The coefficient in square brackets has modulus≤3. For any midpoint triple and source u, at least one of its three vertices v has |<u,v>|²≤1/3. Use that v in (8) and divide by 1−a≥2/3. All incoming and outgoing row edges are tracked, so the chosen midpoint contributes no more than those nonnegative total squared costs. The normalized bracket divided √N has bounded pointwise cost as before, and row filtering costs (2) at the source. Thus pointwise for any triples g,h,k,

    A(g,k) ≤ C_s (A(g,h)+A(h,k)+ζ(g)).                  (9)

This is not a probabilistic independence assertion; it is a deterministic Lie construction and energy inequality. Along a stationary K-path g_0,...,g_m, any subpath of length j has the stationary law, regardless of correlation across its midpoint. Take middle index floor(m/2); with (7) and stationarity, recurrence E_m≤C_s(E_floor+E_ceil+e) yields E_m≤C'_s (m+1)^p e by balanced depth O(log m), p absolute depending only s. No exponential-in-m loss.

## 5. Spectral gap and endpoint covariance, including inaccessible diagonal correction

With H real or complex matrix ordinary Frobenius space, K in (4) is Gram operator of S=(N/9) E |P_g)(P_g|, rank≤N². Its scalar eigenvector has eigenvalue 1. The uncertainty and first-design premise for each index imply for any traceless complex X,

    (X,SX)=N E|Tr(P_g X)/3|²≤ (N/3) Σ_i E|u_i* X u_i|² ≤(1−κ)||X||F².

Thus K has spectral gap κ, and stationary endpoints after m steps have density K^m relative to μ×μ differing from 1 in L² norm ≤N(1−κ)^m (hence same L¹ bound). Since A(g,h)≤9s²N, independent endpoint average is at most C_s (m+1)^p e+C_s N²(1−κ)^m. With m=ceil((D+3)log N/κ)=N^{o(1)}, fixed D large, first term preserves any fixed power-small e and second is N^{-D}.

Now choose fixed indices u=u_1(g),w=u_1(h) independently. The difference between the normalized full matrix unit and rows is √N <w,u>P_u. **No projector accessibility is needed at all:** exact first-design of w and independent g,h give

    E_{g,h} ||J(√N <w,u>P_u)Ψ||² = E_g||J(P_u)Ψ||²≤s²/N,

by vector Cauchy and first-design of u. Thus independent endpoint full matrix unit cost is o(1). Their covariance is exactly I/N² in tr_N Hilbert space, and the same Haar-logarithm Lie Casimir gap of rank-one theorem §4 forces Ψ to be o(1) from the collective SU(N) invariant sector. For actual base-integrated orthonormal frame degree two, rank 2 per fibre gives r_frame≤2+o(1) by projection trace; in particular this excludes a native extensive frame. These conclusions are conditional on true averaged SU(3) accessibility, not proven for original D_R.

## 6. Approximate first-design

For each index suppose E P_{u_i} differs from I/N in op by ≤q with Nq=o(κ) and arbitrary fixed polynomial precision. Define r(g)=(N/9) Tr(P_g E P_h)∈1±Nq, Z=E r, π=r μ/Z and K(g,dh)=(N/9)Tr(P_g P_h)μ(dh)/r(g). Then station π and reversibility exact; first-edge law on indices i,j differs only by normalization Z, still the weighted independent-label law. Conditioning in (3) uses E D²≤C(1/N+q), E B*B etc≤C(1+Nq), and local energies under π comparable. Gram S=(N/9) E |P_g)(P_g|/r(g), fixes E P_g=3I/N+E_0, ||E_0||op≤3q. Orthogonal complement of this vector has scalar component norm≤Nq times ordinary HS norm; the same scalar L² triangle and r(g) bounds give gap ≥κ−O(Nq)≥κ/2. Endpoint first-design under π is comparable in positive order to I/N with relative error O(Nq), enough for both inaccessible diagonal correction (O(1/N)) and sharp Casimir lower. Base-dependent triple fields allowed if same q,κ and integrated e power-small; all drift is actual winding test rotations, not independent evaluation of physical shores. The need to extract and rotate these normalized local matrices with small average Ward remains a substantive native prerequisite.
