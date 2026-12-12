# Two Gaussian graphs and vanishing signed mass in the intrinsic hard cell

**BGS-TRACE-600.** 12 December 2026. The baseline is the [fixed classical half-density cell](physical_native_four_switches_intrinsic_cell.md). Use all assumptions and exact normalizations of that note. These are actual ordered distinct primitive orbits, with no numerical phase mask, and with one selected, classical, non-affine hard cell. No estimate here transfers to the affine cell, its full complement, other reconnections or the entire trace discrepancy.

## 1. Statement

Let \(\sigma=99/100\), \(r=r_N=(2\pi N)^{-1/2}\), \(h=r^2\), and \(m\asymp N\) on a fixed positive compact band, for the original pinned physical map and odd \(N\). Take all four source strings of lengths at least \(20J\), \(J=\lceil C_*\log N\rceil\) with \(C_*\) sufficiently large, and the good source criterion of the baseline. Use the same fixed normalized classical half-density chart and \(d\le |x|\le2d,\ |xy|\le\pi\) at both encounter pairs, before any deletion of orientations except the prescribed pre-cell tie rule. The signed sum has \(m^2\) ordinary rooted pairs per unrooted pair.

1. With the **original** lexicographic oriented length word, followed by the **original** least-\(p_A\) tie rule, the signed subtotal satisfies
\[
 |T_\pi|=O(N^{-1/2}).
\]
2. Upon omitting rotationally tied length words, or using the alternative **geometric sign tie rule** of §6, the stronger bound is
\[
 |T_\pi|=O(N^{1-2\sigma})=O(N^{-49/50}).
\]
The rule still includes every cyclic length type; only the tie-breaker changes. This second estimate is not asserted for the original all-equal tie convention by a positivity argument.
3. The two positive and half-action asymptotics of the baseline remain unchanged:
\[
 T_{\rm abs}\sim(\log2)^2m^5/(6N^2),\qquad \Re T_{\pi/2}\sim(\log2)^2m^5/(6\pi^2N^2).
\]
The signed gain is in **absolute unnormalized** units within this selected sector. It is not a bound for unselected pairs.

The new step uses the physical right and dual Gaussian graphs on opposite temporal half-lines, with their nonzero common-point correction. We estimate the four-corner homoclinic difference of the first phase jet to order \(r^{2\sigma}\), not merely \(r^\sigma\). A deliberately weaker proof of Claim 1 uses only \(C^{1,1/2}\) foliations and \(C^{3/4}\) Gaussian jets; see §7.

## 2. Uniform frame and base constants

Let \(\lambda=3+2\sqrt2\); set \(\rho_*=5.828,\ B=5.829,\ q=.172\). The derivative estimates in physical_exact_tripling_pressure_sign.md and physical_edge_sine_variance.md §2, followed by inversion, give the adapted-coordinate deviation of \(DF\) from \(\operatorname{diag}(\lambda^{-1},\lambda)\) and of \(DF^{-1}\) from its inverse smaller than \(10^{-70}\). Hence \(\operatorname{Lip}F^{\pm1}\le B\), and on the narrow projective cone of slopes of absolute value below \(1/10\) the expanding component of the image of the unit graph vector is larger than \(\rho_*\). In the oriented symplectic gauge \(E_z=(e^u_z,e^s_z)\) of the baseline, \(DF(z)e^u_z=r_1(z)e^u_{Fz}\), \(DF(z)e^s_z=r_1(z)^{-1}e^s_{Fz}\), with \(r_1\ge\rho_*\). In particular the first relation uses the eigenbasis sup unit gauge, not a rescaling by an arbitrary Euclidean position-dependent factor.

The positive inequalities needed below are
\[
 q B^\sigma<1,\qquad B^\sigma<\rho_*,\qquad B^{1+\sigma}<\rho_*^2.
\tag{1}
\]
They are exact integer comparisons in the replay. The projective transform has fibre derivative bounded by \(\rho_*^{-2}\) by determinant one. Repeating the differentiated graph-transform estimate of the baseline with (1) gives \(C^{1,\sigma}\) line fields and \(C^{1,\sigma}\) product charts, uniform on a finite atlas. For clarity, if \(D f_n\) are the derivatives of smooth slope iterates, their sup recurrence has coefficient \(B/\rho_*^2<1\). Their differences converge geometrically because the other coefficients depend smoothly on the exponentially converging slopes (and not their derivatives). The \(\sigma\)-seminorm recurrence has coefficient \(B^{1+\sigma}/\rho_*^2<1\); terms involving the bounded first derivatives, with smooth base and uniformly Lipschitz coefficients, are bounded independently of \(n\). This proves the claimed regularity. Flow along the \(C^{1,\sigma}\) line fields and use transverse local intersections to get the product charts. The axis reparametrizations of the baseline preserve this exponent, since they integrate positive \(C^\sigma\) densities.

## 3. The jet regularity with one preferred differentiable direction

Use gaussian_cocycle_and_modulus.md (5.1)–(5.6), (7.1), (8.1)–(8.7). Write \(s=\sqrt h\), so that the kernel \(K_s\) has finite jets \(K_0+sK_1+s^2K_2+O(s^3)\). In the fixed Hilbert trivialization, the three coefficient kernels have uniformly bounded base derivatives of all fixed orders needed here: each is a finite polynomial in the Gaussian variables times a uniformly decaying Gaussian, with coefficients from spatial derivatives of the analytic centered phase and amplitude and of its first \(h\) jet. Cauchy estimates on a strictly smaller strip and the centered deck identities apply to these finite jets, not to an unproved operator derivative at \(h=0\). The same majorants prove the bounds in Hilbert–Schmidt norm and hence operator norm.

For a Banach-valued section \(w\) let \(\mathscr U\) mean \(w\in C^\sigma\) on the base, differentiable along the unstable integral curves with derivative \(D_u w\in C^\sigma\) on the base. Define \(\mathscr S\) by using \(e^s\) instead. These definitions are in the fixed ambient Hilbert trivialization and global frame gauge. They are preserved by composing with \(F^{\pm1}\) and by smooth maps with bounded first two derivatives on the bounded ranges under consideration. For instance
\[
 D_u(w\circ F^{-1})(x)=r_1(F^{-1}x)^{-1}(D_uw)(F^{-1}x).
\tag{2}
\]
The analogous contraction is \(D_s(w\circ F)(x)=r_1(x)^{-1}(D_s w)(Fx)\).

Let \(v_s(z)\) and \(u_s(z)\) be the actual normalized right vector and left functional of (5.3)–(5.5), with \(e_0^*v_s=1,\ u_s e_0=1\). Their coefficients through order \(s^2\) belong respectively to \(\mathscr U\) and \(\mathscr S\). Here is a verification.

* The zeroth right graph, starting from the fixed constant section, iterates by \(w_{n+1}(x)=g_{F^{-1}x}(w_n(F^{-1}x))\), where \(g\) is the zeroth fibre map and \(\|D_w g\|\le q\). Denominators are bounded away from zero by (5.1)–(5.4). The usual sup and Hölder iteration with coefficient \(qB^\sigma<1\) gives uniform \(C^\sigma\) bounds and uniform convergence. Differentiating along \(e^u\) gives, with \(z=F^{-1}x\),
\[
 D_u w_{n+1}(x)=r_1(z)^{-1}
 \left[(D_{u,\mathrm{base}} g)_z(w_n(z))
            +(D_w g)_z(w_n(z))\, D_u w_n(z)\right] .
\tag{3}
\]
The sup coefficient for the unknown derivative is \(q/\rho_*<1\). The remaining coefficients converge uniformly, with errors bounded by a constant times \(\|w_n-w_{n-1}\|_\infty\), and have uniformly bounded \(C^\sigma\) norm by the kernel regularity. Thus the derivatives converge uniformly and have bounded \(C^\sigma\) seminorm by the contraction coefficient \(qB^\sigma/\rho_*<1\) and the uniform sup bound. Integrating along the unstable field shows the limiting derivative is the derivative of the limiting graph, not just a formal differentiated section.
* For \(j=1,2\), the order-\(s^j\) graph equation has the form \(w_j(x)=A(x)w_j(F^{-1}x)+g_j(x)\) with \(\|A\|_\infty\le q\). Both \(A\) and \(g_j\) belong to \(\mathscr U\) by induction: the dependence is through the zeroth graph derivative, lower graph jets and the smooth kernel coefficients, with no inversion of a vanishing denominator. Iterating this affine equation from zero repeats exactly the argument above, including the derivative coefficient \(q/\rho_*\). The sup solution agrees with the unique finite jet of the full contraction in §7 of the Gaussian source.
* The dual graph uses future base \(Fx\) in the adjoint normalized recurrence, with the same fibre derivative bound \(q\) and a complex-linear functional, not a newly conjugated power series. In its derivative along \(e^s\), use \(r_1(x)^{-1}\) in place of \(r_1(z)^{-1}\); at fixed \(x\) the derivative of the base kernel contributes a separate bounded term. This gives membership of the dual jets in \(\mathscr S\).

In the equations below let the logarithm always be the branch near 1. Put
\[
 \begin{split}
 \gamma_s(z)&=e_0^*K_s(z)v_s(z),\\
 \delta_s(z)&=u_s(Fz)K_s(z)e_0,\qquad c_s(z)=u_s(z)v_s(z),\\
 b_R&=\Im[s^2]\log\gamma_s,\qquad
 b_L=\Im[s^2]\log\delta_s,\qquad c_*=\Im[s^2]\log c_s .
 \end{split}
\tag{4}
\]
All three zeroth scalars are positive; the denominator bounds and \(|c_s-1|\le(2.5\cdot10^{-4})^2\) follow from the graph estimates. Here \([s^2]\) is the coefficient, **not** the second derivative without the factor \(1/2\). The right jet \(b_R=b_1\) of the baseline belongs to \(\mathscr U\), the left jet \(b_L\) belongs to \(\mathscr S\), and \(c_*\) is a smooth bounded expression in the right and left jets at the same point. Norms of this expression and its first two derivatives on the needed range are uniformly bounded: one can work locally around the actual bounded jets, using the uniform lower bound on the zeroth pairing (the jet range is compact by continuity on the compact base). From \(K_s(z)v_s(z)=\gamma_s(z)v_s(Fz)\) and \(u_s(Fz)K_s(z)=\delta_s(z)u_s(z)\), the **exact** identity is
\[
 \gamma_s(z)c_s(Fz)=\delta_s(z)c_s(z),\qquad
 b_R=b_L+c_*-c_*\circ F .
\tag{5}
\]
The sign and the endpoint in (5) matter.

## 4. A mixed-difference estimate on the actual four corners

For \(a,b\) in one scaled cell, let \(R,S\) be the opposite bracket corners from the baseline. Define
\[
 \Delta_i f=f(F^iR)+f(F^iS)-f(F^ia)-f(F^ib).
\]
The rectangle in the normalized chart at \(a\) has horizontal and vertical sizes \(O_d(r)\), including on the zero-action line. On any uniformly small product rectangle of sizes \(U,V\), an \(\mathscr U\) section has
\[
 \|\Delta_0 f\|\le C |U|\,|V|^\sigma .
\tag{6}
\]
Indeed \(\partial_u(f\circ\Psi)=A\,(D_u f)\circ\Psi\) is \(C^\sigma\); integrate the difference of this derivative on the two horizontal sides. For \(\mathscr S\) the bound is \(C|V||U|^\sigma\). The assertions allow either sign of the lengths.

Take \(t\ge1\) and \(F^{-t}\) of the rectangle. As long as \(t\le L=\lfloor\log(c/r)/\log B\rfloor\) with small fixed \(c\), the entire rectangle is in a uniform product patch by the global Lipschitz bound and its initial diameter. The horizontal sides have lengths \(O(r\rho_*^{-t})\) by unstable contraction along them, and vertical sides are \(O(r B^t)\). Images are still leaf segments in the same patch. Therefore
\[
 \sum_{1\le t\le L}|\Delta_{-t}b_R|
   \le C r^{1+\sigma}\sum_{1\le t\le L}(B^\sigma/\rho_*)^t
   \le C' r^{1+\sigma}.
\]
For \(t>L\), the horizontal leaves alone contract and \(D_u b_R\) is bounded globally. Integrate along those two contracting arcs even when the vertical sides are no longer in one patch. The tail is \(O(r\rho_*^{-L})=O(r^{1+\sigma})\) by (1). The positive-time sum for \(b_L\) obeys the identical estimate with stable and unstable interchanged, including date zero.

The four-corner difference of \(c_*\) at zero is \(O(r^{2\sigma})\). To see this, stack the right and left jets into one vector \(\mathcal V\). The four values have diameter \(O(r^\sigma)\), and \(\|\Delta_0\mathcal V\|=O(r^{1+\sigma})\) by (6) and its stable analogue. A common first-order Taylor expansion of the smooth expression for \(c_*\) at \(\mathcal V(a)\) gives the bound
\(C(r^{1+\sigma}+r^{2\sigma})\). This is not a claim that \(c_*\) is differentiable simultaneously in both directions.

Telescope (5) **only on nonnegative dates**. The terminal term \(\Delta_T c_*\) tends to zero, since there \(R,b\) and \(S,a\) approach each other by stable contraction. The nonzero central term has the positive sign:
\[
 D_{b_1}(a,b)=
       \sum_{t\ge1}\Delta_{-t} b_R+
       \sum_{t\ge0}\Delta_t b_L+\Delta_0 c_*
       =O(r^{2\sigma}).
\tag{7}
\]
No transversally smooth derivative of a one-sided rough section is asserted. Using the usual uniform \(C^{1/2}\) error and the \(O(h^2)\) sup remainder in \(\theta_h=h b_1+O(h^2)\), split the bilateral tail at \(40\log N\). This gives
\[
 |D_{\theta_h}|\le C(hr^{2\sigma}+h^2\log N)=O(N^{-1-\sigma}),
 \qquad |D_{p_h-p_0}|=O(N^{-2}\log N).
\tag{8}
\]
Both hold pointwise on the pair, without averaging.

## 5. Error budget and the original lexicographic ties

Retain the baseline's exact factors (14)–(19), including \(D_{p_h-p_0}\). At the single factor \(H=\pi\), the physical-area integral of the classical part vanishes separately for each sign of \(u\) and each base \(a\). By (8) and the \(O(N^{-1})\) positive local mass, the true local signed factor against the product equilibrium law is
\[
 O\left(N^{-1}(N^{-1-\sigma}+N^{-2}\log N)+N^{-3}\log N\right)
 =O(N^{-2-\sigma}).
\tag{9}
\]
The last summand is the single-pair measure-comparison error, not a relative estimate for a vanishing signed factor. The four separated positions first factorize **at \(h\)**, before (9) is applied; all unstructured errors including coding boundaries, bad roots, finite-to-infinite collars, and imprimitive targets can be \(O(N^{-10})\) per schedule as in the baseline. Thus generic length schedules including target rotations total
\(O(m^5N^{-4-2\sigma}+m^5N^{-10})=O(N^{1-2\sigma})\).
The positive and half-width leading constants are unchanged.

For twofold rotational ties, the extra ordering mark depends only on the first independent pair. It may be treated absolutely, hence total \(O(m^3 N^{-1} N^{-2-\sigma})=O(N^{-\sigma})\) by (9) on the second pair. The seam and equality strips are as in §8 of the baseline.

For the single all-equal length word, denote \(a=p_A,\ b=p_B,\ f=p_C,\ e=p_D\) and use subscripts 1 for the first torus coordinate in \([0,1)\). Here the \(O(m^2)\) placements permit a simpler argument. The exact lexicographic mark agrees almost everywhere for independent area with
\[
 1_{\{a_1<f_1,\ a_1<b_1,\ a_1<e_1\}} .
\]
When transferring it, include all three coordinate equality strips and all four seams in the physical cylinder enlargement; the independent-area costs without the cells are \(O(N^{-14})\) by choosing sufficiently fine words. This also handles exact first-coordinate equalities of discrete orbit points. At this multiplicity only, the joint four-cylinder relative comparison (17) can now be used directly, costing \(O(N^{-4}\log N)\) per placement against the two absolute test masses. Dropping \(D_{f_h}\) and \(D_{\theta_h}\) in the two factors costs \(O(N^{-3-\sigma})\) per placement by (8). We may evaluate the resulting **classical** area integral up to those errors.

Replace the displayed mark by \(1_{\{a_1<f_1,\ a_1<b_1\}}\). Its disagreement inside the cells is confined to the region where \(|a_1-b_1|\le C_d r\) or \(b_1\) is within \(C_dr\) of a seam: the second cell forces torus distance between \(b,e\) at most \(C_dr\). The independent area of such base points \((a,b)\) is \(O(r)\), and each of the two remaining conditional partner masses, at fixed base, is \(O(N^{-1})\). Thus the error is \(O(r N^{-2})\) per placement. The replacement mark is independent of \(e\); integration of the second classical factor in \(e\) is identically zero at fixed \(b\) by (11) in the baseline. The total all-equal contribution is therefore \(O(m^2 r N^{-2})=O(N^{-1/2})\). If \(4\nmid m\) this exception is absent. This proves Claim 1 with the unchanged orientation and cell.

## 6. Alternative sign tie orientation, still allowing every length type

Only when there is a rotational tie in the least length word, take the following **pre-cell** orientation based on geometric signs. For a close encounter define its sign by the unstable component of the small displacement in the oriented moving frame at its first endpoint. If an endpoint is too far for this chart, or a zero or inconsistent sign prevents a unique choice, define a fallback by the baseline lexicographic rule; those ambiguities cannot occur in any admissible description for sufficiently large \(N\).

In a twofold tie choose the start with positive first-pair sign. In a fourfold tie choose the start with **both** signs positive. To justify that these select one label independently of any arbitrary initial naming, let the signs of both encounters be \((s,t)\). The four cyclic source labelings give
\((s,t),(t,-s),(-s,-t),(-t,s)\)
respectively: reversing a small displacement reverses the sign because its unstable component has magnitude \(\ge(d-o(1))r\) on the mask, while the change of endpoint frame contributes only \(O(r^2)\). Thus on any admissible rotated description there is exactly one allowed label among the tied names. This is a geometric orientation, not a cut determined from the measured phase. Force the orientation **before** testing both original hard masks; it need not select a different labeling just because that labeling alone would pass a hard boundary.

The first-pair positive condition is exactly \(x>0\) in the first scaled chart on the selected cell, and similarly for the second. Hence the independent-factor proof is unchanged, with the full single signed integral still zero on each retained sign branch. The twofold and fourfold schedules are now bounded per placement exactly as for untied words, and contribute no larger error. Their leading absolute and half-window impact remains negligible. This proves Claim 2. A change of orientation for the all-equal ties defines a different hard selection, which is why the two statements above are separated.

## 7. Lower-regularity fallback and finite controls

Using only \(C^{1,1/2}\) product charts, \(C^{3/4}\) right/dual jets and leaf derivatives, take \(\rho_*=5,\ B<6\). In (6) the cross exponent is \(1/2\), so both one-sided sums are \(O(r^{3/2})\); \(B^{1/2}<5\). The common-point Taylor remainder is again \(O(r^{3/2})\). Equation (9) then gives \(O(N^{-11/4})\) per signed factor, hence \(O(N^{-1/2})\) for the aggregate generic schedules. The lexicographic equal-length exception has the same \(O(N^{-1/2})\) estimate. This proves Claim 1 without the sharp frame exponent.

The independent standard-library replay at ../../computations/verification/replay_native_intrinsic_two_graph.py uses the required assertion guard. It tested 6,872 exact dual-number jet transfers with 225/225 wrong-sign and 225/225 missing-central-term mutations rejected, 52,360 four-length words (128 twofold and 8 fourfold ties), 837,760 switch-endpoint identities and 3,264 lexicographic rank permutations. Omitting the tie-breaker altogether would give 152 extra orientations. A separate exact rational counterexample uses the bare cat, period 87, and lengths \((21,23,17,26)\): shifting all four cuts by one gives precisely the same distinct primitive ordered orbit pair and passes the upper-only distance test at both schedules. This verifies why the nonzero unstable lower bound in the uniqueness argument is indispensable. It is not a counterexample to the annular theorem, a claim of literal finite-\(N\) entry into the asymptotic lag range, or a simulation of the nonlinear map. No Lean certificate of the analytic mechanism is claimed.

## Addendum: sharp decay without changing the lexicographic orientation

12 December 2026. Refinement of §5, with the original lexicographic pre-cell tie rule of the [baseline](physical_native_four_switches_intrinsic_cell.md).md. The new argument concerns only the single all-equal length word. All other words already have aggregate \(O(N^{-49/50})\) or better by the two-graph proof.

**Claim.** With the unchanged orientation, the entire selected signed subtotal satisfies
\[
 |T_\pi|=O(N^{-49/50}).
\]
No further conclusion for the full form factor is implied.

### A. Reduce only the all-equal word to a classical area integral

If \(4\nmid m\), there is no all-equal word. Otherwise that word has only \(O(m^2)\) placements including target rotations. As in §5 of the two-graph proof, the pressure-normalized periodic four-cylinder comparison and the auxiliary-period transfer to independent physical areas give, per placement, an unsigned error of \(O(N^{-4}\log N)+O(N^{-10})\) against the full pair test of absolute mass \(O(N^{-2})\); this loss is permissible at that reduced multiplicity. For the lexicographic comparisons one additionally pads enough to give first-coordinate uncertainty \(N^{-14}\), and charges all seam and equality strips under product area even without the cell. The quantum corrections \(D_{\theta_h}\) and \(D_{p_h-p_0}\) from (8) of the two-graph proof can now be dropped at cost \(O(N^{-3-\sigma})\) per placement, \(\sigma=.99\). The pressure scalar \(e^{mP_h}=1+O(N^{-1})\) stays outside the integral until after cancellation.

Let \(P=(a,f)=(p_A,p_C)\) and \(Q=(b,e)=(p_B,p_D)\) denote two independent area pairs. Write \(dP=dm_0(a)dm_0(f)\), and similarly for \(Q\). Use
\[
 L(P)=1_{\mathcal D_\pi}(P)
       \exp\big(-D_\phi(a,f)/2-2\pi iN j_a(a,f)\big).
\]
This is the classical part including, not discarding, the amplitude. It satisfies
\[
 \int L(a,f)dm_0(f)=0,\qquad
 \int |L(a,f)|dm_0(f)=2\log2/N
\tag{1}
\]
for every fixed \(a\), by the exact half-density flattening. For \(P^{\mathsf T}=(f,a)\), the phase action \(j_a(a,f)=j_f(f,a)\) on the common chart domain: the four local leaf edges are traversed in the same cyclic order beginning two corners later. Similarly \(D_\phi(a,f)=D_\phi(f,a)\) by the definition with both opposite jumps. It is the **hard annulus**, not these two factors, that may change when the pair is reversed.

### B. Two independent small errors multiply

Let \(M(P)=\min(a_1,f_1)\) and \(s(P)=\operatorname{sgn}(f_1-a_1)\), with first coordinates taken in \([0,1)\). Exact coordinate equalities are null for the area integral and were controlled separately under cylinder approximation. The required leading classical integral is
\[
 I=\int L(P)L(Q)\,\frac{1+s(P)}2\,
                   1_{\{M(P)<M(Q)\}}\,dP\,dQ .
\]
The term from \(1/2\) is \(\tfrac14(\int L)^2=0\) by exchanging the two pairs; this holds for a complex signed kernel, with no conjugation introduced. Put \(H(t)=\int_{M(Q)>t}L(Q)dQ\). The remaining term can be symmetrized with transposition of \(P\), because \(M(P)\) is invariant and \(s(P)\) changes sign:
\[
 I=\frac14\int [L(P)-L(P^{\mathsf T})]\,s(P)\,H(M(P))\,dP.
\tag{2}
\]
The two factors in brackets and in the tail each have a separate smallness.

* Uniformly for \(0\le t\le1\), \(|H(t)|\le C r_N/N\). Replace \(1_{\{M(Q)>t\}}\) by \(1_{\{b_1>t\}}\); the replacement integral is zero at each \(b\) by (1). Disagreement on the cell requires \(b_1\) within \(C_d r_N\) of either the threshold or a fundamental-domain seam, since \(e\) is \(O_d(r_N)\)-close on the torus. This set of \(b\)'s has area \(O_d(r_N)\), and each conditional inner absolute mass is \(O(N^{-1})\).
* \(\int |L(P)-L(P^{\mathsf T})|dP\le C r_N^\sigma/N\). On either selected orientation the normalized product chart satisfies \(E_a^{-1}(f-a)=(u,v)+O(r_N^{1+\sigma})\) by \(C^{1,\sigma}\) regularity, and \(U'=u+O(r_N^{1+\sigma})\) by (9) of the baseline with the improved exponent \(\sigma\) from §2 of the two-graph proof. The frame change on reversal is \(O(r_N)\) in norm, hence its effect on the small displacement is \(O(r_N^2)\). The reversed unscaled product coordinate therefore has \(|\bar u|\ge d r_N/2\) for large \(N\), so the reversed point is inside the wedge as well: \(|j|\le\pi r_N^2<C|\bar u|^2\) with the baseline \(C>16\pi/d^2\). The scaled \(x\) on reversal equals \(-x+O(r_N^\sigma)\), while the scaled action \(xy\) is unchanged exactly. The masks thus disagree only within \(O(r_N^\sigma)\) of the two radial annulus boundaries on a selected orientation. By the exact positive chart measure of (1), this costs \(O(r_N^\sigma/N)\); exchanging the orientation controls the other side. The phase and amplitude agree identically on the intersection, so no high-frequency phase estimate is needed.

Combining these bounds with (2) gives \(I=O(r_N^{1+\sigma}N^{-2})\). The total all-equal contribution, including the errors from §1, is
\[
 O(m^2r_N^{1+\sigma}N^{-2}+m^2N^{-3-\sigma}+m^2N^{-4}\log N)
 =O(N^{-199/200}).
\]
This is smaller than the \(O(N^{-49/50})\) generic term and the \(O(N^{-99/100})\) twofold-tie bound. Thus the original rule suffices for the headline improvement. The optional sign orientation in §6 of the companion proof remains a different valid cell selection.

**Negative control.** The exact standard-library replay ../../computations/verification/replay_native_intrinsic_lex.py tests 123 finite row-centered models on cyclic grids. Each row has zero sum; the minimum ordering uses half of each discrete tie to represent the symmetric tie-free integral. All 123 satisfy (2) and the threshold-collar localization. All 123 have a nonzero raw lex contribution, so merely supposing the annulus symmetric and dropping the antisymmetric correction would give a false cancellation in those finite models. They test algebraic interfaces only, not the physical asymptotic.
