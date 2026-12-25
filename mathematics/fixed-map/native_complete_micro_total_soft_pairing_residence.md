# Complete microscopic-total positive soft pairing residence, without the hard union Gram

**Registry:** BGS-TRACE-1282.

**Theorem.** For any fixed sufficiently small \(\delta>0\), put \(r=N^{1/2+\delta}\). There is a fixed \(a>0\) such that the following holds uniformly for \(R\le N^a\). Let P be any exact orthogonal centered total-Weyl-label projector supported on \(|w|\le R\); it may be the usual ball/square or its exact bare-conjugated image, and need not be the whole bandwidth. Use the literal bare-conjugated strobe \(\widetilde Q_N=D_AT_K\), and the exact right-swap S commuting with P and this strobe. Choose a smooth paired diagonal profile
\[
 \theta_A(v_1,v_2)=\tfrac\pi2 p(v_1/r)p(v_2/r),\qquad
  a_A=\sin\theta_A,\qquad c_A=\cos\theta_A ,
\]
where p is a fixed smooth even bump with values in [0,1], equal to one in a fixed small inner ball and zero outside a fixed compact ball (shrink it to fit both hard paired supports at radius r in the adapted norm). These functions are sampled with actual centered labels. Put \(b_A=S a_A S\), \(c_B=S c_A S\), and the exact positive contraction
\[
                  H=a_A^2+c_A b_A^2 c_A,
       \qquad I-H=c_A c_B^2 c_A .
\]
Then for every unit \(\psi\in P\),
\[
           \boxed{\ \langle\psi,(I-H)\psi\rangle
                  =\|c_B c_A\psi\|²=\|c_A S c_A\psi\|²
                  \le C\|(I-P)\widetilde Q_N\psi\|²+O(N^{-c_*})\ }       \tag{1}
\]
with fixed \(c_*>0\) (depending on the chosen δ,a), uniformly over the **entire** microscopic total subspace. No shell/relative restriction, Gram synthesis, or condition on residence in a prior pairing aperture is imposed. This proves the missing near-unit soft union residence needed in the separate Gram-free restricted-intertwining proof. No statement about hard union, broad Green, or unmarked native statistic follows from (1) alone.

Use the exact ordinary centered right-swap formula at each w,
\[
            S_w=J_w M_w^*\mathcal F_J M_w J_w,quad
           M_w(u)=e([w,u]/(2N)),\quad
           \mathcal F_J(u',u)=N^{-1}e([u,u']/N),
\]
with exact sign J_w=1 when w−u is in the ordinary centered lift. The finite symplectic Fourier is selfadjoint unitary. All diagonal label functions commute with J_w,M_w. We use only the already independently audited polynomial local-density both-near and macro one-near inequalities, and their positive output double-dyadic operator summation as in the polynomial radial slab proof; we spell out the additional central/macro and exact hard-covariance details needed globally.

## 1. Exact ordinary Fourier commutators and reduction to one-label profiles

On every centered total block in P, (v_1=u,v_2=w-u\bmod N). The even smooth p has ordinary centered compact support (O(r)\ll N), and its smooth periodic extension in the label has derivatives (O(1/r)) uniformly. Therefore
\[
         \|c_A-C\|_{\mathrm{ran}P}\le C R/r,
      \qquad C(u)=\cos\big(\tfrac\pi2 p(u/r)^2\big).
\]
This is the mean-value bound between (p((w-u)_c/r)) and (p(u/r)) on the actual cyclic group, using evenness and total smallness. The same holds for the swap conjugates since S preserves P. All factors contract. Thus replacing the two c_A occurrences in the norm in (1) by C costs (O(R/r)) in squared norm, and the target becomes
\[
              \|\widetilde C\,C\psi\|²
                      =\langle\psi,C\widetilde C^2 C\psi\rangle,
                \qquad \widetilde C=S C S .
\]
The label profile C is 0 on a fixed inner radius (c r), 1 outside (C r), smooth, and (1-C) is compact relative to r. We work with this exact one-label profile for the coverage estimate, then restore the actual both-label profile by the just-proved bound. The contraction and support of the true both-label profile are required by the separate soft-pair intertwining argument.

Here is the useful **global commutator** fact. For any smooth ordinary centered radial label profile f of scale t with fixed derivatives (O_k(t^{-k})) and any smooth swap-conjugated profile (SgS) of scale r, with g either a fixed compact rescaled bump or its constant complement, one has
\[
                      \|[f,SgS]\|\le C N/(rt).           \tag{2}
\]
Indeed in each w block
\[
             (SgS)_w=J_w M_w^*\mathcal F_J g\mathcal F_J^*M_w J_w.
\]
Since f commutes with the exact diagonal signs and modulations, its commutator norm is that with the middle ordinary relative Fourier multiplier. Its ordinary absolute first shift moment is (O(N/r)), by rescaled smooth Fourier transforms and a scaled Riemann sum, including exact discrete aliases by summing the ordinary coefficients. For every integer cyclic shift l, the f difference is at most (C|l|/t) by the mean value bound on the smooth periodic label profile. Summing gives (2). It is a **global** estimate, not a central no-seam approximation. It applies also with the roles of the two pairings interchanged by exact unitary conjugation. In particular all smooth original/swap profiles used below at scales (ge cr) have mutual commutator of size (O(N/r²)=O(N^{-2\delta})). If one scale is (O(N)) the bound is even smaller.

## 2. Full central-relative/high-other-separation estimate by actual dyadic positive sums

Choose a fixed sufficiently small (mu(u/N)\in[0,1]), equal to one in a fixed central ball and supported in a ball of radius (c_0 N) with c_0 sufficiently small for the uniform effective-coordinate charts. Write (mu) for its exact diagonal multiplier. We first prove
\[
              \|\widetilde C\,\mu C\psi\|²
                                   \le C\ell+O(N^{-c_1}),             \tag{3}
\]
where (ell=\|(I-P)\widetilde Q_N\psi\|²). This is uniform on **arbitrary P input** and not just states initially in the central annulus.

Choose a smooth squared dyadic relative partition (sum_j p_j(u)^2=1) on the support of (mu C), with radii (r_j=2^j r) and finitely many boundary enlargements, fixed rescaled annular profiles and bounded spatial overlap. Thus (c r\le r_j\le C c_0 N), their count (O(\log N)). Put (d_j(u)=p_j(u)\mu(u) C(u)). Their supports are fixed comparable (r_j)-annuli and their fixed rescaled smooth derivatives are uniform: the C transition only matters at scales comparable to r, and the μ transition only at scales comparable to c_0N. One may enlarge the fixed relative profile rails and choose c_0 accordingly. Since all these factors commute as diagonal labels, (2) gives, by the summed partition commutator,
\[
 \big|\langle\mu C\psi,\widetilde C^2\mu C\psi\rangle
              -\sum_j\langle d_j\psi,\widetilde C^2d_j\psi\rangle\big|
                   \le C\sum_j N/(r r_j)\le C' N/r².         \tag{4}
\]
Here the square partition equals identity on the left-localized input; the difference identity is (sum_j p_j[widetilde C²,p_j]) together with that equality. Norm sums use the geometric relative scales, not a factor of total dimension.

On each such d_j support both end coordinates of the kernel are central (w≤R≪N). Hence J_w=1 there. We compare the exact quadratic form of (widetilde C²) to the ordinary relative Fourier multiplier
\[
                           G_r(b)=C(N J b)^2
\]
with orientation sign harmless because the profile p is even. This test is between zero and one, zero for |b|≤cr/N, one beyond Cr/N; the low-part (1-G_r) is supported in the fixed small central physical-dual chart. The actual finite Fourier coefficients of its low-part have absolute first shift moment (O(N/r)) and a tail beyond a fixed small multiple of N of size (O_A(N^{-A})) for every A, because r grows as a power of N. For these ordinary central shifts l the exact M_w chirp modification is multiplication of the coefficient by (e(\pm[w,l]/(2N))), with no wrap because both end labels in the sandwich are central and the significant shifts are shorter than a fixed small fraction of N. Its difference from one costs (C R |l|/N); the already described Fourier tail bounds all omitted ordinary aliases by arbitrary inverse power even after any unit phases. Consequently
\[
   \left|\langle d_j\psi,\widetilde C^2 d_j\psi\rangle
       -\langle\psi,d_j G_r(\widehat b)d_j\psi\rangle\right|
                                 le C R/r+O_A(N^{-A}) .       \tag{5}
\]
This is an exact sandwich comparison using the real half-chirp, **not** a rounding on an input of macroscopic support (which could give a nonvanishing error). The estimate is per-w op norm, so no factor from the total w count. Summed error (O((\log N)R/r)) is inverse-power small for our bandwidth.

For each j cover the physical center complement (|b|\ge cr/N), which contains the support of (G_r(b)), by dyadic small center annular tests at scales (\beta_k\ge c r/N) up through a fixed β_0, and one remaining fixed macro-center separation test. Their nonnegative sum is pointwise ≥(G_r); profiles may be widened by fixed constants for complete coverage of the transition. The smallest genuine both-near product scale is (L_{jk}=r_j\beta_k\ge c r²/N\asymp N^{2\delta}). Choose (a>0) small enough that every (R\le N^a) obeys the polynomial local-density guards (R\le L_{jk}^{\gamma_*}) and (c L_{jk}\max(R,R_0)^{-D_*}\gg R), and the corresponding single-near macro guards at (r_j\ge cr). All symbol, input total cutoff, and output value-one guard constants are the fixed constants of those independently audited theorems. Their whole support is in the small physical relative chart (r_j/N\le Cc_0), including the case of a fixed small physical relative radius; those proofs are uniform in this closed small η interval. There is no restriction that the entire input lie in any one such shell because the polynomial estimate applies to compact positive joint input tests.

Apply the polynomial local-density proof to the true joint tests (d_j(u)^2 s(b/\beta_k)) (and its macro counterpart (d_j^2 s_\infty(b))). It gives the genuine positive output AW loss expectation ≥one half of the joint input AW mass, minus (O(L_{jk}^{-1/4})) (macro (O(r_j^{-1/4}))). The finite input AW-to-sandwich comparison from the polynomial radial slab proof applies uniformly to (d_j^2): the relative Fourier moments at β_k and the fixed rescaled spatial derivatives control its elementary midpoint/shift sandwich error (O(L_{jk}^{-1/2})); macro comparison costs (O(r_j^{-1/2})). Thus these are true estimates of (langle\psi,d_j S_{jk}(\widehat b)d_j\psi\rangle) with exact sampled Fourier multipliers.

We recall why all the positive output losses sum to at most a constant times the **same actual total loss**, not their number times it. In the both-near effective coordinates ((u,w)), literal fixed τ uniformly moves the two normalized relative and center annuli only by a small fixed amount. Choose an enlarged smooth relative profile (chi_j) with bounded dyadic radial overlap and enlarged Fourier center profile (Phi_{jk}) with bounded dyadic overlap at each j. The positive output loss is bounded pointwise by (chi_j(u)^2\Phi_{jk}(b)V_{jk}(w)), with (V_{jk}) the smooth outside-total output mask. The exact squeezed AW factorizes its total label factor from the relative frame. Its relative AW-to-sandwich comparison gives operator upper (chi_j\Phi_{jk}(\widehat b)\chi_j V+O(L_{jk}^{-1/4})I), where (V=I-D_A^*P D_A): the exact inverse-bare P labels are all within a fixed multiple of R, hence in the output inside-mask value-one region under the guard. No commutation of spatial and Fourier profiles is assumed; at fixed j sum the bounded center overlap between the two spatial sandwich factors, then sum (chi_j²le C). The macro center loss is bounded analogously by (chi_j(u)^2 V) plus error (O(r_j^{-1/4})), with its original per-label squeezed frame diagonal smoothing. This is precisely the full positive double-dyadic output sum of the radial slab theorem, now beginning at the polynomial large product (r²/N). The total error is inverse-power small: each j has geometric L^{-1/4} sum from (L_{jk}\ge c r r_j/N), and the sum over j is geometric or at worst O(log N) times its minimum inverse-power bound. Thus
\[
       \sum_{j,k}\langle\psi,d_j S_{jk}d_j\psi\rangle
          +\sum_j\langle\psi,d_j S_{\infty}d_j\psi\rangle
                        \le C\langle T_K\psi,V T_K\psi\rangle
                                  +O(N^{-c_2})
                         =C\ell+O(N^{-c_2}) .
\]
Dominating (G_r) pointwise by the nonnegative center-cover sum gives (3) from (4),(5). This proof controls all central radial components simultaneously, not an assumption that the whole input has a low relative radius.

## 3. Exact macro split and global coverage

Let (
u(u/N)) be a smooth complementary profile so (mu²+\nu²=1) identically, with (
u=0) on a fixed smaller central ball and (
u=1) outside the support of μ. Such profiles may be taken as cosine and sine of the same smooth angular parameter. Then (
u C=
u) for large N because C equals one outside radius O(r)=o(N). Put (mu_B=S\mu S,\nu_B=S\nu S). All the original-label functions (C,\mu,\nu) commute among themselves and their three swapped counterparts commute among themselves. **Between** these families each commutator is (O(N/r²)) by (2) (macro functions cost even less). Hence reordering any fixed product of these bounded functions changes its ordinary op norm by (O(N/r²)), uniformly globally, regardless of the actual seam signs.

Expand the target (C\widetilde C² C) using the exact partitions (mu²+\nu²=1) and (mu_B²+\nu_B²=1) on the ν piece. With the preceding fixed-product commutator error it is the sum of the following three expectations:
* (\langle\mu C\psi,\widetilde C²\mu C\psi\rangle), the central-A term of (3).
* The macro-A/central-B term, equal up to (O(N/r²)) to (\|\nu C\mu_B\widetilde C\psi\|²), which is ≤(\|C\mu_B\widetilde C\psi\|²) since ν contracts and commutes with C. By exact swap unitarity this equals (\|\widetilde C\mu C S\psi\|²), the first bound for the swapped input. This input is still in P, with the same ℓ because S commutes with both the actual map and P.
* The macro-macro term, equal up to the same error to (\langle\psi,\nu²\nu_B²\psi\rangle), since C and \(\widetilde C\) are one on their respective macro-label supports.

For the last term use only fixed physical symbols. The smooth macro label profile (
u(u/N)^2) is exactly the genuine diagonal Weyl quantization of its fixed smooth even physical chord function in the centered physical torus (ordinary quarter-turn/norm conventions adjusted). The other is its exact swapped physical chord quantization by physical endpoint-permutation covariance; both compact smoothing transitions are at fixed physical scale. Ordinary fixed-symbol Weyl product calculus and exact physical coherent AW comparison therefore express their product expectation as the positive AW expectation of the joint macro separation symbol, up to (O(N^{-1/2})) in op norm. It is supported where both pairing physical chord distances are bounded away from zero. The polynomial physical macro local-density theorem applies to this joint test with fixed separation (in the actual small input total condition the other pairing chord and center separation differ by the small total; this harmless fixed margin is as in the previous closing argument). With (R\le N^a) sufficiently small polynomial, its output radius (cN\mathfrak r^{-D}\) contains inverse-bare P in its value-one region. Thus this macro-macro positive expectation is also ≤(C\ell+O(N^{-c_3})).

Combining the three terms and restoring the actual both-chord profile error (O(R/r)) from §1 gives (1), with a fixed positive c_* after decreasing a if necessary. All its error margins are compatible: δ>0 fixed small, r²/N=N^{2δ}, r=o(N), choose a such that (a<1/2+\delta), the two polynomial local-density guard exponents at minimum (N^{2\delta}) dominate a, the single-near macro guard at r and the physical macro guard at N likewise hold. The summed one-step errors and commutators are then inverse-power small. This establishes true **soft OR residence** for every unit near-total micro input, not merely a lower bound on the sum of the two pairing projection expectations. In particular arbitrary coherence between high A and high B is handled by the exact smooth noncommuting product and commutator, rather than by inserting hard A removal into a Fourier localization argument.

## Part II: exact smooth OR Gram-free intertwining and full algebraic count

**Proposed bridge theorem (conditional only on the indicated residence inequality).** Let \(Q=\widetilde Q_N=D_A T_K\) be the actual bare-conjugated native tensor strobe; all statements equally hold for the ordinary strobe with its exact conjugated masks. Put \(C=P_R QP_R\), the *complete* hard microscopic total compression, with \(R=o(r)\) (polylogarithmic or sufficiently small polynomial as needed for the residence inequality). Fix \(r=N^p\) with \(p=0.53\) (a smaller fixed \(p>1/2\) also works). Define a smooth pair radius cutoff \(a\) as follows. In actual ordinary individual Weyl labels \(v_1,v_2\), choose a fixed smooth real radial-transition function \(t(v_1/r,v_2/r)\) valued in \([0,\pi/2]\), zero when both labels are in a fixed inner ball and equal to \(\pi/2\) when either label is outside a fixed larger ball. It is constant on inner and outer neighborhoods, so use its exact sampled periodically extended form in centered labels, with no seam issue for the cutoff support. Set
\[
        a=\cos t,\qquad c=\sin t,\qquad g=1-c,
        \qquad b=S a S,\qquad H=a^2+c b^2 c .
\]
Here the same letters denote the actual diagonal finite functions and \(S=\mathcal S_R\) the exact right swap. Thus \(a,c,g\) are smooth at the transition, \(a,g\) supported in an actual hard pair aperture A of radius \(C_0r\), \(b\) supported in \(B=SAS\), \(c=I-g\). For example t can be an appropriate fixed smooth function of the sum of squared normalized labels, flat at the inner and outer radii; this guarantees \(c=\sqrt{1-a^2}\) is smooth, unlike taking a square root of an arbitrary bump. One has the exact positive contraction \(H\), since
\[
               I-H=c(I-b^2)c \ \ge0 .
\]

Assume the following **one-step whole-sphere residence inequality** on unit \(\psi\in P_R\):
\[
               \langle\psi,(I-H)\psi\rangle
                              \le C_0'\|(I-P_R)Q\psi\|^2+O(N^{-\beta})
                                                                  \tag{1}
\]
for some fixed \(\beta>0\), uniformly over these inputs. Equivalently its left side is \(\|c S c\psi\|^2\), by exact \(S^2=I\) and \(1-b^2=S c^2 S\). Then for every fixed \(0<a_0<1\), the **complete microscopic total compression C**, with no relative pair or radial monitoring at intermediate dates, has exactly two algebraic eigenvalues in \(|z|\ge1-N^{-a_0}\) for all sufficiently large N, its exact two invariant directions at 1. Consequently at m∼N its complete signed trace equals \(2+O(N^4 e^{-c' N^{1-a_0}})\).

The proof below has no hard synthesis Gram inverse. The genuinely additional input (1), which is being pursued separately by double-scale positive phase-space estimates, is the only new assumption. In particular this note alone does NOT assert complete microscopic rank two. It proves the needed exact algebraic extension of the audited polynomial positive pair-OR theorem, including smooth rather than hard cutoff and arbitrary whole C-invariant near-unit subspace.

### 1. True short-log free escape for smooth left/right pair cross blocks

The independently reviewed alternate classical bandlimited theorem native_critical_cross_free_escape_classical_bandlimited_alternate §§1–6 proves actual direct free cross escape \(A Q^{\pm j_N} B, B Q^{\pm j_N}A=O(N^{-\kappa})\) and both outputs for true hard cross sources, \(j_N=c_0\log N+O(1)\), including \(p=.53\). Its actual comparison (3) and (4) are unchanged for the bare-conjugated map: simply compose the true kick and exact linear steps in the other order, the same centered Fourier truncation bound, fixed Sobolev estimates and derivative/tube estimates apply to its actual base map and inverse, and S commutes with the bare and full Q. The actual one-step aperture enlargement for both signs is likewise unchanged up to fixed radius factors. Its direct classical estimate depends on the same actual hyperbolicity and tiny perturbation derivative bound \(\Lambda\).

We need the following slight smooth-left extension before applying the algebra. A "smooth A mask" \(a_1\) is any of the bounded diagonal \(a,g,a^2\) and fixed products thereof (or fixed smooth profiles supported in A), with normalized derivatives in \(u=v_1\) on each total \(w=v_1+v_2\) bounded by constants at scale r; a smooth B mask is its exact S conjugate. All such masks commute with total label and are contractions or bounded by one. Consider a static or dynamic cross \(X=a_1 b_1,\ b_1 a_1,\ a_1 Q^{\pm1} b_1,\ b_1 Q^{\pm1} a_1\) with these masks, including their adjoints. Then
\[
       \|A Q^{\pm j_N}X\|+\|B Q^{\pm j_N}X\|
                                        =O(N^{-\kappa_1})            \tag{2}
\]
for some fixed positive \(\kappa_1\). We verify this directly using the reviewed classical alternate proof, so no unproved interpolation of hard Gram components is needed.

For left smooth A, it suffices by the true step-enlargement and S commutation to consider \(Y=a_1 S P_{A,\widetilde r}\) with \(\widetilde r=O(r+\log N)\) and any right contraction. Its opposite-pair free output follows from the entire direct \(B Q^{\pm j_N}A\) bound. For same-pair output, its relative center localization is even easier than the hard collar estimate: use the exact fixed-w S transform with its ordinary gauges. Both retained relative supports are central, with \(|w|=O(r)\). Round the outer ordinary half-chirp on the left mask, costing \(O(r/N)\) by its support. The pre-left-mask vector is then in the exact relative Fourier band of physical radius \(O(r/N)\), including the nearest-grid modulation shift \(O(|w|/N)\). Let \(s=N^{-1/2+0.03+0.063}\) as in the explicit alternate proof. A smooth low-pass \(d_s(\widehat b)\) equal to one on that entire band for large N and supported in \(|b|\le C s\) has ordinary Fourier first absolute shift moment \(O(1/s)\). Every cyclic relative shift l changes the smooth periodic a_1 on fixed total by at most \(C\min(|l|/r,1)\) by its normalized derivative bound. Therefore
\[
       \|[a_1,d_s(\widehat b)]\|\le C/(r s),\qquad
       \|(I-d_s(\widehat b))Y\|\le C/(r s)+C r/N.           \tag{3}
\]
There is no sum over w. This is inverse-power small at r=N^.53, since \(rs=N^{0.123}\). The exact ordinary Weyl support and chirp/alias signs are the same as in the earlier proof; no unrestricted relative band bound is assumed on arbitrary hard cutoffs. For a1=g or its powers, its smooth support and derivative bounds follow from the chosen t profiles including near seams.

The range of Y consists of ordinary two-center Fourier polynomials in the actual hard A support, of norm bounded uniformly. Its true continuous center-lowpass localization follows from the exact discrete Fourier-grid mass and the ordinary smooth lowpass tail conversion in the alternate proof §4: truncate d_s's Fourier coefficients at N/20 (sup error arbitrary inverse powers), multiply by the bandlimited polynomial (frequencies O(r)=o(N)), exact normalized grid/ordinary Parseval on the resulting central cube. Hence its continuous \(L^2\) mass outside \(|b|\le C s\) has inverse-power-small norm. The thin actual classical image tube at this scale and \(j_N\), and local-density uncertainty applied by duality against every hard-A bandlimited test, give same-pair output norm \(O(N^{-\kappa_1})\). The whole centered actual-vs-classical free comparison is valid on this entire A range: error \(C N^{-2}r^3 \Lambda^{3j_N}\), inverse-power with the reviewed explicit margin \(-0.02\). The other density and Taylor margins are those in that proof's §6. This establishes (2) for smooth A-left crosses; S conjugation supplies the B-left ones. A finite union of these cross operators and their fixed bounded-norm linear combinations is covered. This proof extends particularly all static/dynamic soft masks appearing below, without needing the true hard projection onto their two-range span.

### 2. Individual soft pairing monitor gap by true classical mixing and soft discarded-vector telescope

On the actual hard A range consider \(T_A=a Q a\) (extend by zero outside if desired). It fixes its normalized scalar tensor exactly, and its orthogonal complement in the hard range reduces it, since \(a\) is real diagonal with value 1 at this scalar and Q fixes it. Likewise \(T_B=b Q b\) fixes its exact normalized swap tensor and the orthogonal complement reduces it. These are ordinary contractions.

The true finite/classical one-step comparison (3) of the reviewed alternate theorem yields a compressed classical comparator \(a T_{\rm cl} a\) on the identical hard-A Fourier range, with norm error \(O((1+r)^3/N^2)=O(N^{-0.41})\) at p=.53. The diagonal multiplier a is the same exact ordinary Fourier-label contraction in this comparator. On the individual scalar-complement classical range the free endpoint compression satisfies \(\|P_{N,r'} T_\infty^M P_{N,r'}|_{\perp I}\|\le C(1+r')^4 e^{-cM}\) for fixed larger radius \(r'=C_0r\), as already independently proved from the actual scalar SRB exponential mixing in native_critical_pairing_hard_chord_monitors_exact_trace §5.2. Its tensor product gives the same qualitative bound on the scalar-tensor complement (each factor fixes scalar and is a contraction, at least one factor is nonscalar). Thus for \(M_0=O(\log(2+r))\), the hard-A free compression on its scalar-tensor complement has norm at most \(1/2\).

For the **soft** monitored classical operator \(a T_{\rm cl} a\), its M_0-fold product inserts 2M_0 factors a. For a unit meanzero vector in the hard range, let \(\Delta=1-\|(a T_{\rm cl} a)^{M_0} f\|²\). Each positive contraction's discarded-vector squared norm is at most its actual norm loss, because \((I-a)^2\le I-a^2\). Thus the sum of norms of all discarded vectors is at most \(\sqrt{2M_0\Delta}\). The free-versus-monitored difference is bounded by that number by the exact chronological telescope with true classical unitary steps and contractive intervening factors. The monitored output lies in the hard range, so the genuine free endpoint mixing gives
\[
                  \sqrt{1-\Delta}\le \tfrac12+\sqrt{2M_0\Delta}.
\]
It follows that \(\Delta\ge c/M_0\). Repeating a sufficiently large fixed multiple of M_0 such blocks, on the reducing nonscalar complement, gives norm ≤any chosen fixed \(\zeta>0\) at length \(L=O(\log^2(2+r))\). The true soft finite block comparison telescopes in ordinary norm with cost \(O(LN^{-0.41})=o(1)\), so has the same prescribed bound after adjusting the constant. Exact S covariance gives the other block. In particular with \(D_0=\operatorname{diag}(aQa,bQb)\) on the external orthogonal sum of the hard pair ranges and \(P_0\) its external two-dimensional invariant projector,
\[
                    \|D_0^L(I-P_0)\|\le1/20,\qquad L=O(\log^2N).        \tag{4}
\]
No monotonicity deduction from the hard-monitored operator was needed.

### 3. Physical invariant Schur range of the complete total-only compression

Let E be the exact orthogonal projection onto the generalized invariant spectral subspace of \(C=P_R QP_R\) with eigenvalues of modulus ≥\(1-\epsilon_N\), \(\epsilon_N=N^{-a_0}\), algebraic rank M. All statements are on the true physical finite Hilbert space. The exact Schur leakage argument, since E≤P_R and its range is C-invariant, gives
\[
 \|(I-E)Q^{\pm1}E\|_{\rm HS}^2\le2\epsilon_N M,\quad
 \|(I-P_R)Q E\|_{\rm HS}^2\le2\epsilon_N M,\quad
 \|Q^j E Q^{-j}-E\|_{\rm HS}\le2|j|\sqrt{\epsilon_NM}.
\]
Indeed the invariant Schur compression \(E Q E\) has squared HS norm ≥\((1-\epsilon_N)^2M\), the negative leakage has the same norm by its adjoint compressed matrix, and the exact signed free telescope gives the last projection distance identity. No eigenvector orthogonality or normality.

Assuming the whole-sphere inequality (1), sum it over any orthonormal basis of E. Then
\[
     \|(I-H)^{1/2}E\|_{\rm HS}^2\le C(\epsilon_N+N^{-\beta})M
                               =:\sigma_N^2 M .            \tag{5}
\]
This also bounds \(\|(I-H)E\|_{\rm HS}\le \sigma_N\sqrt M\) by positivity. No assumption that E is invariant under H or H Q enters. The two exact actual permutation directions lie in P_R and are fixed by Q, so M≥2 for N>1.

For each smooth static or dynamic cross X of §1, its free estimates (2) imply
\[
                     \|H Q^{\pm j_N} X\|\le C N^{-\kappa_1}.
\]
Indeed expand \(H=a^2+b^2-g b^2-b^2 g+g b^2 g\), and every term has uniformly bounded norm and rightmost factor supported in the actual A or B hard range. Use (2) on those ranges. By adjoint the same bound holds for \(\|X Q^{j_N}H\|\) (use the opposite sign and X*). Therefore the exact free projection shift and true H residence yield
\[
 \begin{split}
       \|X E\|_{\rm HS}
       &\le \|XQ^{j_N}H E\|_{\rm HS}
          +\|XQ^{j_N}(I-H)E\|_{\rm HS}
          +C |j_N|\sqrt{\epsilon_NM}\\
       &\le C(N^{-\kappa_1}+\sigma_N+|j_N|\sqrt{\epsilon_N})\sqrt M
                       =:\omega_N\sqrt M .                \tag{6}
 \end{split}
\]
This is uniform over the finite set of needed X. The term \(C E\) is in E and \(Q E-C E=(I-P_R)Q E\), so also \(\|X Q E\|_{\rm HS}\le C\omega_N\sqrt M\). The quantity \(\omega_N\) is inverse-power small up to a logarithm. This is restricted to the true near-unit range; no global small cross norm or hard union synthesis estimate is used.

### 4. Exact smooth OR intertwining, with no hard Gram and no invariance assumption on H

On the external orthogonal sum of the actual hard A and B ranges define
\[
       F(x,y)=a x+c b y,\qquad {\cal E}(x,y)=a x+b y .
\]
These maps send to the physical finite space; \(F F^*=H\) exactly because \(a,b\) are positive supported in the corresponding hard ranges. Thus \(\|F\|\le1\), \(\|{\cal E}\|\le\sqrt2\). Define \(Z=F^*QF\), \(Z_0={\cal E}^*Q{\cal E}\), \(D_0\) as in (4), \(C_{\rm off}=Z_0-D_0\) the two external off-diagonal soft cross restrictions. The desired restricted intertwining is
\[
                  \|(F^* C-D_0 F^*)E\|_{\rm HS}
                                      \le C_{\rm const}\omega_N\sqrt M.  \tag{7}
\]
For clarity all ensuing smallness refers to (6) for actual static/dynamic soft cross blocks; plus (5) and the true C leakage.

First \({\cal E}-F=(0,g b)\) as an external-to-physical block map, and therefore
\[
             ({\cal E}-F)F^*E=g b^2 c E
                              =g b^2 E-g b^2 g E .
\]
The first is a static smooth A/B cross on E, and the second is bounded by the opposite static \(b^2 g E\), so both are \(O(\omega_N\sqrt M)\). Similarly \(({\cal E}^*-F^*)Q F F^* E\) has only its second external component \(b g Q H E\). This is bounded by \(\|b g Q E\|_{\rm HS}+\|(I-H)E\|_{\rm HS}\) and is small by (5),(6) and their Q E extension. The exact difference
\[
             (Z_0-Z)F^* E={\cal E}^*Q({\cal E}-F)F^*E
                                   +({\cal E}^*-F^*)Q F F^*E
\]
is thus small in HS norm. Also
\[
        C_{\rm off}F^*E
                   =\big(a Q b^2 c E,\quad b Q a^2 E\big).
\]
The first expands into \(a Q b^2 E-a Q b^2 g E\); its first term is a smooth dynamic cross from (6) and its second is bounded by the static \(b^2 g E\). The other component is the opposite smooth dynamic cross. Hence \((Z-D_0)F^*E\) is small. Finally, crucially here C is the actual *total-only* hard compression and not H Q, so on E
\[
      (F^* C-Z F^*)E=F^*(P_R-I)QE+F^*Q(I-H)E
\]
because \(P_RE=E\). The first term is the true Schur total leakage and the other comes from (5). With \(\|F\|\le1\) this proves (7). No \((I-H)Q E\) or actual commutation of H with C was assumed.

Both C and D_0 contract, E is C-invariant, so the exact intertwining power identity telescopes with \(D_0\) factors on the left and \(C^j E\) on the right (contained in E). It gives
\[
       \|F^* C^L E-D_0^L F^*E\|_{\rm HS}
                                 \le C_{\rm const}L\omega_N\sqrt M .
\]
The external invariant projection \(P_0\) has rank two, \(\|F^*E\|\le1\), and (4) yields
\[
              \|F^* C^L E\|_{\rm HS}
                    \le\sqrt2+\tfrac1{20}\sqrt M+C_{\rm const} L\omega_N\sqrt M .
\]
On the other hand, \(F F^*=H\) exactly, \(C^L E\) is a contraction with range in E, so (5) and the exact Schur power lower bound give
\[
 \|F^* C^L E\|_{\rm HS}^2
    =\|C^L E\|_{\rm HS}^2-\|(I-H)^{1/2}C^L E\|_{\rm HS}^2
          \ge [(1-\epsilon_N)^{2L}-\sigma_N^2]M .
\]
Since \(L=O(\log^2N)\) and \(\omega_N,\sigma_N,\epsilon_N\) vanish inverse-power up to a logarithm, these two inequalities contradict \(M\ge3\) for all sufficiently large N: the limiting coefficient \(1-1/20\) times \(\sqrt3\) exceeds \(\sqrt2\). As M≥2, the near-unit algebraic rank is exactly two. Summing algebraic eigenvalue powers gives the stated trace on any fixed Heisenberg band, after assuming (1).

**Scope.** This note is a rigorous conditional reduction of the *complete microscopic total-only* trace to the single explicit smooth positive residence estimate (1), avoiding any Gram inverse and permitting r=.53 power-supercritical. It does not evaluate (1) or claim the complete statistic until that input has itself been established and independently audited. It does not extend the true hard orthogonal-span monitor to polynomial radii, or control the broad Green aperture or zero-twist unmarked BGS.

## Part III: direct constant-mask ordinary norm mixing

**Theorem.** For the literal native map Q and any exact hard total-Weyl projector P supported on |w|<=R<=N^a (a fixed sufficiently small positive exponent), containing the total-zero sector, let C=P Q P on ran(P). The ordinary or exact bare-conjugated strobe are both covered. Let W be the span of the exact two normalized permutation vectors (identity and Swap), with orthogonal projector P_pi. There exist fixed c,C0>0 such that for all sufficiently large N and every m>=0,

                ||C^m-P_pi||_{ran(P)} <= C0 exp(-c m/(log N)^6).       (1)

Here C^0 is the identity on ran(P). Thus this is genuine operator-norm mixing of the *entire actual microscopic total-only monitored map* off the two known invariants, not merely a spectral-radius or signed trace count. In particular all its noninvariant algebraic eigenvalues are at most exp(-c/(log N)^6) in modulus and the full Heisenberg trace is 2+O(N^4 exp(-c' m/(log N)^6)). No relative or pair projection is inserted at any intermediate step. The broad physical Green or unmarked canonical BGS statistics remain separate.

Use the verified whole-sphere smooth residence of native_complete_micro_total_soft_pairing_residence (1) and the exact profiles and finite intertwiner of native_smooth_pairing_OR_restricted_intertwining_micro_total §§1–4, with t=pi/2-theta_A and r=N^.53 (or any corresponding smaller fixed positive polynomial supercritical exponent). They give actual smooth masks a,c,g=1-c,b=S a S, a²+c²=1, soft positive H=a²+c b² c, and the following exact quantitative inputs:

* For all psi in ran(P), homogeneously,
  <psi,(I-H)psi> <= C ||(I-P)Q psi||²+N^-beta ||psi||²
  with fixed beta>0 (absorb a fixed constant in the error if needed).
* Every required static/dynamic smooth A/B cross X and its adjoint has true free escape
  ||A Q^±j X||+||B Q^±j X|| <= C N^-kappa
  for j=j_N=O(log N), both signs, fixed kappa>0. Thus
  ||X Q^-j H|| <= C N^-kappa
  by the exact H expansion and the signed adjoint, just as in the verified intertwining proof.
* On the external orthogonal sum of the two hard pair ranges,
  F(x,y)=a x+c b y, calE(x,y)=a x+b y,
  FF*=H, ||F||<=1, ||calE||<=sqrt2,
  D0=diag(aQa,bQb), Z=F*QF, Z0=calE*QcalE,
  and the external orthogonal invariant projector P0 onto the two separate scalar and swap directions obeys
       ||D0^L (I-P0)|| <= zeta,    L=O(log² N), zeta=1/20.
  This is the verified ordinary soft monitored comparison, not a deduction by noncommuting monotonicity.

We give an actual finite chronology norm-loss proof, independent of any generalized Schur spectral subspace.

### 1. True monitored trajectory and accumulated free-cross mass budgets

The two physical invariants are fixed by Q and in ran(P), so W reduces C and C|W=I_W exactly (also C* fixes them). Fix any unit f in ran(P)∩W^perp. Put T=L+j+2 and psi_t=C^t f for each integer 0<=t<=T. At each t=0,...,T-1 the squared true discarded vector
        ell_t=||(I-P)Q psi_t||²
satisfies exact Pythagoras ell_t=||psi_t||²-||psi_(t+1)||². Thus the total loss is
        Delta=1-||psi_T||²=sum_{t<T} ell_t.                 (2)
All these states are in ran(P), contract, and remain orthogonal to W. The whole-sphere residence gives
        ||(I-H)psi_t|| <= ||(I-H)^(1/2)psi_t||
                    <= C sqrt(ell_t)+C N^-beta/2 =: sigma_t    (3)
for each t<T, using positivity and the homogeneous inequality. Constants below may absorb the fixed residence constants.

For any t=0,...,L, the future time t+j is <=T-1, so (3) applies there. The exact free-versus-projected telescope between psi_t and psi_(t+j) gives
  ||psi_t-Q^-j psi_(t+j)||
    =||Q^j psi_t-psi_(t+j)||
    <= sum_{s=t}^{t+j-1} sqrt(ell_s)
    <= sqrt(j sum_{s=t}^{t+j-1} ell_s).                    (4)
Each term is the actual discarded vector followed by a true unitary product; the identity follows by telescoping Q psi_s-psi_(s+1). It does not insert any other projection into free evolution.

For any one of the fixed finite list of needed smooth cross operators X (norm <=1, or absorb a fixed bound), use (4), insert H+(I-H) at the future state, and apply the signed adjoint free-cross estimate. Uniformly,
  ||X psi_t||
     <= C N^-kappa+sigma_(t+j)
                      +sqrt(j sum_{s=t}^{t+j-1} ell_s) =: B_t.          (5)
This uses actual future residence of the same monitored trajectory, not a presumption of stationary or typical incidence. Also
  ||X Q psi_t|| <= ||X psi_(t+1)||+sqrt(ell_t)
for t<L, hence bounded by B_(t+1)+sqrt(ell_t). All the needed times lie in the chosen chronology.

The sum of the B_t is much smaller than using a total loss at every date. Indeed each ell_s appears in at most j of the windows [t,t+j-1], so by Cauchy-Schwarz and (2),
 sum_{t=0}^L sqrt(j sum_{s=t}^{t+j-1}ell_s)
        <= sqrt((L+1) j * j Delta) = j sqrt((L+1)Delta).
Likewise sum_{t=0}^L sqrt(ell_(t+j)) <= sqrt((L+1)Delta). Thus
    sum_{t=0}^L B_t
       <= C (L+1)(N^-kappa+N^-beta/2)
                         +C (j+1) sqrt((L+1)Delta).                   (6)
The same simpler bounds apply to the sums of sigma_t and sqrt(ell_t) over the first L steps. This is the exact chronological overlapping-window loss budget, not an independence estimate.

### 2. Exact soft intertwining on the trajectory, with no Gram

For completeness the physical/external calculation of the verified proof applied to psi_t (instead of a Schur projector) reads as follows. All X in the finite list below are the smooth static/dynamic crosses covered by (5). Since calE-F=(0,g b),
   (calE-F)F* psi_t = g b² c psi_t = g b² psi_t-g b² g psi_t
has norm <=C B_t, using the crosses g b² and b² g. Also
   (calE* - F*) Q F F* psi_t
has only the external second component b g Q H psi_t, bounded by
   ||b g Q psi_t||+||(I-H)psi_t||
       <= B_(t+1)+sqrt(ell_t)+sigma_t
for t<L. Hence the exact identity
   (Z0-Z)F*psi_t
     =calE*Q(calE-F)F*psi_t+(calE*-F*)Q F F*psi_t
has norm bounded by a fixed constant times B_t+B_(t+1)+sqrt(ell_t)+sigma_t, using the ordinary bounded norm of calE.

The two external off-diagonal soft terms (Z0-D0)F* psi_t are
   (a Q b² c psi_t, b Q a² psi_t).
The first expands as a Q b² psi_t-a Q b² g psi_t; its first is a dynamic cross and second bounded by the static b² g psi_t. The other is the opposite dynamic cross. Thus these terms have norm <=C B_t. Finally psi_t belongs to P, so using C=PQP and FF*=H exactly,
    (F* C-Z F*)psi_t=F*(P-I)Q psi_t+F* Q(I-H)psi_t,
whose norm is <=sqrt(ell_t)+sigma_t. Combining the exact identities proves
    ||(F* C-D0 F*)psi_t||
           <= C[B_t+B_(t+1)+sqrt(ell_t)+sigma_t].          (7)

There are no inverse synthesis Gram factors. In particular a potentially exponentially small hard Gram eigenvalue never enters any estimate. Telescoping the exact intertwining identity on the true psi_t states, with contractive D0 on left, and using (6),(7), gives
  ||F* psi_L-D0^L F* f||
      <= C(L+1)(N^-kappa+N^-beta/2)
                         +C(j+1)sqrt((L+1)Delta).          (8)

### 3. Exact permutation overlap and final norm contraction

The external A invariant is its normalized scalar omega_A. Since a omega_A=omega_A and f⊥W,
       <omega_A,a f>=0.
The external B invariant is the normalized physical Swap omega_B lying in B, and b omega_B=omega_B. The second component of F* f is b c f, so
       <omega_B,b c f>=<omega_B,c f>
                        =-<omega_B,g f>
because f⊥omega_B and c=I-g. The smooth g is supported in the actual hard A aperture. The exact ordinary Weyl expansion omega_B=N^-1 sum_u W_u⊗W_u* has every coefficient at w=0 of modulus N^-1; the number of retained u in A is O((1+r)²). Hence
       ||g omega_B|| <= ||A omega_B|| <= C(1+r)/N=o(1).
It follows that ||P0 F* f||<=C(1+r)/N with no rotation between hard pairing invariants. Since D0 fixes its external invariant subspace, is a contraction, and has the off-invariant bound from the input, we get
       ||D0^L F* f|| <= zeta + C(1+r)/N
(the norm of F* is <=1).

On the other hand the true final residence at time L gives, by FF*=H, (2), and the actual inequality,
       ||F* psi_L||²=<psi_L,H psi_L>
           >=||psi_L||²-C ell_L-C N^-beta
           >=1-(1+C)Delta-C N^-beta.                       (9)
Here t=L<T and ell_L is part of the same total loss, so no boundary time is unobserved.

Combine (8),(9). If
             Delta< c0/((j+1)^2(L+1))
for a sufficiently small fixed c0>0, the right upper norm bound is at most zeta+C sqrt(c0)+o(1) < 1/2 for all large N (choose c0 accordingly). The lower norm in (9) tends to one, contradiction. Thus for every unit f in the complement the actual T-step loss is at least c0/((j+1)^2(L+1)). This is uniform over the entire finite complement; no eigenvector decomposition has been used. Since j=O(log N), L,T=O(log² N),
   ||C^T|_{W^perp}||² <=1-c1/(log N)^4
with one fixed positive c1 for large N. Iterate this *true same C power* on its reducing complement, with a remaining factor of norm at most one. Bound the floor(m/T) by m/T-1 and use (1-x)^s <=exp(-xs), yielding (1) with fixed constants. The trace consequence follows either by bounding the trace by dimension times norm or by the algebraic eigenvalue moduli.

This strictly strengthens the complete microscopic algebraic trace-two theorem to actual complementary operator power contraction at a polylogarithmic mixing time. Scope is still the genuine microscopic total aperture R<=N^a (or its allowed supported subsets containing w=0), not the broad physical Green aperture or original unmarked form factor.

## Part IV: nonautonomous ordinary norm mixing and signed occurrence

**Theorem.** Fix the literal native map and a sufficiently small fixed polynomial bandwidth exponent a as in the now dual-audited complete microscopic positive soft-pair residence theorem. At any (R\le N^a), let (P_t) be arbitrary exact orthogonal centered total-label projections whose supports are within this bandwidth and which contain the exact zero-total block. They may vary with t. Then all fix the two actual permutation invariants, whose orthogonal projector is (P_\pi). For a block of length (B_N=O(\log²N)), the true consecutive product on the permutation orthogonal complement has uniform norm at most
\[
                 \sqrt{1-c/(\log N)^4}.
\]
Consequently arbitrary consecutive such microscopic total masks satisfy
\[
       \|P_m Q_N P_{m-1}\cdots Q_NP_0-P_\pi\|
                                \le C e^{-c' m/(\log N)^6}                \tag{1}
\]
in a Heisenberg band (and the corresponding block bound at all m), with the exact ordinary/bare-conjugated convention as before. There is **no** relative-radius or pair mask inserted in this product. This strengthens the independently proved complete microscopic algebraic trace-two result to genuine ordinary norm mixing and does not assume normality, constant masking, or a hard pairing union Gram. It gives no statement about the much broader physical Green aperture.

The proof uses the two independently audited native_complete_micro_total_soft_pairing_residence and native_smooth_pairing_OR_restricted_intertwining_micro_total inputs, including actual smooth free-cross escape at (r=N^{.53}), their same exact soft individual pair block gap, and the explicit one-step H residence loss on arbitrary exact micro P_R input. We adapt their algebra to actual *nonautonomous time trajectories* rather than invariant Schur subspaces.

### 1. Exact trajectory loss and smooth cross control at each middle date

Use the same actual smooth (a,c,g=1-c,b=S a S) supported in the hard pair ranges as appropriate, (a²+c²=I), and positive (H=a²+c b²c). Their exact auxiliary map is (F(x,y)=a x+c b y) on the external orthogonal direct sum of hard A,B ranges, so (F F^*=H), (|F|\le1). Write (D_0=\operatorname{diag}(aQa,bQb)), and (P_0^{\rm ext}) for its two external scalar/swap invariants. At length (L=O(\log²N)) it contracts their complement by (1/20), by the audited soft classical block comparison and exact loss proof. Let (j_N=\lfloor c_0\log N\rfloor) be the true signed free-cross clock. For the finite set of actual smooth static/dynamic cross blocks X in that proof, including their adjoints, we have
\[
                    \|X Q^{\pm j_N}H\|\le C N^{-\kappa}
\]
for fixed κ>0. As proved there this follows from the separate true free endpoints in A,B and the expansion of H into terms with rightmost factors supported in one hard range; no Gram comparison.

Fix (B=L+j_N+2). For a unit input (\psi_0\in P_0\cap W^\perp) (here (W=\mathrm{ran}P_\pi), and (P_0) is the first actual total mask, not the external invariant projector), define the exact actual trajectory
\[
   \psi_{t+1}=P_{t+1}Q\psi_t,
   \quad e_t=(I-P_{t+1})Q\psi_t,quad
   \ell_t=\|e_t\|²,\qquad 0\le t<B .
\]
Its actual norm squared loss telescopes exactly to (\Delta=\sum_{t<B}\ell_t=1-\|\psi_B\|²). Since all actual total projectors contain the zero total block and commute with the adjoint invariants, and Q fixes them, every \(\psi_t\) remains in (W^\perp). The previously proved exact one-step H residence inequality applies to each actual input \(\psi_t\) by homogeneity, using the common full bandwidth (P_R) containing its support. Its loss outside that bandwidth is ≤\(\ell_t\), since (P_{t+1}\le P_R). Thus
\[
               \|(I-H)^{1/2}\psi_t\|²
                          \le C\ell_t+C N^{-\beta},        \tag{2}
\]
uniformly over all times 0≤t<B, and likewise its square loss upper bound for \(I-H\) itself. No relation between adjacent masks is required.

The exact free telescope is
\[
   \psi_{t+j}=Q^j\psi_t-\sum_{k=t}^{t+j-1}Q^{t+j-1-k}e_k.
\]
For (0\le t\le L), the future (t+j_N) is <B. Thus
\[
 \|X\psi_t\|
 \le \|XQ^{-j_N} H\psi_{t+j_N}\|
      +\|XQ^{-j_N}(I-H)\psi_{t+j_N}\|
      + C\sum_{k=t}^{t+j_N-1}\sqrt{\ell_k}
 \le C\left(N^{-\kappa'}+\sqrt{\ell_{t+j_N}}
                      +\sum_{k=t}^{t+j_N-1}\sqrt{\ell_k}\right)
                                                               \tag{3}
\]
with fixed positive κ' using (2), uniformly for every actual smooth cross X. For (XQ\psi_t), use (Q\psi_t=\psi_{t+1}+e_t), giving the same bound from (3) at t+1 and a term (\sqrt{\ell_t}) for (t<L). Summing over t<L and every one of the finite needed cross operators, each discarded-vector norm appears at most (j_N) times in its actual free window, and
\[
       \sum_{t<L}(\|X\psi_t\|+\|XQ\psi_t\|)
            \le C\left[B N^{-\kappa'}
                              +(j_N+1)\sqrt{B\Delta}\right].           \tag{4}
\]
This estimate uses true free evolution of the earlier vector plus the actual later discarded vectors, not contraction of an arbitrary projected cross bridge. From (2) also (\sum_{t<L}\|(I-H)\psi_t\|\le C(\sqrt{B\Delta}+B N^{-\beta/2})).

### 2. Exact pathwise intertwining and ordinary contraction of the whole micro trajectory

The same elementary algebra in the independently audited smooth OR proof gives for each intervening actual vector, without any invariance assumption,
\[
 \|F^*\psi_{t+1}-D_0 F^*\psi_t\|
       \le C\left[\sqrt{\ell_t}+\|(I-H)\psi_t\|
            +\sum_X(\|X\psi_t\|+\|XQ\psi_t\|)\right].               \tag{5}
\]
For precision, write ({\cal E}=(a,b)), (Z=F^* QF), (Z_0={\cal E}^*Q{\cal E}). Its cross algebra is the prior exact one with E replaced by \(\psi_t\): ((\mathcal E-F)F^*\psi_t=g b²c\psi_t=g b²\psi_t-g b²g\psi_t), ((\mathcal E^*-F^*)QFF^*\psi_t) has only component (b g QH\psi_t), controlled by (b g Q\psi_t) plus ((I-H)\psi_t). Off-diagonal ((Z_0-D_0)F^*\psi_t=(aQb²c\psi_t,bQa²\psi_t)), again the same actual smooth cross blocks. Thus these differences are bounded by the last two terms of (5). Finally
\[
      F^*\psi_{t+1}-ZF^*\psi_t
            =-F^*e_t+F^*Q(I-H)\psi_t
\]
uses the actual total-projector evolution, proving (5). All operators have their actual fixed finite domains and uniformly bounded ordinary norms. Neither H nor the external comparison is assumed to map the evolving state into any spectral subspace.

Iterate (5) over the first L dates using the genuine contraction D_0 and (4):
\[
     \|F^*\psi_L-D_0^L F^*\psi_0\|
                \le C(B N^{-\kappa''}
                            +(j_N+1)\sqrt{B\Delta}) .                \tag{6}
\]
The initial (F^*\psi_0\) has negligible external invariant component. Its first scalar component is exactly zero since a fixes the actual identity and \(\psi_0\perp W\). Its second swap component is
(langle b c\psi_0,\mathrm{Swap}\rangle=\langle c\psi_0,\mathrm{Swap}\rangle=-\langle\psi_0,g\mathrm{Swap}\rangle).
The norm of g times the normalized exact swap is ≤(C(1+r)/N), from its known uniform relative Weyl expansion and the hard support of g. Therefore (\|P_0^{\rm ext}F^*\psi_0\|\le C r/N). Use the actual individual soft pair block contraction at L and \(\|F^*\|\le1\):
\[
                 \|D_0^L F^*\psi_0\|
                          \le 1/20+C(1+r)/N .
\]
On the other hand (2) at t=L gives
\[
                \|F^*\psi_L\|²=\langle\psi_L,H\psi_L\rangle
                     \ge 1-\Delta-C\ell_L-C N^{-\beta}
                     \ge 1-C'\Delta-C N^{-\beta}.
\]
If \(\Delta\le c_*/[B(j_N+1)^2]\) for a sufficiently small fixed positive c_*, (6) and the external bound give final norm less than 1/2 eventually, whereas the exact lower bound tends to 1. This contradiction proves the true uniform B-block squared norm loss at least (c'/[B(j_N+1)^2]\ge c''/(\log N)^4). Repeat complete consecutive blocks (the input masks and all others may vary, and their ranges preserve (W^\perp)), with the remaining short portion contractive. This proves (1), since B=O(log²N). The actual invariants are exactly unchanged by the whole word, so subtracting P_π indeed restricts to the reducing complement. For bounded r etc the soft reference radius in the theorem remains polynomial r=N^.53; no r-dependent assumption on the total masks themselves was used.

### 3. Exact signed high-density microscopic-total occurrence estimate

For fixed P=P_R (or varying exact microscopic masks (P_t) of the same kind), expand the actual chronological polynomial
\[
     \mathscr P_m(z)=
       (zP_m+(I-P_m))Q\cdots(zP_1+(I-P_1))Q
                         =\sum_{k=0}^{m}z^k C_k .
\]
Every factor reduces W. On W all masks are identity and Q fixes W, so the polynomial is (z^m I_W) exactly there. On (W^\perp), divide each factor by (mathcal R>1) on the circle (|z|=mathcal R); it is a contraction. Across a block of length (B+1) the all-active product has ordinary complement norm bound (1-c/\log^4 N) by (1)'s block proof (the initial extra unitary/mask ensures the starting vector lies in its first total range). The other patterns in its exact expansion cost at most
\[
             (1+\mathcal R^{-1})^{B+1}-1 .
\]
Choose (\mathcal R=C_0(\log N)^6\) with fixed C_0 large enough that this is ≤half the active norm deficit. Iterating exact complete blocks bounds the normalized full complement polynomial on the whole circle by (C e^{-c_1 m/\log^6 N}). Cauchy coefficient extraction and a geometric sum then show
\[
       \left\|\sum_{k\in K} C_k-P_\pi\,\mathbf1_{m\in K}\right\|
                    \le C e^{-c_2 m/\log^6 N}
\]
for any subset K of counts (k\ge m-c_3 m/(\log^6N\log\mathcal R)), with fixed c_3 sufficiently small. The exact sign-polynomial includes every coherent chronological history with those microscopic mark counts, and the complement trace costs only N^4. In particular the complete contribution with such high density of microscopic-total visits equals 2 with superpolynomially small error at every fixed Heisenberg band. This does not assert that the full unrestricted higher tensor history has high incidence of these small total states. It is a true nonautonomous selected sector estimate, stronger than an algebraic near-unit count alone.
