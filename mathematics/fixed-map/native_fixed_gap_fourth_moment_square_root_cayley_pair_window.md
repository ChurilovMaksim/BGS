# Fixed-gap fourth moment of native spectral blocks and square-root transfer of the arithmetic pair law

**Registry:** BGS-TRACE-2009. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.

## Statement

Let \(p=41,\ N=p^n,\ T=5p^{n-1},\ a_*=N/T=41/5\). Use the same native zero-characteristic bare \(M_N\) and its exact split position basis as in BGS-TRACE-1998. Let \(A_N\) be the actual kick, or more generally any Hermitian array of split Weyl sums
\[
 A_N=\sum_{a,b\in(\mathbb Z/N)^\times}\alpha_{a,b,N}W_N(a,b),
 \qquad \sup_N\sum_{a,b}|\alpha_{a,b,N}|\le C_0.                 \tag{1}
\]
Both the translation and the linear phase frequency in each term are units. Labels and coefficients may depend on \(N\); no support-cardinality bound is needed. The fixed finite native generator belongs to (1) by the unit quadratic-form check of TRACE-1998. Put \(U_N(t)=e^{iNtA_N}M_N,\ u=N^2|t|\). Then:

1. On \(0\le u\le b_N=o(\sqrt N /(\log(2N))^{7/4})\), each compact Lipschitz or finite hard rectangle second factorial test with the uniform common origin converges to the exact bare arithmetic pair law. The global canonical squared-tent statistic \(V_N\) of the native map also converges to its bare non-CUE value in this window. For a general kick (1) on the same bare family the bare limit is the same. In particular every \(b_N=O(N^{1/2-\eta})\), \(\eta>0\), is covered. This attains the polynomial exponent of the earlier *weak-process-only* corridor, not its logarithmic endpoint.
2. For each fixed \(k\ge3\), every compact Lipschitz or finite hard rectangle common-origin \(k\)-factorial statistic transfers on \(0\le u\le b_N=O(N^{1/3+1/(3k)-\eta})\) for any \(\eta>0\). This is separate convergence at each fixed \(k\); it does not assert growing-order control or all orders up to the square-root corridor.

The new arithmetic estimate, for the depth block mass \(m^{(r)}_{ll'}\) defined below, is uniform in the gap \(d\) and the depth \(r\):
\[
 \frac1N\sum_{l'\bmod T}\bigl(m^{(r)}_{l'+d,l'}\bigr)^2
 \le C_{p,C_0}\,(1+n)N^{-2}.                                  \tag{2}
\]
This is an average of fourth powers of matrix elements at a *fixed bare tooth difference*. It is not a uniform pointwise square-root bound at a cubic saddle. The actual distinction from BGS-TRACE-2004 is that the two cycle characters are **correlated** along a fixed gap: their reduced discriminant is affine with unit slope. The canonical conclusion is for a varying coupling corridor; it does not include literal fixed nonzero \(\tau\), or decide fixed-map BGS.

## 1. Tooth characters move together

Use \(E_r\) for the depth-\(r\) split position annulus, \(P_l\) for a bare tooth, and \(P_{l,r}=P_l E_r\). Set \(L_0=E_0 A_NE_0,\ L_r=E_0A_NE_r\) for \(r\ge1\). Unit translation and Hermiticity give \(A_N=L_0+\sum_{r=1}^n(L_r+L_r^*)\). Set \(m^{(r)}_{ll'}=\|P_lL_rP_{l'}\|_{\rm HS}^2\) in the unnormalized Frobenius norm. Each contributing depth tooth has rank at most eight, the depth-\(n\) tooth at most one. For each depth \(r<n\) put \(m=n-r\); \(l'=p^r v\) ranges over the source subgrid, \(v\bmod 5p^{m-1}\), exactly once. Choose the integer target lift \(l=p^r v+d\), not a second unrelated character. We write \(v_p(0)=\infty\).

In the split picture \(\lambda\) acts by dilation, has order \(5p^{m-1}\) at level \(p^m\), and \(\nu=\log(\lambda^5)/p\) is a \(p\)-adic unit (for \(n\ge2\) this follows from exact order at level \(p^2\); finitely many smaller \(n\) are absorbed). Any lift of the split factor to \(\mathbb Z_p^\times\) agreeing modulo \(p^n\) can be used. The tooth character restricted to \(\lambda^5\) has value \(e_{p^{m-1}}(\pm v)\) on the source, and \(e_{p^{n-1}}(\pm l)\) on the target. On \(1+p\mathbb Z_p\) all of the eight coset-character extensions have the same restriction, since \(\lambda^5\) generates the entire principal-unit subgroup modulo \(p^m\). Thus in the entry convention of the cubic stationary-phase companion to TRACE-1998, the two logarithmic slopes can be taken exactly
\[
 c=\kappa v,\qquad \widetilde c=-\kappa(p^r v+d),
 \qquad \kappa=\pm\nu^{-1}\in\mathbb Z_p^\times .              \tag{3}
\]
The sign depends only on the chosen direction of dilation and which eigenstate is conjugated. Only their opposite signs and the same unit factor are used. Slopes differing by \(p^{m-1}\) (respectively \(p^{n-1}\)) give the same character because the logarithms are divisible by \(p\). This also justifies the lifted \(l\) across a wrap. Constant coset phases of modulus one have no effect.

First take one unit Weyl term with split shift \(a\), frequency \(b\); choose the variable so the source position is \(p^r x\), the depth-zero target \(a+p^r x\), where \(x\) and \(a+p^r x\) are units. One can reverse the Weyl by adjoint to obtain this convention; a sign change of \(a,b\) does not affect their unit property. The cycle character and coset expansion in TRACE-1998 reduces an entry to finitely many phase sums, with bounded total coefficient mass. There are only \(p\) ordinary residue classes for \(x\bmod p\). On each allowed class the unnormalized local logarithmic phase, in modulus \(p^m\), has derivative with denominator \(D=x(a+p^r x)\) unit and numerator
\[
 P_0(x)=b p^r x^2+(ab-\kappa d)x+a\kappa v.                  \tag{4}
\]
This follows by multiplying \(b+c/x+\widetilde c/(a+p^rx)\) by the denominator and inserting (3). The key cancellation is in the *middle* coefficient. The entry is \(O_p(p^{-r/2})\) times the complete normalized sum \(p^{-m}\sum_x e_{p^m}(f(x))\): the exact cycle normalization is \(1/\sqrt{T_rT_0}\) with \(T_r=5p^{m-1}\). In particular its absolute square is always \(\le C_p p^{-r}\).

## 2. Refined elementary stationary-phase bound

Recall the Taylor/Gauss-sum proof in the [cubic stationary-phase companion](native_cubic_stationary_phase_sharper_cayley_factorial_corridor.md), §2. We detail the discriminant refinement needed here. Let \(P=P_0/p^e\) be primitive of degree at most two, \(e<m,\ M=m-e\); on one admissible mod-\(p\) class the reduced phase \(g\) has derivative \(P/D\). The normalization is by the full modulus \(p^M\), not the number of admissible residues; restriction and all bounded coset combinations cost a fixed factor. As in that proof, Taylor integration of the integral power series for \(P/D\) shows the original \(p^m\)-sum can be reduced to the \(p^M\)-sum on this residue class, up to a constant phase. If the quadratic and linear coefficients are both nonunits and the constant is a unit, the sum is zero for \(M\ge2\): splitting the last digit gives the nontrivial additive sum with slope \(g'\) a unit. If the quadratic leading term is a nonunit and the linear coefficient is a unit, the sum is \(O_p(p^{-M/2})\). If its leading coefficient is a unit and discriminant is \(\Delta\), the normalized sum \(S\) satisfies
\[
 |S|^2\ \le C_p\,p^{-M}\,
       p^{\min(v_p(\Delta)/2,\ M/3)} .                         \tag{5}
\]
In particular the worst double stationary point still permits a cubic loss.

Here are the details for the latter two estimates. Bounded \(M\le6\) follows by increasing the constant. Otherwise put \(H=\lceil M/3\rceil,\ L=M-H,\ B=M-2H\), so \(1\le B\le H,\ H-B\le2\). Expand around centers \(x_0\bmod p^H\) in the chosen residue class. All terms of degree at least three vanish modulo \(p^M\): the \(j\)th term has valuation at least \(jH-v_p(j)\ge3H\) for \(j\ge3,\ p=41\). The inner normalized quadratic Gauss sum is zero unless \(v_p(P(x_0))\ge\min(H+b_0,L)\), where \(b_0=v_p(g''(x_0))\); otherwise its modulus is at most \(p^{-(B-b_0)_+/2}\), including a zero quadratic coefficient. This is obtained by factoring the content of the quadratic Gauss sum, using last-digit orthogonality in the unsolvable linear case and completing the square in the unit quadratic case; the former companion proves the exact finite identity.

If \(b_0<B\), then \(v_p(P'(x_0))=b_0\) because \(g''=P'/D-PD'/D^2\) and \(v_p(P)\ge H+b_0>b_0\). With unit leading coefficient \(A\), the identity \((P')^2-4AP=\Delta\) forces \(v_p(\Delta)=2b_0\). There are at most two surviving centers: dividing the identity by \(p^{2b_0}\) fixes the unit square of \(P'(x_0)/p^{b_0}\) modulo \(p^{H-b_0}\), with at most two unit roots for odd \(p\), and \(P'\) is affine of unit slope modulo \(p^H\). Thus the total contribution of all such centers is \(O_p(p^{-H-(B-b_0)/2})=O_p(p^{-M/2+b_0/2})\). No summation over \(b_0\) is needed when \(v_p(\Delta)\) is fixed. With nonunit quadratic and unit linear coefficient only the simple case \(b_0=0\) survives and there is at most one root modulo \(p^H\); this establishes the simple estimate. If \(b_0\ge B\), then \(v_p(P(x_0))\ge L,\ v_p(P'(x_0))\ge B\). This is impossible in the simple case; with unit leading term it forces \(v_p(\Delta)\ge2B\) and at most \(p^{H-B}\le p^2\) centers. Their contribution is \(O_p(p^{-H})\), hence \(O_p(p^{-M/2}p^{\min(v_p(\Delta)/4,M/6)})\) because \(0\le M/3-B\le2\). These cases imply (5). They do not assume simple roots in the caustic case.

## 3. Fourth powers at a fixed spectral difference

Let \(h=\min(r,v_p(ab-\kappa d))\) and \(e=\min(h,v_p(v))\). This \(e\) is precisely the coefficient content valuation in (4), including \(v=0\). All headroom for division refers to the phase modulus \(m=n-r\).

* If \(e\ge m-1\), necessarily \(r\ge m-1\) and \(v\) is one of at most five multiples of \(p^{m-1}\) modulo \(5p^{m-1}\). The trivial fourth-power bound \(C_p p^{-2r}\) on these teeth contributes at most \(C_p p^{-2r}/N\le C_p/N^2\), since \(2r\ge n-1\). This includes \(m=1\) and the unoscillatory modulus. The \(r=n\) singleton is treated separately: only \(l'=0\) is present and the squared entry is \(O_p(1/N)\) by the cycle normalization against one position.
* Suppose \(e<m-1\). If \(e<h\), the reduced quadratic and linear coefficients are nonunits and the constant term is a unit, so there is no contribution by the nonstationary case. If \(e=h<r\), the leading coefficient is a nonunit and the linear coefficient is a unit. The squared entry is at most \(C_p p^{-r}p^{-(m-e)}=C_p p^e/N\), and only \(v\) divisible by \(p^e\) are possible. Such active indices have density at most \(C_p p^{-(r+e)}\) among *all* \(T\) teeth. For this fixed \(d,r\) there is only one possible \(e=h\) here. The fourth-power contribution is consequently \(\le C_p N^{-2}p^{e-r}\le C_pN^{-2}\).
* The remaining case is \(e=h=r<m-1\), so \(M=n-2r\ge2\). Write \(v=p^r w\). The actual reduced discriminant is exactly
  \[
       \Delta(w)=\bigl((ab-\kappa d)/p^r\bigr)^2-4ba\kappa w.  \tag{6}
  \]
  Its slope is a unit, even if the offset is zero or arbitrarily highly divisible by \(p\). As \(w\) runs through \(5p^{M-1}\) consecutive integers, the proportion satisfying \(p^s\mid\Delta(w)\) is exactly \(p^{-s}\) for \(0\le s\le M-1\). In particular
  \[
   \frac1{5p^{M-1}}\sum_w p^{\min(v_p(\Delta(w)),2M/3)}
                         \le C_p(1+M).                         \tag{7}
  \]
  For \(M\ge3\) the ceiling of \(2M/3\) is at most \(M-1\); layer summation follows by counting one residue per \(p^s\); \(M=2\) is bounded separately. By (5) the squared entry is \(\le C_p(p^r/N)\,p^{\min(v_p(\Delta)/2,M/3)}\). Its fourth power carries \(p^{2r}/N^2\), canceled by the density \(C_p p^{-2r}\) of the allowed source teeth. Equation (7) now gives \(C_p(1+n)/N^2\). This cancellation would be lost if the worst caustic were charged at every tooth.

This proves (2) for the scalar entries of a single Weyl. Passage to the depth block costs only the fixed number of cycle states and coset characters by Cauchy. More explicitly \(\bigl\|\sum \alpha W\bigr\|_{\rm HS}^2\le C_0\sum|\alpha|\|W\|_{\rm HS}^2\) on each block; use Minkowski in the normalized tooth \(\ell^2\) norm for the resulting nonnegative masses. The bound is uniform per Weyl independently of \(a,b\). This proves (2) for (1) with no maximum over a growing support inside the fourth moment.

## 4. Inertia, counts, and spectral statistics

Fix \(0<\epsilon<\min(1,a_*/8)\). At either family of cuts \(\theta_j^\pm=\theta_j\pm2\pi\epsilon/N\) take the nonnegative weight \(g(j-l)=|\cot((\theta_j^\pm-\theta_l)/2)|\) on the cyclic tooth lattice, \(L_\epsilon=\epsilon^{-1}+\log(2N)\). Define \(Q_{r,j}=\sum_{l,l'}m^{(r)}_{ll'}g(j-l)g(j-l')\). Translating both indices as the cut moves, Minkowski and (2) give
\[
 \|Q_r\|_{2,N}\ \le\!
 \sum_{x,y}g(x)g(y)
  \left[\frac1N\sum_j(m^{(r)}_{j-x,j-y})^2\right]^{1/2}
 \le C N \sqrt{1+n}\, L_\epsilon^2,                           \tag{8}
\]
where \(\|z\|_{k,N}^k=N^{-1}\sum_{j\bmod T}|z_j|^k\) and \(\sum g\le C N L_\epsilon\). The fixed gap within the bracket is \(y-x\); independent sampling of the characters is not used.

Let \(D_j^\pm\) be the absolute inertia shift at the cut for the Cayley pencil (the \(D_j^\pm\) notation of TRACE-2004, not the polynomial denominator above). The parts \(L_r,L_r^*\) have disjoint row/column annuli even after the Cayley weights, so the weighted squared Frobenius mass is \(Q_0+2\sum_{r=1}^n Q_r\). Apply the threshold-one Frobenius inertia bound of TRACE-1998 to \(X=\tan(Nt A_N/2)=(Nt/2)A_N+E\). In the announced windows \(Nt=o(1)\). The correction satisfies \(\|E\|_{\rm HS}^2\le C N |Nt|^6\); its weighted squared Frobenius norm summed over all cuts is \(\le C u^6 N^{-3}(1+\epsilon^{-2})\) as in TRACE-1998, from the sum of squared cut weights and Cauchy. Its normalized tooth \(\ell^2\) norm is thus \(\le C u^6 N^{-7/2}(1+\epsilon^{-2})\). The Hilbert--Schmidt triangle square costs a factor two. Summing (8) and using \((Nt)^2=(u/N)^2\) gives
\[
 \|D^\pm\|_{2,N}
 \le C(1+n)^{3/2} \frac{u^2}{N}L_\epsilon^2
             + C u^6N^{-7/2}(1+\epsilon^{-2}).                 \tag{9}
\]
For each fixed \(\epsilon\), the first announced corridor makes (9) tend to zero uniformly. In particular the \(7/4\) log power comes from the \(3/2+2\) powers paid in the first term, not from suppressing a logarithmic loss.

For \(k\ge3\), combine (9) with the uniform in \(j\) rank-deleted bound (7) of [TRACE-2004](native_depth_rank_deletion_uniform_factorial_cayley_window.md),
\[
 \max_j D_j^\pm\le C\bigl[1+n+u^2N^{-2/3}L_\epsilon^2+
                        u^6 N^{-3}(1+\epsilon^{-2})\bigr].     \tag{10}
\]
For (1) the proof of that bound is unchanged: at each cut the near part removes at most two rank-eight channels per depth, not one per Weyl atom, and the far masses are bounded per block by the uniform cubic estimate and the coefficient \(\ell^1\) bound. All operator norm bounds use \(\|A_N\|\le C_0\). If using the summed mass cross-check \(F_d^{(r)}\) from TRACE-1998, expand pairs of Weyls: each ordered pair matches the translation coordinate at at most one dilation time modulo \(T\), so the coefficient sum costs at most \(C_0^2\), not the number of labels.

Since \(N^{-1}\sum(D_j^\pm)^k\le(\max D_j^\pm)^{k-2}\|D^\pm\|_{2,N}^2\), at fixed \(\epsilon\) and at exponents \(u\le N^\alpha,\ \alpha<1/2\), the potentially growing power has exponent \(4\alpha-2+(k-2)\max(0,2\alpha-2/3)\). If \(\alpha>1/3\) this is \(2k\alpha-2(k+1)/3<0\) precisely when \(\alpha<1/3+1/(3k)\). If \(\alpha\le1/3\) it is already negative. Both cubic correction terms are negligible on these windows: in (9) its ratio to the primary term is \(O_\epsilon(u^4 N^{-5/2})\) at \(u>0\), and in (10) the correction is \(O_\epsilon(1)\). Fixed logarithmic powers are absorbed by the announced exponent margin.

For clarity, transfer uses the exact half-open counts of TRACE-1998, §§4–5, including actual eigenvalues coinciding with bare antipodal poles. Bare tooth neighborhoods have count \(r_j=\operatorname{rank}P_j\); intertooth gaps have zero bare count. Destination count errors are bounded by \(D_j^-+D_j^+\) on the neighborhood and \(D_j^+ +D_{j+1}^-\) on the gap. Match the minimum source/target count at each tooth, displacement at most \(\epsilon\) in unfolded units. The unmatched source and destination bin occupancies have normalized \(\ell^k\) norms tending to zero by the just-established cut bounds. The good bins have bounded normalized fixed moments by the bare depth multiplicity formula; good arrivals lie within \(\epsilon\). Discrete Hölder and finite-radius Young estimates make all bad-containing local factorial terms vanish. The common-origin tests on good tuples differ by \(O_f(\epsilon)\) (for hard rectangles use boundary-origin strips); send \(\epsilon\downarrow0\) after limsup. For the global canonical test, separately use TRACE-1977/1984's summable bin-distance majorants of the Fourier kernel and its derivative: good-good change \(O(\epsilon)\), bad-good and bad-bad vanish by \(\ell^2\) and Young at both endpoints. Weak convergence alone would not justify this step.

## 5. A genuine restriction on the broader statement

Dropping all unit-label control is false even with bounded Wiener mass. Let \(A_N=\mathbf1_{p\mid x}\), diagonal in the split picture. It is the average of \(p\) diagonal Weyls \(W(0,jp^{n-1})\) and commutes with the bare dilation. Fix \(0<\sigma<a_*/2\), and set \(t_N=2\pi\sigma/N^2\). The depth-zero teeth remain fixed whereas every positive-depth tooth moves by precisely \(\sigma\) in unfolded turns. At each of the \(T/p\) teeth that also carry depth one, the eight depth-zero states and eight depth-one states yield at least \(64T/p\) distinct ordered pairs at gap \(\sigma\), with density bounded below independently of \(n\ge2\). A nonnegative compact pair test supported at differences in a small interval around \(\sigma\), away from \(0\) and all multiples of \(a_*\), sees no bare pairs but a positive actual common-origin contribution: for each such pair its origin integral is a fixed positive number divided by \(N\). This counterexample does not claim that every nonunit kick fails. In (1), the transferred bare process itself has no off-tooth gaps in \((0,a_*)\), unlike the Sine\(_2\) pair process, whose density is positive on each compact interval in that open set. The bare global constant and its strict separation from \(8/3\) are those already calculated for this native tower; they were not postulated from pair convergence.

**Scope and dependencies.** TRACE-1458 split cycles and depth multiplicities; TRACE-1973's actual support check as used by TRACE-1998; TRACE-1977/1984 global Fourier bounds; TRACE-1998 and its cubic stationary-phase companion; TRACE-2004 uniform rank-deleted inertia cap and the earlier summed Cayley theorem cited there. No newly imported arithmetic estimate. Finite tests separately cover residue counts, discriminant algebra, small numerical cycle transforms and nonunit control; a finite Lean kernel covers selected algebra, not the analytic stationary phase, the spectral statistics limit or BGS. This theorem is a varying-coupling arithmetic obstruction, not a sharp crossover or a result at fixed \(\tau=10^{-80}\).
