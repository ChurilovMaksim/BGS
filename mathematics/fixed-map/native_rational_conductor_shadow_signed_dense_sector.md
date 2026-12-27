# Arbitrary rational-conductor shadow templates: signed full and dense-sector deletion

**Registry:** BGS-TRACE-1702.

**Scoped analytic result, 27 December 2026.** This is an extension of the direct winding shadow theorem in [TRACE-1701](native_signed_cyclic_torsion_shadow_track_union.md). In addition to main's winding Fourier calculus, it uses the separately proved real-center, all-traceless-moving-aperture norm bound (III), §5 of the [TRACE-1700](native_real_moving_aperture_excursion_loss.md). That result is derived for the literal pinned one-copy adjoint from the cited TRACE-1613,1317,1551,1426,522 inputs. It is an explicit additional proof dependency, not an assertion that the stated theorem (8) of TRACE-1613 itself covers arbitrary real centers or this stronger rate. No PR-508 higher-corrected input enters this result.

## 1. Statement

Adopt the exact finite pin, all-Bloch winding coefficients \(A_\beta(k,a)\), bare \(L\), and physical \(D_m=\operatorname{Fix}L^m\) of the direct theorem. Keep \(N=41^n\), \(\tau=10^{-80}\), \(5N/4\le m\le7N/4\), \(\rho=1/100\). Denote by \({\cal R}_Q\) all nonzero torus points of *additive order* at most \(Q\), whether or not they are compatible with \(m\). For any prescribed \(D>0\), there is \(\sigma_D>0\) such that, if \(H=o(m)\) is integer and \(Q\ge2\) obeys
\[
             L_Q:=\log(2N(Q+1))\ \le\
                     \sigma_D\,H/\log^2(2N),
 \tag{1}
\]
then the once-counted signed total over
\[
 {\cal S}_{Q,H}=\{a\in D_m:\exists j\in\mathbb Z/m,\ b\in{\cal R}_Q:
        d_\infty(L^{j+s}a,L^s b)\le\rho,\ 0\le s\le H\}
\]
satisfies
\[
 \sup_{k,\chi_0}\left|\sum_{a\in{\cal S}_{Q,H}}
                               A_\beta(k,a)\chi_0(a)\right|=O_D(N^{-D}).
 \tag{2}
\]
The bound holds also on \({\cal S}_{Q,H}\setminus{\cal B}_0\), with \({\cal B}_0\) the main exact zero-wrap-digit union of length \(B_0=\lceil C_D'\log(2N)\rceil\) for a sufficiently large chosen constant \(C_D'\). That conclusion requires the signed double-union argument of §5 below, **not** monotonicity of a signed sum. No informative-date predicate is imposed in either assertion. Every fixed polynomial conductor \(Q\le N^C\) is permitted at \(H=O_{C,D}(\log^3(2N))\) chosen large enough. At \(H=\lfloor N^\alpha\rfloor\), \(0<\alpha<1\), \(\log Q\) can be of order \(N^\alpha/\log^2(2N)\). At \(k=0,\chi_0=1\) this is an actual pinned winding-family deletion, including all rooted repeats, not a phase-averaged statistic.

## 2. Real-coordinate gauge and genuine scalar line

Here the offset polygon is the real set $G=\{p\in\mathbb R^2:|p_1\pm p_2/\sqrt2|\le2048\tau N\}$, not merely its integer points. In the orientation of [TRACE-1701](native_signed_cyclic_torsion_shadow_track_union.md), let \(r_t\) be real representatives of \(NJ L^t b\bmod N\mathbb Z^2\); \(r_{t+1}-Ar_t\in N\mathbb Z^2\). At each retained ordinary Weyl residue choose the unique real offset \(p\in G\) for which \(r_t+p\) is an integer representative. Its fractional part may vary with \(t\), and \(p\) itself is NOT a finite Weyl label. Between two such sites \(p'-Ap\) is an integer because \(r_{t+1}-Ar_t\in N\mathbb Z^2\). It is congruent modulo \(N\) to the raw innovation; the strict aperture and raw-jump margins give exact equality. All finite midpoint alias signs are in the same integer-coordinate matrix on both sides. The actual twist multiplier equals \(e(p'\cdot s_t)e(-p\cdot s_{t-1})\), \(s_t=S^{m-1-t}z,\ s_{t-1}=Ss_t\); hence these diagonal gauges telescope on a retained interval. No fractional physical Weyl is inserted, and the original physical terminal mark is not moved. The affine carrier estimate \(d_t(a)+\ell_t\) from the primary proof puts all selected monomials inside the same finite moving apertures whether \(NJb_t\) is integral or not.

The companion input, in this notation, is
\[
 \mathcal T_h(r)
    =s_h(r)P_{\rm sc}+E_h(r),\qquad
 s_h(r)=\prod_{t=0}^h{\bf1}_{\,0\in r_t+G\bmod N},\quad
 \|E_h(r)\|\le C e^{-c h/\log^2(2N)},\quad
 E_h=P_{\rm sc}^\perp E_hP_{\rm sc}^\perp .
 \tag{3}
\]
Here \(P_{\rm sc}\) is the true scalar \(I\) Weyl coordinate, \(Q=\operatorname{Ad} U_N\) inside \(\mathcal T_h\) is pinned, and (3) is uniform for all real initial centers. The diagonal gauges preserve this splitting. In particular for the selected nonzero rational templates, the scalar in any retained block of \(h\ge H/3\) actually vanishes: if its apertures all contained zero, every center \(L^t b\) there would be within \(C_G\tau\) of zero. Since \(8C_G\tau<1\), real centered lifts would propagate without wraps, forcing midpoint distance \(O(\tau\lambda^{-h/2})<1/Q\) by (1). A nonzero point of order at most \(Q\) cannot be so close to zero. The same argument with \(\rho\) shows \(0\notin{\cal S}_{Q,H}\) for all large \(N\).

There is also a robust traceless formulation. Every ordinary cut adjoint step preserves \(I\) and its traceless orthogonal complement *exactly*: an elementary raw commutator jump starting at, or ending at, a zero residue has zero sine factor, and the restricted net-jump expansion retains the identity's constant path. The endpoint Weyl conjugations fix the scalar. All hard projections are diagonal. The projected cut trace's scalar contribution is therefore a number in \(\{0,1\}\) independent of twist; it can be subtracted before testing any mask supported away from \(a=0\). This removes any need to treat that number as a decaying amplitude. Consequently the theorem may also allow \(b=0\) among the references if the output sum explicitly excludes \(a=0\); indicator subtraction of the origin costs Wiener norm one, and the exact all-calendar origin is not added among the exceptions. No superpolynomial claim about the nonnegligible \(a=0\) coefficient is made.

## 3. Mask geometry and large-conductor exact selection

The set \({\cal R}_Q\) is \(L\)-invariant, has cardinality at most \((Q+1)^3\), and distinct points are separated by \(Q^{-2}\) in max torus norm (their common denominator is at most the product of their two orders). A fixed reference of order \(d\le Q\) can be handled on the ambient grid of denominator \(d|D_m|\). Its logarithm is \(O(m+\log Q)=O(m)\). There is **no** need to take the product or lcm of all template denominators: bound each indicator's Wiener norm separately then multiply on the common physical group \(D_m\). The unwrapped endpoint square tests and one previous date noncloseness give \(Cm^{10}\) per entrance as in the direct proof. A successful overlap of \(u_Q=C_2\lceil\log(2Q)\rceil\) dates forces two references equal, by two-ended contraction below their \(Q^{-2}\) separation. Distinct entrances are therefore cyclically spaced by at least \(H-u_Q\), and \((u_Q+\log N)/H=o(1)\). After deterministic trimming at both ends choose disjoint ordinary intervals of length \(h_i\ge H/3\) avoiding the physical terminal. Exactly as in the primary proof, all fully shadowed no-entrance exceptions are contained in and, for the nonzero library, equal to \(D_m\cap{\cal R}_Q\). A nonclosing reference cannot cause an additional exception: the pair of torus points is finite-periodic, so indefinite past closeness implies closeness at all dates and equality by expansivity.

## 4. Signed full union: simultaneous trace and all-q errors

For a nonempty \(q\)-entrance intersection use the common per-date net-jump cutoff
\[
 J_q=\left\lceil240\tau N+10K(q+1)L_Q\right\rceil,\quad
 K=100(D+20),\quad
 \delta_q\le e^{-12\tau N}e^{-K(q+1)L_Q}.
\]
The spacing \(q\le m/(H-u_Q)\) ensures \((q+1)L_Q/N=o(1)\) uniformly by (1) (including \(q=1\)), hence \(J_q\le241\tau N\) eventually irrespective of the severe \(\tau\)-dependent onset. Therefore every selected Fourier monomial survives the common hard projections, and the real-center gauge plus (3) gives a norm bound for each cut block
\[
            C e^{-c H/(3\log^2(2N))}
                        + H\delta_q(1+\delta_q)^H
                \ \le\ 2e^{-K L_Q}
 \tag{4}
\]
after choosing \(\sigma_D\) sufficiently small; harmless fixed prefactors are absorbed by the available margin. The full projected sup norm is at most \(N^2(1+\delta_q)^m [2 e^{-K L_Q}]^q\), whereas the *unprojected* truncation error is at most \(N^2m\delta_q(1+\delta_q)^m\). For each assigned intersection the unprojected cut and projected cut have identical Fourier coefficients on its support; convolution of the twist function with the Fourier mask at \(\chi_0\) costs at most \((Cm^{10})^q\). Summing over starts and all references costs additionally \([m(Q+1)^3]^q\). Together these losses are bounded by \(\exp(16q L_Q)\) eventually. Both terms are summable to \(O_D(N^{-D})\), before taking the exact alternating inclusion–exclusion. The \((Q+1)^3\) fully shadowed nonzero exceptions are each charged at a single fixed interval using the same \(q=1\) bound with no mask. This proves (2). The arithmetic sparse-word estimate or an average over all references is unnecessary because the complement-to-scalar rate (3) is uniform. In particular this is stronger than the earlier full-reference range with an extra logarithm and a \((1+\log\log N)^3\) loss.

## 5. Signed sector with no long bare zero run

Use the exact zero-digit clean-block estimates in §§4–6 of the December 4 winding source and expand the intersection of the new entrance union with the old zero-digit-entrance union. For \(r\ge1\) old entrances the old windows are disjoint, \(r\le m/(B_0+1)\), and their joint Fourier mask and start-count losses are at most \(\exp(15r\log(2N))\). Cut at
\[
 J_{q,r}=\left\lceil240\tau N+
     10K[(q+1)L_Q+r\log(2N)]\right\rceil,\quad
 \delta_{q,r}\le e^{-12\tau N-K[(q+1)L_Q+r\log(2N)]}.
\]
If \(r\log(2N)<qL_Q\), then the added margin is \(o(\tau N)\) by the new spacing and (1). Insert only the \(q\) new moving blocks; (4) beats all costs, including the old masks, since their number of logarithmic units is smaller than the new budget \(qL_Q\). If \(r\log(2N)\ge qL_Q\), insert only the old \(r\) zero-deck clean blocks. Because \(r\le2N/B_0\), the added margin is now \(O(KN/C_D')\) and is less than \(N/100-240\tau N\) when the fixed \(C_D'\) is sufficiently large. Thus the original exact clean no-alias argument applies at \(R=2(J_{q,r}+4)\). Subtract its constant scalar term since the mask vanishes at zero. On the true traceless sector one gets \(N^2(1+\delta)^m[(8R)^8\,8^{-B_0/3}]^r\) by the original dyadic estimate, with the old length large enough to retain \(B_0/3\) ordinary edges after the log trimmings. Old-block decay beats all costs in this now dominant \(r\log(2N)\) budget. In both regimes the direct sup-norm cutoff error is paid with all start, template and mask costs using the indicated two-parameter exponent. More explicitly the two regimes give bounds \(O(N^3 e^{-cK(q L_Q+r\log(2N))})\) after all counting, by reducing \(c>0\) and increasing \(C_D'\) if necessary. The double geometric sum converges uniformly. Fully shadowed exceptions again have their single-block bounds, also after further intersection with the old set. Subtract the bounded signed intersection from (2) to get the claimed dense complement. No simultaneous norm product on overlapping *unlike* blocks, and no unsigned subset inference, is used.

**Coverage and scientific boundary.** The single-cylinder lattice estimate in §8 of TRACE-1701 gives \(|{\cal S}_{Q,H}|\le C m(Q+1)^3 |D_m|\lambda^{-H}\). Under (1), \(\log Q=o(H)\), \(H\gg\log N\), so this is a vanishing fraction despite its full-exponential-in-\(m\) cardinality. A positive unweighted fraction cannot be covered by subexponentially many such \(H\)-windows. This is a geometric limitation on this certificate scheme, not an obstruction to BGS; no full pin bound or proposed variance limit follows.
