# Unequal short physical links: a signed Heisenberg kernel

**BGS-TRACE-595.**

12 December 2026. Analytic theorem for the specified marked family. The sum here counts source cuts, rooted targets and every admissible description. No multiplicity theorem is used. It is not a contribution of that size to the once-counted form factor without further work.

This note uses the same fixed map \(F=\Phi_g^{-\tau/(2\pi)}S^{-1}\), \(\tau=10^{-80}\), the original odd-\(N\) rooted coefficients \(\beta\), the four cuts and reordered word of [the absolute short-link comparison](physical_native_two_short_links_absolute_bound.md). Sections 2–5 of that note establish the source inputs, dimension-free cyclic block estimate, and sparse shadowing comparison used here. Independently of the uniform version, all estimates below apply with any fixed unequal positive integers \(k,\ell\).

## 1. Statement

Let \(a_*N\le m\le b_*N\), \(A<B<C<D<A+m\) denote dates with \(B-A=k,\ D-C=\ell\), and assume
\[
 |X|=C-B\ge\epsilon_*m,\qquad
 |Z|=A+m-D\ge\epsilon_*m,\qquad
 0<\epsilon_*<1/2 .
\]
In this note \(B_0=\lambda+10^{-70}<6\) bounds both Lipschitz constants in eigenbasis metric; it is not the date \(B\). Assume \(k,\ell\ge1,\ k\ne\ell\), and
\[
 s=\min(k,\ell)\le c\log N,\qquad
 0<c<1/(6\log B_0).
 \tag{1}
\]
The max of the two lags need not be bounded by \(c\log N\) for the kernel formula. Let \(n=|k-\ell|\). The lower-bound counting statement below uses **both** lags \(\le c\log N\).

Use global oriented Hölder symplectic frames \(E_z=(e^u_z,e^s_z)\), \(\omega=dq\wedge dp,\ \omega(e^u_z,e^s_z)=1\), with unstable vector unit in the adapted eigenbasis metric and stable rescaled accordingly. Then
\[
 DF^j(z) E_z=E_{F^j z}\operatorname{diag}(r_j(z),r_j(z)^{-1}),\qquad r_1\ge5 .
\]
These frames are \(1/4\)-Hölder by the invariant-cone graph transform: fibre derivative \(<1/10\), composition cost \(B_0^{1/4}<2\). The reciprocal \(r_j^{-1}\) has a \(1/4\)-Hölder bound independent of \(j\ge1\). Indeed the product telescope costs \(C 5^{-(j-1)}\sum_{i<j}B_0^{i/4}\). All estimates permit a smaller fixed positive Hölder exponent \(\gamma\le1/4\).

For a source root \(p\in{\rm Fix}F^m\), denote its cut points by \(a=p_A,\ b=p_B,\ f=p_C,\ d=p_D\) (the letter \(f\) here denotes a point). Use the small physical differences
\(U=f-a,\ V=d-b\), and set
\[
 (x,y)=E_a^{-1}U,\qquad (v,t)=E_b^{-1}V,\qquad
 \xi=\sqrt{2\pi N}\,(x,y,v,t).
\]
Choose a smooth nonnegative cutoff equal to 1 if both physical norms are \(\le\delta_N\), zero if either exceeds \(2\delta_N\), with \(j\)-th derivatives \(O_j(\delta_N^{-j})\), where \(\delta_N=L_R\sqrt{\log N/N}\) and \(L_R\) is a sufficiently large fixed constant. A Euclidean equivalent smooth cutoff with fixed adjusted constants is equally good. On its support let \(q\) be the actual root shadowing the cyclic pseudoword \(W Z W' X\), where \(W=[A,B),X=[B,C),W'=[C,D),Z=[D,A+m)\). Write
\[
 M_N(\xi)=\mathrm{cutoff}\ \exp(-|\xi|^2/(2R^2))\,g(\xi_1)g(\xi_3),
 \quad R>0 .
\]
Here \(g=1\), or \(g\) is bounded nonnegative even Lipschitz, nonzero on a set of positive measure and supported on \(d_*\le |u|\le2d_*\), \(R d_*\ge2\). The same formula holds for the sharp indicator of this annulus by the boundary argument below.

Define
\[
 \begin{split}
 W_n(z)&=|\det(I-DF^n(z))|^{-1},\qquad
 c_z=r_k(z)^{-1}+r_\ell(z)^{-1},\\
 I_{R,g}(h)&=(2\pi)^{-2}\int_{\mathbb R^4}
 e^{i(-xy-vt+hvy)}e^{-(x^2+y^2+v^2+t^2)/(2R^2)}
 g(x)g(v)\,dx\,dy\,dv\,dt .
 \end{split}
\]
For every fixed schedule as above, uniformly under (1), there is \(\eta>0\) depending on the fixed constants such that
\[
 N^2\sum_{p}^{*}\overline{\beta(p)}\beta(q)\,M_N(\xi)
   =\sum_{z\in{\rm Fix}F^n} W_n(z) I_{R,g}(c_z)
       +O(N^{-\eta}).
 \tag{2}
\]
The star can impose primitive \(p,q\) and distinct cyclic orbits, or neither. Changing the product to its conjugate does not alter the real leading expression. The corresponding **absolute** sum with \(|\beta(p)\beta(q)|\) has the same formula with the oscillatory factor deleted in \(I\).

In the Gaussian case,
\[
 I_{R,1}(h)=\bigl(1+(2+h^2)R^{-4}+R^{-8}\bigr)^{-1/2}.
 \tag{3}
\]
This is strictly below \(I_{R,1}(0)\) for \(h>0\), whereas the indicated annulus gives \(I_{R,g}(h)>I_{R,g}(0)\) for \(0<h\le2/5\). The comparison multiplies **both** baselines by \(\sum W_n\); it does not assert a uniform sign relative to the unweighted independent baseline. Every coefficient in (2) is positive and uniformly bounded below and above, including the annulus case, with constants depending on the fixed mask.

## 2. Action and modulus on the actual shadow

Write the four jumps in cyclic order as \(-V,-U,+V,+U\), followed respectively by arcs \(X,W,Z,W'\) of lengths \(|X|,k,|Z|,\ell\). The sup tracking error is \(O(\delta_N)\), and on each unbroken arc of length \(h\) its value at position \(0\le j<h\) is \(O(\delta_N\max(5^{-j},5^{-(h-1-j)}))\), by the cone bound in the two-short-link note. In particular for every fixed \(\alpha>0\), the sum of its \(\alpha\)-powers is \(O_\alpha(\delta_N^\alpha)\). The incoming endpoint of an arc (before its terminal jump) obeys the same \(O(\delta_N)\) sup bound by one Lipschitz step.

Use the linearized recurrence along each arc in moving frames, with additive \(O(|w_i|^2)\) at each step, where \(w_i\) is the tracking displacement. The end stable component equals the start stable component divided by the product \(r_h\), up to \(O(\delta_N^2)\); similarly the start unstable component equals the end unstable component divided by \(r_h\) up to \(O(\delta_N^2)\). These statements follow by summing respectively the forward stable and backward unstable recursions, whose geometric multipliers are \(\le1/5\). At each jump \(d_i\), the physical displacements satisfy \(w^+=w^--d_i\); using the nearby frame on the other side introduces \(O(\delta_N^{1+\gamma})\). Thus the four postjump displacements, in the indicated cyclic order, are
\[
 (0,t-y/r_\ell(f)),\quad
 (v/r_k(a),y),\quad
 (0,y/r_k(a)-t),\quad
 (-v/r_\ell(f),-y)
 \tag{4}
\]
up to \(O(\delta_N^{1+\gamma}+\delta_N5^{-\epsilon_* m})\). For example the stable component after the fourth jump is \(-y\), giving the negative \(y/r_\ell(f)\) in the first component pair. Omitting this second short arc would change the kernel.

Here is the deck-sensitive justification of the action sign. Use \(e(s)=e^{2\pi i s}\) and the connection primitive \(\alpha=p\,dq\) in the position-momentum plane. With the odd sign included, equations (9.2), (9.3), (9.6) of mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md give the exponent \(e(N\mathcal A)\) with
\[
 \mathcal A=\sum_j F_t(q_{j+1},q_j)-n_p q_0\bmod1
\]
for a lift returning by \(n\); indeed the half term and \((-1)^{n_qn_p}\) cancel for odd \(N\). Equivalently use the circle coordinate \(u\bmod1\) with deck action \((z,u)\mapsto(z+h,u+h_p q)\). The lift of \(F\) adds the generating function, whose differential on the graph is \(F^*\alpha-\alpha\); it descends since the half-difference in (9.2) is integral when \(L\equiv I\bmod2\). Thus its transport intertwines parallel transport by \(\alpha\) along a tracking segment with transport along its image.

Subtract the old from the new orbit action, ordering the old edge factors by the permutation. Endpoints of the short tracking segments cancel except for the differences between the image tracking segment from the incoming point \(a'\) to the shadow and the new tracking segment from the following source point \(b'\) to that same shadow. This remains an identity modulo 1 even across a fundamental-domain cut: in any local trivializations the extra endpoint factors telescope because the old directed edges are used once each. Replacing an image segment by its straight chord costs \(O(|w_i|^3)\) in signed area by the uniform second derivative bound and Stokes. Each transposition uses both oriented direct links \(a'\to b'\) and \(b'\to a'\), so their parallel transports cancel. The triangle \(a'\to b'+w^+\to b'\to a'\) contributes \(-\omega(w^+,b'-a')/2\) since \(d\alpha=-\omega\). Substituting (4) gives
\[
 \mathcal A(q)-\mathcal A(p)
  =-xy-vt+vy\bigl(r_k(a)^{-1}+r_\ell(f)^{-1}\bigr)
   +O(\delta_N^{2+\gamma}+\delta_N^2 5^{-\epsilon_*m})\pmod1 .
 \tag{5}
\]
The four wedge terms before multiplication by \(-1/2\) are
\(vt-vy/r_\ell,\ xy-vy/r_k,\ vt-vy/r_k,\ xy-vy/r_\ell\).
This also checks the plus signs.

The exact geometric sector is the phase just computed times a common unit scalar, \(\lambda^{-m/2}\prod_i\gamma_h(p_i)\) and a relative \(1+O(e^{-c_0m})\) error, \(h=(2\pi N)^{-1}\). Use [physical Gaussian trace-sector bounds](physical_dense_guarded_core_20261202.md) under “Physical inputs and uniformity”, and the Gaussian cocycle theorem cited there. In physical coordinates the complex log of \(\gamma_h\) has uniformly bounded \(C^{1/2}\) norm: the scalar is uniformly near 1, the centered trace-norm kernel has a bounded first base derivative, and fibre contraction \(<.172\) gives the graph seminorm recursion with factor \(<.172\sqrt6<1\). The comparison of full complex products on the permuted arcs therefore costs \(O(\delta_N^{1/2})\) relatively. This is not a deletion of a possible \(O(m/N)\) common subprincipal angle. Altogether
\[
 \overline{\beta(p)}\beta(q)
  =|\beta(p)|^2
  \left[e^{\,i(-\xi_1\xi_2-\xi_3\xi_4+
       (r_k(a)^{-1}+r_\ell(f)^{-1})\xi_3\xi_2)}
   +O(\delta_N^\gamma+N\delta_N^{2+\gamma}
                +N\delta_N^2 5^{-\epsilon_*m})\right].
 \tag{6}
\]

## 3. Mixed-lag coarea, including uniformity in the longer lag

Here \(a,f\) are independent area variables. The physical change of variables
\[
 (a,f)\longmapsto(U,V)=(f-a,\ F^\ell f-F^k a)
 \tag{7}
\]
is smooth in small lifts. For fixed unequal lags its zeros are precisely \((z,z)\) for \(z\in{\rm Fix}F^n\), and its Jacobian determinant in modulus there is \(|\det(I-DF^n(z))|\), by area preservation. No derivative of the moving frame is needed. The following quantitative argument avoids any loss depending on \(\max(k,\ell)\).

Suppose \(k>\ell=s\); if \(k<\ell\), exchange the two source points, their lags and negate \(U,V\). The map (7) then has the same absolute Jacobian, and below the same frozen point and its image are approached from either endpoint. At fixed small \(U,V\), put \(z'=F^s a\) and
\[
 H_U(z')=F^s(F^{-s}z'+U)-z'.
\]
This is a globally defined small periodic displacement, using a lift of \(F^s\), and the root equation is
\[
 F^n z'=z'+H_U(z')-V\bmod\mathbb Z^2.
 \tag{8}
\]
For \(|U|,|V|\le2\delta_N\),
\[
 \|H_U\|_\infty\le C\delta_N B_0^s,\qquad
 \|DH_U\|_\infty\le C\delta_N B_0^{3s}.
 \tag{9}
\]
Indeed \(\|D^2F^s\|\le C B_0^{2s}\) and \(\|DF^{-s}\|\le B_0^s\). By (1) the second bound tends to zero with a power margin apart from a square root of a logarithm. This is a translated mixed-lag displacement, not the unperturbed displacement law.

Homotope the right defect in (8) by a factor \(\theta\in[0,1]\). Write its \(n\)-step system with equations \(Fz_j-z_{j+1}=0\) for \(0\le j<n-1\), and \(Fz_{n-1}-z_0-\theta(H_U(z_0)-V)=0\), all modulo the lattice. Its derivative in the \(n\) point variables differs from the cyclic constant derivative \(Lw_j-w_{j+1}\) by diagonal blocks of size \(<10^{-70}\) and a single additional block \(O(\delta_N B_0^{3s})\). On the sup norm and the sum of the point norms the inverse of the unperturbed derivative is uniformly bounded by 2, by the hyperbolic geometric series. The perturbed inverse is therefore uniformly bounded as well. This includes \(n=1\), in which the blocks add in the same equation.

For each fixed \(n\), the solution set is compact and nonsingular over the parameter interval. By the implicit function theorem and compactness each initial periodic root continues uniquely, and all final roots arise this way. Differentiating along the homotopy, the forcing occupies only the last equation and has norm \(O(\delta_N B_0^s)\). The sum-norm bound gives
\[
 \sum_{j=0}^{n-1} d(z_j(\theta),F^j p_*)\le C\delta_N B_0^s
 \qquad(p_*\in{\rm Fix}F^n).
 \tag{10}
\]
The block determinant in modulus equals
\(\big|\det(DF^n(z_0)-I-\theta DH_U(z_0))\big|\) by eliminating the intermediate variables using the off-diagonal identity blocks. At the endpoint its ratio to the initial determinant is \(\exp O(\delta_N B_0^{3s})\). To see this without a factor \(n\), compare the two full block matrices along the straight segment between the matrices: all inverses stay uniformly bounded, and the sum of the norms of the changed \(2\times2\) blocks is \(O(\delta_N B_0^{3s})\) by (9), (10) and the bounded second derivative of \(F\). The trace in the derivative of log absolute determinant is bounded by a constant times that sum because each corresponding inverse block is uniformly bounded.

The changes \((a,f)\mapsto(a,U)\mapsto(z',U)\) preserve area. The remaining Jacobian is precisely the determinant just bounded. Relabel \(p_*=F^s z\); \(F^s\) permutes \({\rm Fix}F^n\) and leaves \(W_n\) unchanged. Then every coarea branch has weight
\[
 W_n(z)(1+O(\delta_N B_0^{3s})),
 \quad
 a,f=z+O(\delta_N B_0^{2s}),\qquad
 b,d=F^s z+O(\delta_N B_0^s)
 \tag{11}
\]
in torus distance. The assertion for \(b,d\) follows from (8), not from evolving the error for the longer lag. At the root \(F^k z=F^\ell z=F^s z\). In particular all inverse weights have uniformly bounded sum above and below: \(\sum W_n=1+O(e^{-\kappa n})\) by [weighted periodic equidistribution](weighted_periodic_equidistribution.md), and each of the finitely many remaining positive \(n\) has at least one root with positive weight.

## 4. Positive bounds, cyclic transfer and exclusions

The coarea estimate gives independent area \(O(\delta_N^4)=O(N^{-2}\log^2 N)\) on the support. For a fixed-radius scaled endpoint box, say \(|U|,|V|\le R_0 N^{-1/2}\) with \(R_0>0\), it also gives independent area \(\asymp N^{-2}\), uniformly under (1).

The genuine positive periodic measure \(e^{-S_m\phi(p)}\) factors onto independent area starts of the two arcs \(W,W'\) for the tests used here with arbitrarily small polynomial **absolute** error. Specifically, evaluate every date from \(A\) to \(B\) and from \(C\) to \(D\) on two padded word intervals of radius \(b_0=C_P\log N\). Both free gaps are macroscopic. The relative cyclic comparison (9) in the two-short-link note has exponentially small error on all word atoms. Equal words yield physical trajectories within \(O(5^{-b_0})\) at every named date, by the broad-cone inequality. Thus a bounded jointly Hölder test of the four dates, with seminorm polynomial in \(N\) uniformly in the lags, has absolute error \(O(N^{-P})\) after choosing \(C_P\) sufficiently large. Position dependence through \(r_j^{-1}\) is uniformly Hölder by §1. The proof never needs the Lipschitz norm of \(F^{\max(k,\ell)}\). A sharp box upper or lower follows instead by including the word pairs meeting an enlarged box or contained in a slightly larger box. In particular every pair of independent samples inside the half-radius box has a word pair whose entire cylinder obeys the full-radius tests, provided the padding gives sample errors \(<R_0/(8\sqrt N)\). Relative cyclic comparison and the exponential geometric coding correction give a true lower before changing weights.

Use \(|\beta(p)|^2=e^{-S_m\phi(p)}(1+O(N^{-1}))\) relatively on the compact band. The support upper and half-radius lower therefore apply also to actual \(|\beta|^2\). The error in (6) and the relative weight change can be multiplied by the positive support bound before normalizing by \(N^2\), so the extra logarithmic factors do not consume the fixed power margin. For a sharp \(g\), approximate the annulus indicators above and below by ramps of width \(N^{-\eta_0}\) in scaled components. After freezing the frames as in §5, the cost of the boundary strips is \(O(N^{-2-\eta_0}\operatorname{polylog}N)\) if \(\eta_0>0\) is small enough compared with the frame error exponent. This also controls the signed comparison by positivity.

The exclusions in (2) cost exponentially little, for the following reasons.

* There are \(O(m\lambda^{m/2})\) nonprimitive roots. Each squared amplitude is \(O(5^{-m})\) by the pointwise geometric comparison. For fixed cuts and a consistent rooting of the reordered word, \(p\mapsto q\) is injective on the selected set: two sources with the same rooted shadow would agree within \(O(\delta_N)\) at every original date after undoing the same permutation, hence coincide by expansivity. Thus deleting nonprimitive \(q\) costs the same exponential amount.
* When \(q\) is a rotation of \(p\), at least one of the long arcs \(X,Z\) contains a self-track of \(p\) against a nonzero offset. Indeed, set \(A=0\) by cyclic relabeling and start the target at \(W\). The target-to-source offsets on \(X,Z\) are \(C\) and \(C+\ell-k\) modulo \(m\), respectively. They differ because \(k\ne\ell\). On the mismatching long arc the source and its translate remain \(O(\delta_N)\)-close for at least \(\epsilon_*m\) dates. Their midpoint separation is exponentially small by the cone bound. For completeness, the periodic mass of **any** such pair of midpoint dates with a nonzero offset is exponentially small. Order the two cyclically so the forward distance \(j\le m/2\), pad their entire intervening span by \(\lfloor \epsilon_*m/10\rfloor\) on each side, and use the one-block positive upper comparison. The free exterior gap is still macroscopic. Under independent stationary coding of this single block the corresponding pair is \((x,F^j x)\) for one area point \(x\), with at most an exponentially small collar error. The genuine one-lag displacement-density bound of [one-lag displacement density](displacement_density_trace_bound.md) §1 applies here since \(j\ge1\). It gives exponentially small area for an exponentially small displacement. The geometric coding correction is likewise exponential. A union over \(O(m^2)\) possible midpoint pairs is harmless.

For \(k=\ell\) the offset argument fails for good reason. If \(W,W'\) are uniformly \(o(1)\)-close site by site, the target word \(W Z W' X\) is pointwise close to the source rotation \(W' Z W X\). Expansivity forces the actual shadow to be exactly that rotation. In particular the equal-lag common-shadow exception in the two-short-link upper bound vanishes when only distinct target orbits are counted.

## 5. Frozen integrals and signs

Apply the coarea formula (11) in the physical displacements \(U,V\), **before** changing to the Hölder moving frames. On a given branch, replace frames by \(E_z,E_{F^s z}\) and reciprocal expansions by \(r_k(z)^{-1},r_\ell(z)^{-1}\). The change in the scaled components is \(O(\sqrt N\delta_N(\delta_N B_0^{2s})^\gamma)\) and the change in the exponent is \(O(N\delta_N^2(\delta_N B_0^{2s})^\gamma)\), by (11) and the uniform reciprocal Hölder bound. These errors, the determinant error and (6) all retain a fixed power of \(N\) after multiplication by any fixed power of \(\log N\), by the strict inequality in (1). The frozen linear coordinates have determinant one in each two-dimensional factor; scaling contributes \((2\pi N)^{-2}\). The cutoff can be removed in the limiting integral with a power-small tail by choosing \(L_R\) large since the frames are uniformly bounded and nonsingular. This proves (2), including its normalization.

Integrate the stable variables \(y,t\) first. The remaining real integrand is
\[
 \frac{R^2}{2\pi}g(x)g(v)
 \exp\left(-\frac{x^2+v^2}{2R^2}
           -\frac{R^2}{2}((x-hv)^2+v^2)\right).
\]
It is nonnegative, and its integral is uniformly positive for \(0\le h\le2/5\) for the prescribed nontrivial masks. Elementary Gaussian integration for \(g=1\) gives (3). For the annulus, pair opposite signs of \(x\). The ratio to the paired integrand at \(h=0\) is \(e^{-w/2}\cosh u\), with \(u=R^2 h|xv|\), \(w=R^2h^2 v^2\le\min(4u/5,u^2/4)\). For \(0<u\le1\), \(\log\cosh u\ge\log(1+u^2/2)\ge u^2/3\). For \(u\ge1\), \((\log\cosh u)/u\) is increasing and its value at 1 exceeds \(\log(3/2)>2/5\). Both give a strict gain for \(h>0\). There is no contradiction between these opposite excess signs because the masks differ.

## 6. Matching bounds with description multiplicity

Restrict to \(1\le k,\ell\le\lfloor c\log N\rfloor,\ k\ne\ell\). For each lag pair there are \(\asymp_{\epsilon_*}m^2\) schedules with the two exterior arcs at least \(\epsilon_*m\): choose \(A\bmod m\), then the length of \(X\) between \(\lceil\epsilon_*m\rceil\) and \(m-k-\ell-\lceil\epsilon_*m\rceil\). Each primitive target has \(m\) rotations with identical actual coefficient, by the odd sector cyclic invariance. The sum over source roots is already in (2).

The hard endpoint box of radius \(R_0/\sqrt N\) has genuine positive mass \(\asymp N^{-2}\) by §4, and the complete modulus ratio is \(1+o(1)\). Thus with all descriptions and all target rotations the **absolute** subtotal is
\[
 \asymp m^3 N^{-2}(\log N)^2\asymp N(\log N)^2 .
\]
This matches the earlier upper up to constants. Likewise with either fixed Gaussian mask of §1, the **real part of the signed description-counted** sum has the same bounds by the uniform positivity in (2)–(3); the negative or positive comparison in §5 concerns excess over another positive coefficient, not negativity of this subtotal. No such conclusion has been shown for the signed hard box.

These lower bounds deliberately count all reconnection descriptions. They are not lower bounds for a once-counted set of ordered physical pairs, still less for the full form factor. Establishing a multiplicity theorem or a canonical section and accounting for complementary sectors are separate questions. The perturbative density argument does not address both lags larger than (1), and the equal-lag singular case is excluded. No numerical replay by itself verifies the analytic estimates or the model’s full Sine₂ law.
