# A positive-measure family of actual moving trapped-center logarithmic contraction gates

**Registry:** BGS-TRACE-1268.

**Theorem.** Let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) and let \(P_{\rm G}\) be the literal hard Green total aperture of radius \(C_{\rm G}\tau\) in the physical adapted norm, with \(240\le C_{\rm G}\le10^6\). Let \(\mathcal R_\chi\) be the actual conjugated parallelogram relation, with alternating signs, and let \(\nu_\chi\) be its invariant probability measure obtained from Haar on three independent bare two-torus labels. For every fixed \(\varepsilon_0>0\), for all sufficiently large N there is a set of centers \(\mathcal G_N\subset\mathcal R_\chi\) of \(\nu_\chi\)-measure at least \(1/4-\varepsilon_0\), uniformly separated from the two pair loci by a sufficiently small fixed macro separation (depending on \(\varepsilon_0\)). At each such center one can choose actual moving orthogonal local distance-squared spectral projectors along its four physical orbits, with a central localization of position/momentum radii \(\sqrt h\,e^{O(\sqrt{\log N})}\) in each leg, widening exponentially to a small fixed radius, and two integer endpoints \(L_+,L_-\asymp\log N\), both \(\log(1/h)/(2\bar f)+O(\sqrt{\log N})\), such that the exact chronological quantum product from the negative end to the positive end, including each moving projector and P_G at both ends, has norm at most
\[
                          \sqrt{1-c(1+\log N)^{-3}} .        \tag{1}
\]
Here \(\bar f>0\) is the Haar mean of actual unstable log expansion in bare conjugacy coordinates. The constant c is fixed uniformly over these centers. The central projectors may be replaced by exact projectors contained in \(P_{\rm G}\), without changing the estimate except for its constant.

Moreover if \(\beta>0\) is any Hölder exponent of the actual inverse conjugacy \(\chi^{-1}\) (one may take any proved such exponent), then for every fixed \(0<\zeta<1/2\), the span of the central localized subspaces over a finite set of these individually contracting monitored gates has dimension at least \(c_{\zeta,\varepsilon_0}N^{(3-6\zeta)\beta}\), also with the central projectors replaced by their exact P_G versions. This is a rank lower bound for the union of selected subspaces and a positive-measure statement about **Haar-induced classical trapped centers**, not an operator contraction of a coherent sum over those centers, nor a statement assigning Haar mass to arbitrary quantum states. No full unmarked higher-tensor moment or BGS conclusion is asserted.

## 1. The four expansion processes have a nondegenerate diagonal functional CLT

Use the physical map G in the state-map orientation, conjugate by the actual near-identity structural conjugacy \(\chi\) to the corresponding bare S (or its inverse; use one orientation throughout). The established literal hyperbolic cone estimates imply positively oriented unit vectors \(e_u(x),e_s(x)\) in the unstable/stable bundles, uniformly close to the two bare directions. Choose orientations so \(d(x)=\omega(e_u(x),e_s(x))>0\), bounded away from zero. The bundles, hence the expansion multipliers, are Hölder continuous; G is analytic and uniformly hyperbolic. We have
\[
    DG(x)e_u(x)=\Lambda_u(x)e_u(Gx),\quad
    DG(x)e_s(x)=\Lambda_s(x)e_s(Gx),\quad
    5<\Lambda_u(x),\ \Lambda_s(x)^{-1}<7
\]
with the intended two-sided bounds \(5<\Lambda_u(x)<7\), \(5<\Lambda_s(x)^{-1}<7\) (the actual perturbation of the bare map is tiny in C¹). All logarithmic increments in these directions are bounded above and bounded strictly away from zero.

Write \(f(z)=\log\Lambda_u(\chi z)\), a real Hölder function on the bare torus, and \(\bar f=\int f\,dz\). This function is **not** cohomologous to a constant: its values at the four bare fixed corners are the logarithms of the four pairwise distinct actual unstable multipliers (native_tensor_trapped_parallelogram_noncommuting_approximants_criterion §2 and the exact rail coefficients in TRACE1095). At a fixed point the value of any continuous coboundary is zero. Therefore its classical asymptotic variance \(\sigma²\) for the mixing cat and its Haar equilibrium measure is strictly positive. Here we use the usual variance/coboundary theorem for Hölder observables of a mixing hyperbolic basic set and equilibrium state (symbolic Ruelle proof in Parry–Pollicott, *Zeta functions and the periodic orbit structure of hyperbolic dynamics*, Astérisque 187–188 (1990), [variance theorem around p. 67](https://numdam.org/item/AST_1990__187-188__1_0.pdf), Proposition 4.12); a zero variance forces all periodic orbit averages equal. This also follows from the standard Markov coding and Hölder Livšic criterion. Haar for the cat is its maximal entropy equilibrium state; the product cat on three copies is again a mixing Anosov system with Haar maximal entropy equilibrium.

Let \(z_1,z_2,z_3\) be the Haar-independent bare coordinates; put \(z_4=z_1-z_2+z_3\) mod integers. Each pair of these four torus coordinates is Haar-independent: if one is z4 and one of z1,z2,z3, condition on that chosen coordinate and at least one independent other coordinate, whose coefficient in z4 is ±1; joint Haar follows. Their entire trajectories as two processes are independent since the individual trajectories are measurable functions of the respective initial coordinates. Consequently for distinct i,k and *all* integer time lags,
\[
 \int(f(z_i)-\bar f)(f(S^j z_k)-\bar f)\,d\nu_0=0 .
\]
Under the product cat on the three independent coordinates the four-vector of centered functions is Hölder. Its asymptotic covariance matrix is exactly \(\sigma² I_4\), by summing the absolutely summable lag covariances. The vector functional CLT for Hölder observables of a mixing Axiom A system with Hölder equilibrium state applies: see Melbourne–Nicol, *A vector-valued almost sure invariance principle for hyperbolic dynamical systems*, Ann. Probab. 37 (2009), 478–505, [arXiv:math/0606535](https://arxiv.org/abs/math/0606535), Theorem 1.3 (the ASIP implies functional CLT). Thus the four-vector centered partial sums, divided by \(\sqrt L\), converges as a process on every fixed compact positive time interval to four independent Brownian coordinates of variance rate \(\sigma²\). The joint limit of past and future increments about time 0 is likewise the two-sided Brownian law: by stationarity, blocks from -2L to 2L have the distribution of forward blocks from 0 to 4L, and centering the path at the middle time gives independent past and future Brownian increments. This avoids a separate assumption of independence of adjoining deterministic blocks in the finite system.

For the physical orbit of leg i define its forward and backward growing action logs
\[
 a_i^+(j)=\sum_{k=0}^{j-1}\log\Lambda_u(G^k x_i),\qquad
 a_i^-(j)=\sum_{k=-j}^{-1}[-\log\Lambda_s(G^k x_i)],
                                \quad x_i=\chi z_i.
\]
Because G is symplectic,
\(\Lambda_u(x)\Lambda_s(x)d(Gx)=d(x)\). It follows exactly that
\[
 a_i^-(j)=\sum_{k=-j}^{-1}f(S^k z_i)+\log d(x_i)-\log d(G^{-j}x_i).
\]
The last two terms have a uniform bounded difference. Therefore the same functional CLT and modulus hold for the backward stable growing logs, with mean \(\bar f\), and jointly with the forward unstable logs. All increments lie in [log5,log7].

Fix a sufficiently large numerical \(C_*=1000\) and a small fixed \(r_*=10^{-48}\) for the physical moment radius (the constants separation below is important). Set \(A_N=\log(r_*/(C_*\sqrt h))\) and \(L=\lfloor A_N/\bar f\rfloor\). At time L, consider the event that the **same** one of the four legs i_* exceeds each other leg in both a^+(L) and a^-(L) by at least \(b\sqrt L\), and that every one of those eight logs differs from \(L\bar f\) by at most \(M\sqrt L\). The limiting law of these eight centered normalized variables is two independent four-vectors of independent nondegenerate normals. A unique maximum exists almost surely in each vector, and the probability that their maximizing indices coincide is \(4(1/4)^2=1/4\). Taking b>0 sufficiently small and M sufficiently large makes the probability of the strict-margin, bounded-tail event exceed \(1/4-\varepsilon_0/3\); continuity of the Gaussian law at these inequalities and joint convergence give the same lower bound up to another arbitrarily small error for large N.

On this event choose \(L_\nu\) to be the first j≥0 with \(a_{i_*}^\nu(j)\ge A_N\). Positivity and boundedness of increments give
\[
     |L_\nu-L|\le C_M\sqrt L,\qquad
     A_N\le a_{i_*}^\nu(L_\nu)\le A_N+\log7.              \tag{2}
\]
Moreover for each fixed C the functional CLT, tightness and continuity of Brownian paths give
\[
  \max_{|j-L|\le C\sqrt L}
      |(a_i^\nu(j)-j\bar f)-(a_i^\nu(L)-L\bar f)|
                                  =o_{\rm prob}(\sqrt L)
]
jointly for all i,ν. In fact in the rescaled time of that functional CLT the interval has length O(L^{-1/2})→0, so tight uniform moduli of continuity imply the displayed bound. The bounded backward coboundary is harmless. Discard a set of measure o(1) where the maximum exceeds (b/4)\sqrt L. On the retained event,
\[
          a_{i_*}^\nu(L_\nu)-a_i^\nu(L_\nu)
                                   \ge(b/2)\sqrt L,quad i\ne i_*,
             \qquad a_i^\nu(L_\nu)=A_N+O_M(\sqrt L).       \tag{3}
\]
Finally pair loci have zero measure under the Haar triple measure, hence arbitrarily small fixed neighborhoods of them have arbitrarily small measure, also in the physical conjugacy image. Delete such neighborhoods, with total measure <\(\varepsilon_0/3\). With initial margin choices this gives the stated good set \(\mathcal G_N\) of measure ≥1/4−ε0 and fixed macro separation. This is an actual quantitative measure property of the fixed map, but its onset can depend on its tiny nonzero variance.

## 2. Moving physical coordinate projectors and exact true one-step estimates

We generalize the elementary monitored fixed quadruple proof in native_fixed_quadruple_local_monitored_logarithmic_escape.md §§1–4. At each physical center \(x_{i,j}^\nu=G^{\nu j}x_i\), let \(X_{i,j}^\nu\) denote the two actual selfadjoint sine-coordinate Weyl multipliers centered there, and \(D_{i,j}^\nu\) the positive sum of the two cosine defects centered there. These use arbitrary real shift phases, not rounded centers, and preserve every exact Weyl commutation relation; factors belonging to distinct endpoints commute. For fixed j center values may vary with N but all underlying sine/cosine functions and shifts have bounded smooth/analytic norms uniformly.

For a real smooth physical symbol vanishing to second order at a center, the quadratic estimate (1) of that monitored proof applies uniformly with these centers, since unitary phase shifts of the Weyl generators leave all its algebraic constants unchanged. Thus
\[
 \begin{split}
 Q_N^{-\nu}X_{i,j+1}^\nu Q_N^\nu
     &= DG^\nu(x_{i,j}^\nu) X_{i,j}^\nu+\mathcal E_{i,j}^\nu,
     &\|\mathcal E_{i,j}^\nu v\|&\le C_1(\|D_{i,j}^\nu v\|+h\|v\|),\\
 \|D_{i,j+1}^\nu Q_N^\nu v\|
     &\le C_1(\|D_{i,j}^\nu v\|+h\|v\|).
 \end{split}                                               \tag{4}
\]
These follow from exact one-step finite Weyl Egorov and quadratic division, since on the physical orbit the shifted symbols vanish at the preceding center and their linear derivatives match the displayed actual derivative. No growing-time Egorov is used. The estimates and numerical margins from the cited monitored proof remain uniform over all physical centers: its fixed complex strip of width 10^-4 controls G and its inverse and the shifted trigonometric symbols by the same uniform bounds; the derivative matrix at any center remains within the same uniform bare cone margin. Thus the same deliberately broad \(C_1<10^{38}\) can be used, and the ensuing moment constant below is at most \(10^{42}\).

For each good center and each leg set
\[
  r_{i,0}=\frac{r_*}{\max(e^{a_i^+(L_+)},e^{a_i^-(L_-)})},
  \qquad r_{i,j}^\nu=r_{i,0}\,e^{a_i^\nu(j)},\qquad
  \mathcal P_j^\nu=\prod_i1_{[0,(r_{i,j}^\nu)^2]}(D_{i,j}^\nu).
\]
At j=0 both families give the same projector \(\mathcal P_0\). By (2),(3), all initial radii satisfy
\[
       C_*\sqrt h/7\le r_{i,0}\le C\sqrt h e^{C_M\sqrt L},
       \quad r_{i,L_\nu}^\nu\le r_*,\quad
       r_{i,j+1}^\nu/r_{i,j}^\nu\in[5,7].                  \tag{5}
\]
In particular every radius is ≥\sqrt h and the initial radii tend uniformly to zero. These moving localizations are exact finite spectral projections; their mutual commutation across different clock dates is not assumed.

One has the elementary derivative product bound
\[
 \|DG^{\nu(j-k)}(x_{i,k}^\nu)\|
                     \le C_M' e^{a_i^\nu(j)-a_i^\nu(k)},\quad j\ge k.
\]
Indeed decompose into the oriented actual unstable/stable lines at the initial endpoint, transported to the corresponding lines at the final endpoint. Their angles are uniformly separated and their unit-length expansion products are the displayed one for the expanding line and a contracting product for the other line. The cone estimates close to the bare matrix allow \(C_M'<10\). This replaces the fixed matrix power in the prior proof.

For any unit \(\psi\in\operatorname{Ran}\mathcal P_0\), define the actual monitored states \(v_0^\nu=\psi,\ v_j^\nu=\mathcal P_j^\nu Q_N^\nu v_{j-1}^\nu\), discarded components \(e_j^\nu=(I-\mathcal P_j^\nu)Q_N^\nu v_{j-1}^\nu\), loss masses \(\delta_j^\nu=\|e_j^\nu\|²\). Orthogonality telescopes those losses. By (4), because \(D_{i,j}^\nu\) commutes with \(\mathcal P_j^\nu\), \(\|D_{i,j}^\nu e_j^\nu\|\le C(r_{i,j-1}^\nu)^2\); the sine-coordinate bound and Cauchy–Schwarz give
\(\|X_{i,j}^\nu e_j^\nu\|\le C r_{i,j}^\nu(\delta_j^\nu)^{1/4}\).
The exact recursion
\[
 X_{i,j}^\nu v_j^\nu =
 Q_N^\nu[DG^\nu(x_{i,j-1}^\nu)X_{i,j-1}^\nu v_{j-1}^\nu
                + \mathcal E_{i,j-1}^\nu v_{j-1}^\nu]-X_{i,j}^\nu e_j^\nu
\]
has no projector commutator. Iterate it, with the just-proved derivative product bound and the radii ratios (5). At the endpoint this gives
\[
 \|X_{i,L_\nu}^\nu v_{L_\nu}^\nu
             -Q_N^{\nu L_\nu}DG^{\nu L_\nu}(x_i)X_{i,0}\psi\|
  \le C_2\left[r_*²+
        r_*L_\nu^{3/4}\left(\sum_{j=1}^{L_\nu}\delta_j^\nu\right)^{1/4}\right].
                                                               \tag{6}
\]
Indeed a quadratic error at j-1 is at most C r_{i,j-1}², multiplied by a matrix product bounded by C r_{i,L_\nu}/r_{i,j}; the geometric sum is O(r_*²), while the discarded-coordinate term loses only C r_* (δ_j)^{1/4}. Summing fourth roots gives the factor L_ν^{3/4}. All constants remain the same numerical broad ones from the prior monitored proof since the derivative product constant is bounded and geometric ratios ≥5. The proof treats the actual projected evolution, not a free substitute.

## 3. End total apertures and initial noncommuting directions

Put \(\delta_{\rm end}^\nu=\|(I-P_{\rm G})v_{L_\nu}^\nu\|²\), \(\Delta_\nu=\sum_j\delta_j^\nu+\delta_{\rm end}^\nu\). Every center orbit in \(\mathcal R_\chi\) has physical total chord of adapted size <104τ at all dates by the exact near-identity Green bound (native_low_total_tensor_logarithmic_singular_obstruction §4). At each endpoint use the global total sine multipliers **centered at that endpoint's center total** (a small real representative), followed by the fixed bare eigenrows \(\ell_u,\ell_s\), normalized with positive determinant one and bounded norm. Their norms on \(P_{\rm G}\) are ≤\(C_{\rm ap}\tau\) with \(C_{\rm ap}<10^{10}\), since the physical aperture radius is ≤10^6τ and the center total is <104τ. These multipliers are exact quantum diagonal total-residue observables. Their symbols differ from the sum of the four individual centered sine coordinates with the same eigenrow only by a smooth function vanishing to second order at the joint center: values and first derivatives match exactly because the total sine has been centered at the actual endpoint. The uniform four-factor quadratic estimate bounds that difference on \(v_{L_\nu}^\nu\) by C r_*².

Define the true initial-coordinate selfadjoint combinations, with ε_i alternating signs,
\[
        A=\sum_i\epsilon_i\ell_u DG^{L_+}(x_i)X_{i,0},\qquad
        B=\sum_i\epsilon_i\ell_s DG^{-L_-}(x_i)X_{i,0}.
\]
Using unitarity in (6) and the endpoint total-multiplier estimate gives the exact norms
\[
 \begin{split}
 \|A\psi\|&\le C_{\rm ap}\tau+C_3[r_*²+r_*L_+^{3/4}\Delta_+^{1/4}+\sqrt{\Delta_+}],\\
 \|B\psi\|&\le C_{\rm ap}\tau+C_3[r_*²+r_*L_-^{3/4}\Delta_-^{1/4}+\sqrt{\Delta_-}].
 \end{split}                                               \tag{7}
\]
As in the preceding monitored proof the small aperture coefficient is kept separate from the coarse moment constant \(C_3<10^{42}\): it is simply the exact diagonal total sine norm on the final P_G. This separation allows the fixed numerical r_* and the literal τ.

The initial sine-coordinate commutator in one leg is the exact leading \(i\epsilon_i h\) times its local cosine product plus O(h²), uniformly in the center. The cosine product minus 1 vanishes quadratically there, so its expectation differs from 1 by \(O(r_{i,0}²+h)\) on \(\mathcal P_0\); all initial radii tend uniformly to zero by (5). The cross-leg operators commute. Write \(d_i^*=\det(\ell_u DG^{L_+}(x_i),\ell_s DG^{-L_-}(x_i))\). Decompose the first row into the covectors dual to the actual expanding and contracting unit directions at x_i, and likewise the second row. The first row has expanding component exactly \(e^{a_i^+(L_+)}\ell_u(e_u(x_{i,L_+}^+))\); the second has expanding (backward stable) component exactly \(e^{a_i^-(L_-)}\ell_s(e_s(x_{i,L_-}^-))\). These two scalar projection factors are bounded below and above by positive constants independent of the centers, since all bundles are uniformly close to the bare directions and the eigenrows are consistently oriented. The dual covector determinant is positive and bounded above/below due to the bounded angle. The other term in their determinant uses two contracting components and has size \(O(5^{-(L_++L_-)})\). Consequently
\[
    d_i^*=c_i e^{a_i^+(L_+)+a_i^-(L_-)}+O(5^{-(L_++L_-)}),
                                \quad 0<c_0\le c_i\le C_0,
	tag{8}
\]
with uniform constants (one can take c0>1/2 versus the normalized bare determinant, by the tiny C¹ perturbation). The fixed initial sine commutator error multiplied by these row norms is \(o(h) e^{a_i^+(L_+)+a_i^-(L_-)}\) uniformly by (5); no differentiated long-time symbol is involved.

For i_* the same winner at both endpoints, (3) makes the sum of the other three leading quantities exponentially smaller in \(\sqrt L\). Taking absolute value to account for the alternating sign of i_*, (8) and (2) yield
\[
 \big|\langle i^{-1}[A,B]\psi,\psi\rangle\big|
        \ge c_* h e^{a_{i_*}^+(L_+)+a_{i_*}^-(L_-)}
        \ge c_* r_*²/C_*²                                  \tag{9}
\]
for all large N, uniformly in good centers and unit central states, with e.g. c_*=1/4. The usual exact operator Cauchy/Robertson inequality bounds the left side by \(2\|A\psi\|\|B\psi\|\). If \(\Delta_++\Delta_-\le c_4(1+L)^{-3}\) for a sufficiently small fixed c4, (7) contradicts (9). Namely \(C_3r_*²/r_*\le10^{-6}\), \(C_{\rm ap}\tau/r_*\le10^{-22}\), both much below \(\sqrt{c_*/2}/C_*\) with C_*=1000. As \(L_\nu\le C L\), choose c4 small to make each of the two loss terms in (7), after dividing by r_*, as small as desired (including the endpoint square root since r_* is fixed). Hence \(\Delta_++\Delta_-\ge c_4(1+L)^{-3}\).

Let \(B_\nu=P_{\rm G}\mathcal P_{L_\nu}^\nu Q_N^\nu\mathcal P_{L_\nu-1}^\nu\cdots Q_N^\nu\mathcal P_0\). Its squared norm deficit on unit central states is exactly \(\Delta_\nu\), by orthogonal monitored chronology. The physical forward product from the negative endpoint to the positive endpoint is \(B_+ B_-^*\). The same normalized central-vector argument as in the prior monitored proof applies also for unequal endpoint lengths: for any unit input g set a=\(\|B_-^*g\|\); when a>1/\sqrt2 use \(\psi=B_-^*g/a\), with \(\|B_-\psi\|\ge a\). Then \(1-\|B_+B_-^*g\|²\ge a²(\Delta_++\Delta_-)\), and for smaller a the norm bound is immediate. This proves (1) uniformly, with the stated lengths since L∼log(1/h)/(2\bar f).

We may also put the central localization exactly inside P_G. Choose a smooth nonnegative total-symbol q equal to one on a slightly larger adapted ball than 104τ and supported strictly within the aperture radius ≥240τ, with 0≤q≤1. Its quantization is diagonal and ≤P_G. At every initial good center the joint symbol 1−q vanishes on an open neighborhood of that center, hence to second order; the uniform four-leg quadratic estimate on \(\mathcal P_0\) gives
\[
       \|(I-P_G)\mathcal P_0\|²\le C_\tau\sum_i(r_{i,0}²+h)
                                         =h^{1-o(1)}.
\]
Thus \(P_G\) maps the central range injectively into P_G with Gram I+O(h^{1-o(1)}). Its polar normalization supplies a new orthogonal projection E_0≤P_G of the same rank, with \(\|E_0-\mathcal P_0\|=O(h^{1/2-o(1)})\) (compare the normalized inclusion isometries). Replacing the central projector in the single chronological product by E_0 changes norm by at most this projection difference because every factor contracts. This is smaller than the log^-3 deficit, proving the exact central P_G version as well.

## 4. Many separated good centers and rank of the union of their central gates

Let \(\beta>0\) be any Hölder exponent of \(\chi^{-1}\). A physical ball of radius d in the product eight-dimensional torus, intersected with \(\mathcal R_\chi\), has \(\nu_\chi\)-mass at most \(C d^{6\beta}\). Indeed if the center lies in the relation (otherwise enlarge the ball by factor two about one relation point), then each of the three independent physical coordinates within d implies its bare preimage lies in a torus ball of radius \(C d^\beta\) by the Hölder inverse. The Haar product probability is bounded by product of their three two-dimensional areas. This bound needs no absolute continuity of the conjugacy image. For \(d_N=h^{1/2-\zeta}\), \(0<\zeta<1/2\), choose a maximal d_N-separated finite set of centers in \(\mathcal G_N\). Such a set exists by finite ambient packing, or greedy selection until no further point remains. Its d_N-balls cover the good set. For \(\varepsilon_0<1/4\), the count M_N is therefore at least \(c d_N^{-6\beta}\); a trivial ambient disjoint-ball packing gives the polynomial upper bound \(M_N\le C d_N^{-8}\). (If ε0≥1/4 use a smaller ε0 for this rank statement.)

At each selected center choose nearest grid Weyl coordinates and their four-factor normalized periodized Gaussian coherent vector \(\Gamma_j\). The actual Gaussian overlap estimate of native_tensor_macro_trapped_coherent_strip_avoidance, equation (3), gives \(|\langle\Gamma_j,\Gamma_k\rangle|\le C\exp(-c N d_N²)\) for distinct separated centers, after bounded rounding (O(1/N)\ll d_N\). At least one coordinate leg is separated by a fixed multiple of d_N in centered torus distance. By the polynomial upper count and \(N d_N²\asymp h^{-2\zeta}\), the Gram matrix of these vectors has operator norm at most 1+o(1) by its absolute row/column sums. Equivalently this family has a uniform Bessel bound tending to one.

At each center the coherent expectation of each centered D_i is ≤C h with a fixed universal numerical C, by its exact position and momentum Gaussian second moments, also at arbitrary nearest-rounded centers. (For instance bounding each cosine defect by 2π² times squared circle distance and using the periodized Gaussian sums, C<100 suffices.) The initial radii in (5) are at least C_*√h/7, with C_*=1000. The commuting product projector \(\mathcal P_{0,j}\) therefore satisfies \(\|(I-\mathcal P_{0,j})\Gamma_j\|²\le 4 C\cdot49/C_*²<1/2\) by the spectral Markov bound and union bound. The same mass bound up to o(1) holds for E_{0,j}≤P_G by the just-proved projector closeness. Let V_N be the linear span of all these central ranges (initial or exact P_G versions), and Π its orthogonal projection. Since \(\|\Pi\Gamma_j\|²\ge1/2-o(1)\), the Bessel bound gives
\[
       (1+o(1))\operatorname{rank}\Pi\ ge\
       \sum_{j=1}^{M_N}\|\Pi\Gamma_j\|²
              \ge c M_N\ge c' N^{(3-6\zeta)\beta}.
\]
This does not require the spectral localization subspaces for different centers to be mutually orthogonal. It gives the claimed rank lower bound of their span without inferring coherent block contraction over that span. The orbit-dependent monitoring, times and projections cannot simply be combined as a partition of arbitrary states. In particular this is genuine positive measure of classical trapped centers with tested quantum gates and a large dimension of their union, not a proof of access of the complete coherent tensor transfer to those gates.


## 5. Exact Gaussian variance verification on the actual trapped pressure equilibrium; robust block occurrence

The primary ASIP theorem used in §1 is Melbourne–Nicol, Ann. Probab. 37 (2009), DOI 10.1214/08-AOP410, Theorem 1.3 (PDF page 2, [primary text](https://projecteuclid.org/journals/annals-of-probability/volume-37/issue-2/A-vector-valued-almost-sure-invariance-principle-for-hyperbolic-dynamical/10.1214/08-AOP410.pdf#page=2)): a mean-zero Hölder vector observable on a uniformly hyperbolic basic set with Hölder equilibrium measure obeys ASIP with error exponent \((2d+3)/(4d+7)+\epsilon\). For d=4 this is \(11/23+\epsilon<1/2\) with sufficiently small ε, giving the desired functional CLT. The source for variance zero iff constant cohomology is Parry–Pollicott, Astérisque 187–188 (1990), Proposition 4.12, printed p.62, [PDF page 67](https://numdam.org/item/AST_1990__187-188__1_0.pdf#page=67), verified in the primary theorem text. For a Hölder lift to the finite-to-one two-sided Markov coding, every physical fixed point has a periodic coded preimage because the shift permutes its finite fibre, so distinct physical fixed values do indeed exclude constant cohomology and zero variance in that theorem.

The good-center measure theorem also holds for the natural **trapped half-unstable-pressure Gibbs measure** on \(\mathcal R_\chi\), not only its Haar-induced maximal entropy measure. On bare triple coordinates choose the equilibrium measure m of the mixing product cat for the real Hölder potential \(\varphi=-\tfrac12\sum_{i=1}^4 f(z_i)\). This is exactly the half-unstable log-Jacobian potential restricted to the trapped relation, up to any harmless metric coboundary. More generally the argument holds for any Hölder equilibrium potential invariant under the group of permutations of the four slots preserving the signed relation (possibly reversing all signs). That group acts transitively, and the resulting commuting automorphisms on bare triple labels preserve this potential. The unique mixing equilibrium measure therefore has identical means \(\bar f_m\) for the four functions and is invariant under these permutations. Pairwise independence need no longer hold, so do not assert diagonal covariance. Instead the limiting covariance is strictly positive definite for **every** full-support equilibrium measure of a Hölder potential on the triple cat. Indeed if a nonzero coefficient vector c had zero variance, the variance-coboundary theorem forces \(\sum_i c_i f(z_i)\) to be constant-cohomologous. Evaluate at fixed bare quadruples in the relation, with the four corner labels represented as two-torsion. All four labels equal to a corner a gives value \((\sum_i c_i)f(a)\); varying a (distinct fixed values) forces \(\sum_i c_i=0\) and the coboundary constant zero. Put two equal corners a on one pair and another corner b on the complementary pair. All three pair partitions satisfy the signed parallelogram on two-torsion. Their values force \(c_1+c_2=c_1+c_3=c_1+c_4=0\), since \(f(a)\ne f(b)\). Together with their total sum zero, all c_i=0, a contradiction. Thus the four-dimensional Gaussian has no ties almost surely. Transitive symmetry makes each index a winner with probability exactly 1/4. Past/future increments are independent in the functional Gaussian limit exactly as in §1 (no need to assume independence of the four coordinates within a Gaussian vector). Consequently the same-index winning probability is again 1/4, and the entire stopping-time gate argument yields good-center m-measure ≥1/4−ε0. All four pair-loci are null for this Gibbs measure: they are proper invariant closed subsets, and the mixing equilibrium measure is ergodic and full-support, so neither invariant subset has full measure. Their neighborhoods have arbitrarily small mass. The Haar-specific packing exponent from §4 is not automatically a ball estimate for other Gibbs measures; that rank bound is asserted there for Haar and not transferred without a separate dimension argument.

Here is also a useful block-occurrence statement (on this specified Gibbs measure or Haar). One may choose a robust **inner** collection of Markov cylinders determining good centers on a window of length O(log N). To see this use the fixed-time good Gaussian event in §1 with a stronger strict margin, e.g. gaps ≥2b√L, centered values ≤M√L; use in addition the centered increment modulus bound ≤(b/4)√L over the deterministic window |j−L|≤C_M√L, which holds outside a set of measure o(1) by the functional CLT. Choose also an interior macro-separation margin away from the pair loci. These stronger requirements can be chosen to have measure ≥1/4−ε0/2 (enlarge M, shrink b and separation). In a finite two-sided Markov coding of the product cat, the physical observable f and pair-separation tests have exponentially decreasing Hölder cylinder variations. Fix the symbolic letters over the whole deterministic past/future window |j|≤L+C_M√L plus C' log L on both edges. Then each needed centered sum (length O(L)) changes by at most \(C L\theta^{C'\log L}=o(1)\) within a cylinder, for C' sufficiently large; the Hölder physical separation variations also tend to zero. Select cylinders that intersect the stronger strict-margin set. Their union has at least that measure, and on every coded trajectory in that union the weakened margins of §1, hence the whole actual moving-center monitored gate, hold for large N. This gives a good-word event with fixed positive Gibbs probability p0 and window length W_N=O(log N), including exact stopping lengths constructed inside the window rather than prescribing them symbolically. Standard mixing Markov coding can be taken for the mixing product cat, using an irreducible primitive component with the equilibrium measure.

The Gibbs property and primitivity now give a consecutive **conditional lower** bound with fixed intervening bridge length g. More explicitly for any two admissible cylinders A and B, with their finite word lengths, choose a connecting word of a fixed length g (possible by primitivity). The Gibbs cylinder estimate for the concatenated word, bounded bridge potential and the uniform bounded distortion of Birkhoff sums on matching cylinders imply
\[
       m(A\cap \sigma^{-(|A|+g)} B)\ge c_G m(A)m(B)
\]
with c_G>0 independent of the two words and their lengths. This lower bound extends by summing disjoint cylinders to arbitrary unions of words of fixed lengths. Observe the good-word event in successive disjoint windows of length W_N separated by g. Conditional on any previously observed finite word prefix, the probability of the next good-word event is at least p=c_G p0>0, by applying the preceding cylinder bound and summing the good words; conditioning merely on the previous success/failure events follows by averaging full-prefix conditionals. For K consecutive sampled windows, the probability of no hits is at most (1−p)^K. More generally if X_j are their success indicators, iteration of \(\mathbb E(e^{-sX_j}\mid\text{earlier})\le1-p+pe^{-s}\) yields \(\Pr(\sum X_j\le pK/2)\le e^{-c_p K}\) for sufficiently small fixed s>0 by Chernoff. Hence in a classical segment of length m≫log N there are at least c m/log N such **disjoint good monitored-center windows** except on Gibbs probability \(e^{-c' m/\log N}\). This applies to the actual trapped half-pressure Gibbs as defined above, not to arbitrary invariant measures on the relation.

The cylinder statement also gives a classical pressure avoidance bound for these N-dependent forbidden words: by the Gibbs cylinder comparison, the sum of exponentiated potentials over admissible length-m words with no good windows is \(\le C e^{mP(\varphi)-c m/\log N}\), using a fixed sampled-window phase and complete words extending all sampled windows. This is a proved reduction of classical Gibbs-weighted avoidance, not a quantum trace bound. The actual local quantum estimate applies only with its own moving projectors. No mechanism yet establishes a quantum decomposition using these cylinder labels at all dates without coherent interference. In particular classical typical occurrence does not alone multiply the quantum gate-loss factors or establish a uniform spectral gap.
