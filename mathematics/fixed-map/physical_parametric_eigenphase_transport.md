# Gaussian eigenphase transport and stability of every fixed factorial order

**BGS-TRACE-416 (scoped).**

For odd N use the actual unitaries U_N(t)=exp(i t N A_N) M_N, where A_N=Op_N(g) is the native Hermitian Weyl quantization of the ordinary midpoint kick. Fix the literal coupling tau=10^-80. The comparison unitary below is precisely the same family at t=tau+delta_N. All constants are uniform on one fixed sufficiently small closed real interval J about tau, provided the whole parameter segment between the endpoints lies in J. Take N large enough that R≥1. This is a stability theorem for neighboring couplings and does not assume or prove a microscopic pair law at either endpoint.

Let R=floor(c log N) with fixed c>0 sufficiently small. Put b_N=|delta_N|N²/sqrt(R). The two multisets of phases in turns admit a global matching with microscopic circular displacements e_j equal to N times circle distance in turns. The reference occupancies v_i refer to the N half-open unit bins on the unfolded circle of length N, with any one fixed bin offset. If delta_N≠0, the matching obeys

    (1/N) sum_j exp[a(e_j/b_N)^2] <= C.                      (1)

Here a,C>0 are fixed on J. If delta_N=0 use the identity matching. In particular every fixed root-mean-power displacement is O(b_N). When b_N→0, the local weak point laws and ordinary factorial pair laws transfer under the sole reference-bin condition

    sup_N (1/N) sum_i v_i² sqrt(log(2+v_i)) < infinity.        (2)

For compact Lipschitz tests, the factorial pair discrepancy is O(b_N). The weak-law transfer needs no bin bound. Condition (2) is weaker than every uniform L^(2+epsilon) bin bound. The square-root logarithm is sharp among consequences of (1) alone: for every 0<=gamma<1/2 there exist simple comparison spectra satisfying (1) with b_N→0 and bounded reference average v_i²(log(2+v_i))^gamma but distinct limiting factorial pair statistics. The countermodels are not spectra claimed to arise from U_N(t).

## Uniform trace pressure for the generator

The native trigonometric g is real and has zero area mean, by its nonzero Fourier support. The area-preserving classical maps F_t in a small real interval J form a uniform smooth Anosov family; reduce J if necessary. A fixed mixing Markov code for F_tau is transported by structural conjugacy, from the [genuine primitive Bowen Markov code](physical_primitive_diagonal_phase_modulus_joint_20261208.md), distinct from the separate two-state Haar factor. The [common Hölder conjugacy and unstable potential](physical_edge_sine_variance.md) give continuous dependence in a fixed Hölder space, decreasing the exponent if necessary. Area is the geometric Gibbs equilibrium at each t, not a fixed Parry measure after perturbation. The simple Ruelle eigenvalue and geometric-potential spectral gap persist in that norm, so the normalized moment bounds are uniform on J. Specifically, for S_{R,t}=sum_{j=0}^{R-1}g∘F_t^j and real |z|≤z0 one has

    integral exp(z S_{R,t}) <= C0 exp(C0 z² R).              (3)

Indeed divide the Gibbs cylinder weights of the geometric potential with and without the real source tilt; uniform Gibbs constants and the source’s bounded cylinder variation give a bounded finite-word prefactor. The first derivative of the pressure is the area mean zero, and uniform analyticity on a fixed disk gives the bounded second-order remainder. The forward and inverse orbit sums have exactly the same area distribution by changing the initial point to the last point of the orbit segment, using area invariance.

Set H_{R,t}=sum_{j<R} U_N(t)^(-j) A_N U_N(t)^j. [Uniform logarithmic Egorov](marked_sparse_heisenberg_quantum_rate.md) for the smooth kick gives ||H_{R,t}-Op_N(S_{R,t})|| <= N^-1 exp(C1 R). For real bounded z the Duhamel comparison between exp(z Op_N(S)) and Op_N(exp(zS)), followed by the normalized trace formula, has absolute error O(N^-1 exp(C2 R)). To justify it directly, for 0≤s≤1 differentiate Op_N(exp(szS)) and use the smooth Weyl product estimate on S and exp(szS). Their fixed-order seminorms are both at most exp(C R) by the chain rule, since ||S||∞≤R||g||∞ and |z|≤z0. By the same Egorov estimate, ||Op_N(S_{R,t})||≤||H_{R,t}||+1≤R||A_N||+1 for large N. Thus Duhamel costs only another exp(C R) from the Hermitian generator; logarithmic c may be chosen once so every such error is O(N^-eta), uniformly in t and z. Combining with (3), for any fixed sufficiently small c, gives

    tr exp(z H_{R,t}) <= C exp(C z² R),    |z|≤z0.          (4)

Here tr=Tr/N. This uses the physical kick generator itself, not the Hermitian edge observable or a perturbative surrogate.

## From pressure to an untruncated matching of eigenphases

At each fixed N, analytic phase branches with normalized analytic eigenvectors can be chosen locally in the real parameter: choose a spectral cut off the finite spectrum at that point, form a local Hermitian logarithm, and use analytic one-parameter Hermitian diagonalization. A finite cover of the compact parameter interval and arbitrary matching of repeated phases at its partition endpoints produces globally matched continuous lifts theta_j(t), each piecewise analytic. No simplicity hypothesis is needed. Differentiating U_N(t) psi_j(t)=exp(2 pi i theta_j(t)) psi_j(t) on each piece gives exactly

    (2 pi/N) theta'_j(t)=<psi_j,A_N psi_j>
                       =<psi_j,H_{R,t} psi_j>/R.            (5)

The second equality uses eigenstate invariance at all R times, not an operator commutation assertion. Put xi_j(t)=sqrt(R)<psi_j,A_N psi_j>. By convexity in the spectral measure of H, and summing over the eigenbasis, (4) gives

    (1/N) sum_j exp(s xi_j(t)) <= C exp(C s²),
              |s|<=z0 sqrt(R).                             (6)

Also |xi_j(t)|≤K sqrt(R) uniformly, since the finite Fourier kick expression bounds ||A_N||≤K. Chernoff with s=lambda x for 0≤x≤K sqrt(R), choosing lambda≤min(z0/K,1/(2C)), gives two-sided Gaussian tails 2C exp(-lambda x²/2). Beyond K sqrt(R) the tail is zero. Integration furnishes a,c>0 independent of t,N with (1/N)sum_j exp(a xi_j(t)²)≤C. For the lifted endpoints, the microscopic displacements satisfy

    e_j/b_N <= (1/2pi)|delta_N|^-1 integral_path |xi_j(t)| dt.

Convex Jensen along the path followed by summation proves (1), with the harmless factor 2pi absorbed into a. Taking circle distances can only lower the left side. In particular (1) is global rather than a clipped echo estimate with a potentially exceptional moving rank.

## Square-root logarithmic bin condition and pair transfer

Let M_i be the uncentered circular interval maximal average of the reference occupancies. The greedy longest-first argument from the [factorial echo theorem](factorial_pair_echo_transfer.md) gives #{M>t}≤(6/t) sum_{v_i>t/2} v_i. For phi(t)=t² sqrt(log(2+t)), integrate phi'(t) against the distribution function; since phi'(t)/t≤C sqrt(log(2+t)),

    sum_i phi(M_i) <= C sum_i v_i ∫_0^(2v_i) phi'(t)/t dt
                    <= C' sum_i phi(v_i).

In particle coordinates, using v_i≤M_i gives the uniform bound on (1/N)sum_j M_{i(j)}sqrt(log(2+M_{i(j)})). Write x=e_j/b_N. Elementary Young-type inequality

    x y <= C_a exp(a x²) + C_a y sqrt(log(2+y)),   x,y≥0,

follows by splitting at x=sqrt((2/a)log(2+y)): below, the second term controls the product; above, y≤exp(a x²/2) and x exp(a x²/2)≤C_a exp(a x²). Apply (1), (2) to get (1/N)sum_j e_j M_{i(j)}=O(b_N)=o(1).

One obtains the stronger quantitative result directly, with no need to go through uniform integrability. For f compactly supported in [-K,K] and Lipschitz, match both spectra using (1) and write P for the normalized ordered pair statistic. For N>4K work with the circle of length N, extending f periodically; each term contains at most one nonzero lift. If a pair contributes a nonzero difference, either its source or its target circular separation is at most K. Charge both ordered contributions to the larger mover j (with an arbitrary tie rule). Its partner's reference point lies at circular distance at most K+2e_j from j's reference. The number of possible partners is at most C_K(1+e_j)M_{i(j)}, using the same circular interval estimate as in the factorial echo theorem. The periodized f is Lipschitz with its original constant on the circle, and a pair's contribution is bounded by C_f min(1,e_j), because moving both points changes the circular difference by distance at most 2e_j. Since min(1,e)(1+e)≤2e, summing over larger movers gives the linear stability estimate

    |P_U(f)-P_V(f)| <= (C_f/N) sum_j e_j M_{i(j)} = O_f(b_N).   (7)

This argument includes all rare motions, requires no spectral ordering or simplicity, and works even when a motion straddles the cut. For a test F∈C_c(R²) of both unfolded positions relative to a uniform origin, stationarity integrates F to the compactly supported single-difference test f_F(s)=∫F(x,x+s)dx, exactly for sufficiently large N (repeat images of the same original index then cannot contribute). Thus (7) holds also for compact Lipschitz F. To pass to arbitrary compact continuous tests, approximate uniformly by Lipschitz tests on a slightly larger common compact support; reference mass on that enlarged support is O(1) from the bin second moment, and target mass is O(1) by (7) with a Lipschitz cutoff equal to one there. The weak local point law already transfers without (2): a compact smooth single-position test has same-origin L¹ discrepancy O((1/N)sum_j e_j)=O(b_N) by translation and the derivative L¹ norm, and both laws have exact unit intensity.

The order b_N cannot be improved on all comparisons satisfying (1). For even N take alternating microscopic gaps 3/4,5/4, with one movable point in every two-site cell, and shift those points by b_N→0. All reference bins are uniformly bounded and (1) holds. Choose a smooth f supported in a small neighborhood of 3/4, equal to s−3/4 near 3/4. The only counted pairs are the selected positive neighbor gaps, whose normalized count is 1/2, so the change is exactly b_N/2 for all sufficiently large N. Odd N work as well by fixing the final unmatched site separately at a regular gap, leaving the same asymptotic ratio. This sharpness is for the class of comparisons satisfying (1), not for a spectral gap distribution claimed for the actual U_N(t).

## Sharpness of the logarithm for Gaussian transport: pair case

Fix 0<=gamma<1/2 and gamma<s<1/2, let w=(log N)^s, and b=floor(sqrt N). Start with a regular grid in microscopic coordinates. In the reference, leave integer sites b,...,N-1 fixed and put the first b particles at j w/b, 0≤j<b. For large N the modified bins have O(1+b/w) particles and number O(w), so their extra contribution to the spatial v²(log(2+v))^gamma moment is O((log N)^gamma/w)=o(1). The reference has the same grid weak and pair limits: its extra pair mass on a fixed difference support is O(b²/(Nw)+b/N), and only O(b+w+1) microscopic length of origin can detect any of the modifications. Move the b cloud points into a block of width N^-2 at zero, splitting them into distinct points. All other particles stay put. Their displacements are at most w+1, and with b_N=2(w+1)/sqrt(log N)→0 and a=1, the gauged exponential average is at most 1+(b/N)N^(1/4)≤2, i.e. (1). Yet the normalized pair mass for a continuous test supported in (-1/2,1/2), f(0)=1, tends to 1 instead of the reference's 0. Both spectra are simple. This disproves any logarithmic exponent below 1/2 under only a global Gaussian transport assumption, not under additional special dynamics.


## Full fixed-order factorial hierarchy

In fact let q≥2 be any fixed order. The exact replacement for (2) is

    sup_N (1/N) sum_i v_i^q [log(2+v_i)]^((q−1)/2) < infinity. (8)

Then differences of the full local q-th factorial moment measures, with all q ordered positions retained at a common uniform origin, tend to zero on every test in C_c(R^q). For every compact Lipschitz test the difference is O(b_N), and both the logarithmic exponent in (8) and this linear order are optimal for comparisons obeying (1) alone.

For a compact test F on q positions, integration over the uniform origin gives a compact relative kernel f_F(s_2,...,s_q)=∫F(x,x+s_2,...,x+s_q)dx. For large N the appropriate periodization is globally Lipschitz when F is. A nonzero source or target kernel means the corresponding q-tuple sits within a bounded microscopic circle diameter. Charge the change of each q-tuple to its largest mover j. All partner reference points are within K+2e_j of j's reference position. Up to constants depending on q and F, the number of ordered partners is bounded by [(1+e_j)M_{i(j)}]^(q−1); the difference per tuple is bounded by min(1,e_j). Thus the absolute test discrepancy is at most

    (C/N) sum_j [e_j+e_j^(q−1)] M_{i(j)}^(q−1).              (9)

For phi_q(y)=y^q [log(2+y)]^((q−1)/2), the same distribution-function proof applies, since phi_q'(t)/t≤C_q t^(q−2)[log(2+t)]^((q−1)/2). As v_i≤M_i, the spatial maximal bound implied by (8) also bounds the particle mean of M^(q−1)[log(2+M)]^((q−1)/2). For d=1 or d=q−1, split at x=sqrt((2/a)log(2+y^(q−1))) to see

    x^d y^(q−1) <= C exp(a x²) + C y^(q−1)[log(2+y)]^(d/2).

Use (1) with x=e_j/b_N, y=M_{i(j)}. This bounds (9) by C(b_N+b_N^(q−1))=O(b_N). For continuous tests, approximation is again valid since reference q-mass on compact windows is bounded by the bin q-moment, and target q-mass is bounded by the above estimate tested with a compact Lipschitz cutoff. All multiplicities, except the repeated-index exclusions required by factorial measures, are allowed.

To prove the reference exponent sharp for order q, replace the pair cloud by b=floor(N^(1/q)) particles in a microscopic width w=(log N)^s. For a proposed exponent gamma<(q−1)/2 choose gamma/(q−1)<s<1/2. The modified reference bin contribution is O(w^(1−q)(log N)^gamma)=o(1); reference shifted local q-tuple mass on any compact difference support is O(b(1+b/w)^(q−1)/N)=o(1). The reference points left on the grid change their own q-tuple statistic by O(b/N). Mixed cloud/grid tuples can only meet O(1) unaffected grid sites by the seam, hence have the same o(1) bound. Collapse the cloud into distinct width-N^-2 points. With b_N=2(w+1)/sqrt(log N), the exponential average from (1) is bounded by 1+(b/N)N^(1/4)≤2, whereas b(b−1)···(b−q+1)/N→1. A fixed continuous relative test equal to one at zero, supported where every offset lies in (-1/2,1/2), detects this entire excess and no ordinary grid tuples. By choosing a smooth integrable origin cutoff of integral one this relative test is also a full-local q-position test.

The linear rate is optimal for each fixed q even with uniformly bounded bins. Use microscopic cells of length q with q distinct phases at offsets 0,1/(4q),..., (q−1)/(4q) per cell, ignoring at most q−1 residual grid phases at a distant endpoint if N is not divisible by q. Shift only the last phase of each full cell by b_N. Take a smooth relative test supported in a product of disjoint tiny intervals about offsets j/(4q), j=1,...,q−1, and equal to the last offset minus (q−1)/(4q) near that vector. Only the canonical ordered tuple anchored at the first phase in each cell is counted, and it contributes b_N after, zero before. Thus the difference is asymptotic to b_N/q even for smooth compact tests. The residual grid points can be kept outside the interval of other cells' cluster tests, or omitted by restricting to N divisible by q. Such comparisons again illustrate the abstract thresholds, not example spectra asserted to come from the physical unitary family.

## Explicit diagonalization route at crossings

For completeness the local analytic diagonalization used in (5) is elementary in one real parameter. First split distinct eigenvalues at the base point by their analytic Riesz projections, and choose analytic orthonormal frames in the images by projecting a fixed frame and multiplying by its analytic inverse square-root Gram matrix. On an unresolved block subtract all scalar Taylor terms through the first nonscalar coefficient and divide by the corresponding parameter power. The result is analytic, Hermitian for real parameter and has a nonscalar Hermitian value at the base point. It therefore splits into strictly smaller spectral blocks by the same Riesz procedure. If no nonscalar coefficient appears, the entire analytic block is scalar. Induction on dimension finishes. Applying this to a Hermitian logarithm is valid because the chosen spectral cut avoids the whole spectrum on a small parameter neighborhood.
