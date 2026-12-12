# Critical Gaussian jets and complete-turn cancellation near logarithmic widths

**BGS-TRACE-603.** 12 December 2026. All estimates concern the original pinned physical \(F\), odd \(N\to\infty\), \(\tau=10^{-80}\), \(m\asymp N\) on a fixed positive compact band. Only selected transposition families are involved. There is no claim of an unrestricted trace asymptotic. The mechanism below identifies the critical degree-one multiplier of the actual Gaussian graph; replacing that multiplier by the coarse \(0.172\) operator norm cannot yield the endpoint estimate.

Use the hard half-density chart and physical normalization of [the fixed intrinsic action chart](physical_native_four_switches_intrinsic_cell.md) (A); the two-graph identity of [the two-graph theorem](physical_native_intrinsic_cell_two_graphs.md) (G); and the labels, scales and transfer proof of [the basic many-turn comparison](physical_native_many_action_turns.md) (V). For growing disjoint transpositions use the least-midpoint rule, common gaps, matching formula and error budget of [the growing transposition theorem](physical_native_many_separated_transpositions.md) (T). The physical Gaussian formulas are equations (4.1), (4.3), (5.1)–(5.5), (7.1), (8.1)–(8.7) of gaussian_cocycle_and_modulus.md in the imported proof directory, whose amplitude and sector hypotheses were checked separately for A. Let
\[
 h=(2\pi N)^{-1},\qquad \Delta=\sqrt{M h},\qquad
 1\le M\le K N/(\log N)^2
\tag{1}
\]
with \(M\) an integer and \(K>0\) any fixed constant.

## 1. Statement

The local signed \(\ell^1\) norm of the full-turn label vector in V (7), with the same base/radial refinements of fixed polynomial complexity, is at most
\[
                C_K M N^{-3}(\log N)^2.                     \tag{2}
\]
For T's selected single-cycle disjoint transpositions up to \(S\) with \(S^2\log N=O(N)\), define \(\mathcal V_s\) as the sum of absolute values of complex subtotals over complete-turn product bins, schedules and admissible pairings, **not** over individual orbit terms. For each fixed \(s_0\ge2\),
\[
 \boxed{
 \sum_{s_0\le s\le S}\mathcal V_s
    \le C_{K,s_0}\,N\left(\frac{M(\log N)^2}{N}\right)^{s_0}.
 }
\tag{3}
\]
Thus at \(s_0=2\) one gets \(O_K(M^2 N^{-1}(\log N)^4)\), and \(s_0=4\) gives \(O_K(M^4 N^{-3}(\log N)^8)\). Odd \(s\) vanish as in T. The estimate is \(o(N)\) for \(M=o(N/(\log N)^2)\), corresponding to physical radius \(\Delta=o(1/\log N)\). At a fixed positive proportion of the upper bound in (1), (3) alone gives \(O_K(N)\), **not** \(o(N)\). With one complete turn it is \(O(N^{-1}(\log N)^4)\) at \(s_0=2\). The leading absolute local factor becomes \(2M\log 2/N\); the central half-turn \(|j|\le\pi h/2\) has leading signed local factor \(2\log 2/(\pi N)\). The same exact matching and packing counts give the corresponding growing-order powers.

For the two-transposition family alone, the original four-gap rule of A with \(J\asymp\log N\) also gives the \(s_0=2\) bound for its unbinned subtotal. As in V, ordered arbitrary bin refinement under least-endpoint lexicographic orientation can cost an additional \(O(\Delta)\) for the all-equal word. The least-midpoint or geometric-sign orientation avoids that term; unordered turn labels without further subdivision on the all-equal word also suffice.

## 2. Critical classical regularity

Write \(\Omega(d)=d\log(e/d)\) for \(0<d\le1\), \(\Omega(0)=0\), extended by 1 for \(d>1\). It is increasing and \(\Omega(Bd)\le B\Omega(d)\) for \(B\ge1\). Let \(C^\Omega\) denote a bounded section with this modulus up to a constant. We first justify the required \(C^{1,\Omega}\) line fields, frames, and product charts. the differentiated slope transform is uniformly contracting in \(C^1\) after controlling the zeroth section, since \(B_0=5.829,\ B_0/25<1\). In the second derivative recurrence the principal product along \(j\) consecutive dates is bounded by the squared inverse of the expanding-component denominator times \(\|DF^{-j}\|^2\). Along the **same** segment the former denominator before inversion is at least \(c r_j^2\) by invariant splitting of the starting graph vector in the narrow cone. The latter is \(\le C r_j^2\) by the symplectic frame at both ends; here \(r_j=e^{S_j\phi}\). Hence each iterated principal product is \(O(1)\), the bounded forcing gives second derivatives \(O(j)\), and truncating smooth iterates at \(j\asymp\log(e/d)\) proves the stated derivative modulus. The inverse graph is identical in form. Solving the flow variational equations and normalizing the axes by positive density primitives preserve \(C^{1,\Omega}\). The product-chart density \(\rho\) is then \(C^\Omega\), with uniform constants on the finite atlas. No second derivative of the limiting frame is assumed.

Use the frame \(e^u,e^s\) of A, \(DF e^u=r_1 e^u\circ F,\ DF e^s=r_1^{-1}e^s\circ F\), \(r_1\ge5\). Both physical position components \(a_u=e^u_q,a_s=e^s_q\) are bounded away from zero in modulus. Indeed the unperturbed \(q,p\) tangent slopes are \(\mp1/\sqrt2\), and the physical derivative perturbation in the adapted basis is \(<10^{-70}\). The corresponding physical slopes \(\kappa_u=e^u_p/a_u\), \(\kappa_s=e^s_p/a_s\) are \(C^{1,\Omega}\).

## 3. Exact conditional Gaussian recurrence

To avoid confusing the map with its scalar generating function, denote the latter by \(\mathcal F(Q,q)\). At a physical edge \(z\mapsto Fz\) put
\[
 A_0=-\mathcal F_{qq},\qquad B_1=\mathcal F_{Qq},\qquad
 C_0=-\mathcal F_{QQ}.
\]
These are analytic, respectively within \(10^{-70}\) of \(3/4,1/4,3/4\). The derivative equations from the generating function are
\[
  \delta p=A_0\delta q-B_1\delta Q,\qquad
  \delta P=B_1\delta q-C_0\delta Q .
\tag{4}
\]
The right and left Gaussian multipliers are therefore
\[
 \begin{split}
 t_R(z)&=\frac{B_1}{A_0-\kappa_u(z)}
       =\frac{a_u(z)}{r_1(z)a_u(Fz)},&
 \kappa_u(Fz)&=-C_0+\frac{B_1^2}{A_0-\kappa_u(z)},\\
 t_L(z)&=\frac{B_1}{C_0+\kappa_s(Fz)}
       =\frac{a_s(Fz)}{r_1(z)a_s(z)},&
 \kappa_s(z)&=A_0-\frac{B_1^2}{C_0+\kappa_s(Fz)} .
 \end{split}
\tag{5}
\]
In particular \(0<t_R,t_L<0.18\). One may check the constants directly: slopes in the small intervals of radius \(0.01\) about \(\mp1/\sqrt2\) map back into those intervals by the two Riccati formulas and the derivative is \(t^2<0.18^2\).

Let \(\epsilon=\sqrt h\) and \(K_\epsilon\) be the physical centered operator from the cited Gaussian source, with right and dual normalized sections \(v_\epsilon,u_\epsilon\) satisfying \(e_0^*v_\epsilon=1,\ u_\epsilon e_0=1\). Its zeroth kernel is a positive scalar times
\[
 \exp(-C_0 y'^2+2B_1 y'y-A_0 y^2).
\]
The exact zeroth sections are positive normalizing scalars times \(e^{\kappa_u(z)y^2}\) on the right and \(e^{-\kappa_s(z)y^2}\) on the left (the latter represents a complex-linear functional by integration without conjugating the varying coefficients). To identify these with the actual graph limits, start the right normalized iterations at the Gaussian \(e_0\). Completing the square gives the first Riccati map in (5) at every iteration; it contracts on the slope interval to the invariant unstable slope. The section iterations converge in norm to the unique physical graph. The second Riccati formula proves the dual assertion by iterating from \(e_0^*\). Thus no a priori assertion that an arbitrary Gaussian lies in the projective contraction ball is needed.

After division by the propagated leading Gaussian, multiplication by a polynomial in \(y',y\) on the right amounts exactly to conditional expectation over
\[
  y=t_R(z)y'+G_R,\qquad \operatorname{Var}G_R=1/[2(A_0-\kappa_u(z))],
\tag{6}
\]
with centered real Gaussian \(G_R\). On the left integrate over \(y'=t_L(z)y+G_L\), with \(\operatorname{Var}G_L=1/[2(C_0+\kappa_s(Fz))]\). This follows by completing the same square, including the leading scalar normalization. In particular a monomial of degree \(k\) in the integrated variable has output leading coefficient **exactly** \(t_R^k\) or \(t_L^k\), not a norm upper bound greater than the critical multiplier.

## 4. Finite polynomial jets and the critical degree-one coefficient

The Taylor coefficient kernels of orders 1 and 2 in \(\epsilon\) are \(K_0 W_1\) and \(K_0 W_2\), with \(W_1\) odd of total degree at most 3 and \(W_2\) even of total degree at most 6 in \(y',y\). This is the finite Taylor expansion of the centered cubic/quartic phase and first amplitude terms in the Gaussian source §§7–8; their coefficients have bounded smooth base derivatives by the spatial strip estimates. These statements concern finite jets only.

The normalized right section through order 2 has the form
\[
 v_\epsilon(z,y)=v_0(z,y)\big[1+\epsilon P_1(z,y)+
                                     \epsilon^2P_2(z,y)\big]+O_H(\epsilon^3),
\tag{7}
\]
where \(P_1\) is odd of degree at most 3 and \(P_2\) is even of degree at most 6. Here is a construction verifying this rather than assuming it. Substitute (7) into \(K_\epsilon(z)v_\epsilon(z)=\gamma_\epsilon(z)v_\epsilon(Fz)\). By (6), the right propagated order-one coefficient is \(\mathbb E_R(W_1+P_1)\), necessarily odd, with \(\gamma^{[1]}=0\) because the normalizing test \(e_0^*\) is even. The propagated order-two coefficient is \(\mathbb E_R(W_2+W_1P_1+P_2)\); it must equal \(P_2(Fz,y')+\gamma^{[2]}(z)/\gamma_0(z)\). Here the superscript \([j]\) denotes a coefficient, not a derivative. Equate nonconstant coefficients in descending degree at each order. For degrees \(k=3,1\) at order one and \(k=6,4,2\) at order two this gives triangular equations
\[
  f(Fz)=t_R(z)^k f(z)+g(z).                                \tag{8}
\]
Their forcings involve only the kernel coefficients, the slopes and the already solved coefficients. The order-two constant polynomial coefficient at each point is then fixed by \(e_0^*(v_0P_2)=0\); the remaining constant difference determines \(\gamma^{[2]}/\gamma_0\). The bounded solutions exist uniquely by contraction in (8). They give a normalized finite graph jet solving the same coefficient equations as the physical section, so uniqueness by the zeroth graph contraction in the Gaussian source §7 identifies them with its actual jets. The left recurrence has the same degrees and the form \(f(z)=t_L(z)^k f(Fz)+g(z)\), with \(u_\epsilon(Fz)K_\epsilon(z)=\delta_\epsilon(z)u_\epsilon(z)\).

Call a section \(\mathscr U_\Omega\) if it is \(C^\Omega\) and has an unstable derivative \(D_u\) in \(C^\Omega\); define \(\mathscr S_\Omega\) with the stable derivative. The right jets and scalar coefficients belong to \(\mathscr U_\Omega\), the left ones to \(\mathscr S_\Omega\). The proof is as follows.

* For \(k=3\) the coefficients and forcing in (8) are \(C^{1,\Omega}\). The ordinary gradient recurrence has sup contraction \(0.18^3 B_0<1\) and derivative-modulus contraction \(0.18^3 B_0^2<1\); the other terms are bounded in \(C^\Omega\) by the uniform gradient bounds and \(C^{1,\Omega}\) coefficients. Thus the cubic coefficient is \(C^{1,\Omega}\) by uniform convergence and differentiation of its iterates. Consequently the **degree-one** forcing \(g\) is \(C^{1,\Omega}\) as well.
* For \(k=1\), iterate from zero and truncate at depth \(j\). The sup tail is \(O(0.18^j)\). In the full gradient recurrence, the principal product of length \(\ell\), ending at \(F^\ell z\), is bounded by
\[
  \left(\prod_{i=0}^{\ell-1}t_R(F^i z)\right)\|DF^{-\ell}(F^\ell z)\|
  =\frac{a_u(z)}{r_\ell(z)a_u(F^\ell z)}
                         \|DF^{-\ell}(F^\ell z)\|\le C .        \tag{9}
\]
The ratio of position components is positive and uniformly bounded. All remaining derivative forcing is bounded by \(C^1\) regularity of \(t_R,g\) and the uniform sup bound on truncated solutions. Unrolling gives \(O(j)\) for the truncated gradient. Taking \(j\asymp\log(e/d)\) with a large enough constant gives \(|f(x)-f(y)|\le C d\log(e/d)\) for \(d=d(x,y)\) by the sup tails. The same estimate holds uniformly for all truncations, by shortening longer ones to that depth. This uses the exact tangent multiplier; the rough \(0.172 B_0\) would not be \(<1\).
* Differentiating (8) along \(e^u\) at the **output** point gives, at \(x=Fz\), the principal coefficient \(t_R^k/r_1\) on \(D_u f(z)\) and forcing \([D_u(t_R^k)f+D_u g]/r_1\). Its sup and modulus contractions are at most \(0.18/5\) and \(0.18 B_0/5<1\), respectively. The forcing is \(C^\Omega\) for the critical linear coefficient by the previous steps. Iterates converge uniformly with their preferred derivative; integrating along the field identifies the limit. The \(\Omega\)-seminorms stay bounded by these strict contractions.
* For the even coefficients, every \(k\ge2\) has \(0.18^k B_0<1\); \(g\) is already in \(\mathscr U_\Omega\) by the triangular formula and closure under bounded smooth operations. The sup, modulus and preferred-derivative recurrences then give \(\mathscr U_\Omega\) directly. Normalizing constants and the scalar ratio have the same regularity. Complex Gaussian polynomial sections inherit it in Hilbert norm by uniform Gaussian decay and the smooth slope and normalization dependence. For the left degree-one coefficient replace (9) by
\[
   \left(\prod_{i=0}^{\ell-1}t_L(F^i z)\right)\|DF^\ell(z)\|
   =\frac{a_s(F^\ell z)}{r_\ell(z)a_s(z)}\|DF^\ell(z)\|\le C .
\]
The remaining recurrences use \(D_s(f\circ F)=r_1^{-1}(D_s f)\circ F\); the derivative of the unshifted forcing in the left equation is an additional bounded term, not multiplied by an erroneous inverse derivative. This proves \(\mathscr S_\Omega\).

## 5. Critical anisotropic four-corner estimate

Use G (4)–(7) with \(b_R=b_1=\Im[\epsilon^2]\log\gamma_\epsilon\), \(b_L=\Im[\epsilon^2]\log\delta_\epsilon\), \(c_*=\Im[\epsilon^2]\log(u_\epsilon v_\epsilon)\). The exact relation is \(b_R=b_L+c_*-c_*\circ F\). For any small local product rectangle of absolute coordinate sides \(U,V\), write \(D_{b_1}[\mathrm{rect}]\) for the bilateral four-corner difference, with signs as in A (5). Then
\[
 \boxed{|D_{b_1}[\mathrm{rect}]|\le C U V
                              \log^2(e/(UV)).}                \tag{10}
\]
It is zero on a degenerate rectangle.

Here are details allowing arbitrarily unequal sides. A \(\mathscr U_\Omega\) section has mixed increment bounded by \(C U\Omega(V)\), integrating its \(C^\Omega\) horizontal derivative on the two opposite sides; use \(C V\Omega(U)\) for a \(\mathscr S_\Omega\) section. At date zero the smooth pairing expression \(c_*\) in G has mixed difference \(O(U\Omega(V)+V\Omega(U)+\Omega(U)\Omega(V))\) by subtracting first-difference integrals along straight segments between the jet data, as in V §3. These bounds are at most the right side of (10).

For negative dates put \(R_i=r_i(F^{-i}a)\) at a corner \(a\), and stop at the first \(i_*\) with \(V R_{i_*}\ge c_0\) for a sufficiently small fixed \(c_0\). Up to and including that date the entire image rectangle lies in a uniform product patch, with horizontal lengths \(O(U/R_i)\) and vertical lengths \(O(V R_i)\). Indeed suppose a first exit from a small common distance about the reference orbit occurs at \(i\le i_*\). For each point of the initial rectangle, up to \(i-1\) the two-cone estimate A (16) gives bounded sum of distances from the corner trajectory, independent of \(i\). Thus the logarithmic distortions of \(R_i\) are bounded uniformly by Lipschitz \(\phi\), including at most one final additional bounded term at the exit. Integrating the exact stable and unstable frame expansion factors along the initial coordinate arcs now gives the claimed bounds, whence every image point is within \(C(U/R_i+V R_i)\le C(U+B_0 c_0)\) of the corner. Choose \(c_0\) and the initial rectangle sufficiently small to contradict exit. This is a side-by-side argument; using the larger initial diameter as the stopping width would lose (10) on thin strips.

For \(1\le i\le i_*\) the right graph mixed estimate therefore costs at most \(C(U/R_i)\Omega(C V R_i)\le C UV\log(e/V)\). There are \(O(\log(e/V))\) such dates. Afterwards the horizontal arcs alone contract geometrically from \(O(UV)\), so the remaining sum is \(O(UV)\). Use the stable derivative on nonnegative dates with the stopping condition \(U r_i(a)\ge c_0\), giving \(O(UV\log^2(e/U))\). Summing the two half-lines with the **positive** central pairing term in G (7) proves (10). The product \(UV\) is coordinate area up to bounded distortion; no lower bound on the smaller side is used.

## 6. Inverse chart and complete-turn oscillation at the endpoint

At fixed \(a,x\), within one complete turn of V, let \(\delta=|j-j'|\le 2\pi h\) and let \(u,v\) and \(u',v'\) denote the two unflattened normalized coordinates. The wedge margins and the inverse comparison of V §4 hold at the enlarged scales (1). For a common radial position \(s\gtrsim\Delta\), the change of \(V_a(\varepsilon s,j)\) is at most \(2\delta/s\). With the \(C^\Omega\) density in A (8),
\[
 |G_a(\varepsilon,s,j)-G_a(\varepsilon,s,j')|
       \le C \delta\,s^{-2}\log(e s/\delta).
\]
At \(\delta=0\) this is interpreted as zero. Integration from a common radius comparable to \(\Delta\) up to the fixed anchor gives \(O((\delta/\Delta)\log(e\Delta/\delta))\) for the difference in \(\log Z\). The radial derivative at fixed action is \(\gtrsim1/\Delta\) between the two nearby radii. As \(Z=\Delta|x|\) is fixed, it follows that
\[
 |u-u'|\le C h\log N,\qquad
 |v-v'|\le C(h/\Delta+h\log N)\le C_K h/\Delta .
\tag{11}
\]
Both sides are \(O_K(\Delta/M)\), since \(\Delta\log N\le C_K\) and \(\Delta^2=Mh\). This also bounds the physical variation on each turn. The two rectangles from their common base differ by oriented strips with side products \(O_K(h)\); the estimate is unchanged if one action crosses zero. The four-corner sum adds exactly across these cuts. Applying (10) to the strips, using monotonicity of \(t\log^2(e/t)\) near zero, gives
\[
 \operatorname{osc}_{\text{one turn}}D_{b_1}\le C_K h(\log N)^2 .
\tag{12}
\]
The actual quantum factor \(Q_h=\exp(\tfrac12D_{p_h-p_0}+iD_{\theta_h})\) has oscillation \(O_K(N^{-2}\log^2 N)\): use \(D_{\theta_h}=hD_{b_1}+O(h^2\log N)\), \(D_{p_h-p_0}=O(h^2\log N)\) from sup errors and Hölder tails. Subtract the value of \(Q_h\) at the start of **each** turn for fixed \(a,x\). The classical conditional integral of that constant vanishes exactly. The total positive test mass is \(2M\log2/N\); the short auxiliary-period comparison costs \(O(N^{-2}\log N)\) relative to this mass. The disjoint-bin proof of V §5 gives (2). All chart moduli used for high-precision symbolic approximants are still polynomial, for instance by \(\Omega(d)\le C d^{1/2}\); (11) is needed for the gain, not to justify arbitrary differentiability of a transverse map.

## 7. Growing orders and ties

Apply the product and packing argument of (T) with (2) as the new local vector norm. Since \(\Delta\to0\), the inclusive-slide comparison gives exact cut uniqueness on the common annulus. A bound \(C^s\) on products on the enlarged supports is still absorbed by the \(N^{-30S}\) to \(N^{-20S}\) margin. The actual-\(h\) cyclic product comparison and independent midpoint rank continue to hold; only positive boundary tests use \(O(S\log N)\)-word auxiliary periods. For a fine representative word the local bin vector has at most one nonzero entry; independent product vector norms multiply in \(\ell^1\). There is no cardinality factor from the product labels. Consequently the sum in (3) is bounded by
\[
 C m\sum_{s\ge s_0}\frac{(C'_K M(\log N)^2/N)^s}{s!}
            +O(N^{-10S}).
\]
The exponential series is \(O_{K,s_0}((M(\log N)^2/N)^{s_0})\) by (1). If \(S<s_0\) the sum is empty; otherwise the unstructured error is absorbed. This proves (3). The exact packing and matching formulas of (T) are unchanged. The positive and central half-turn powers are uniform: the former has relative error \(O(N^{-2}\log N)\), and for the latter the crude \(O(N^{-1})\) relative error from \(Q_h-1\) suffices since \(S/N=o(1)\).

For A's original twofold lex tie, a first absolute factor and (2) on the second give \(O(M^2 N^{-1}\log^2 N)\). For the all-equal word, V §6 applies using (11). The reversal discrepancy in its (10) becomes \(O(\Omega(\Delta) M/N)\) because the chart and its inverse are tangent up to \(O(\Delta\Omega(\Delta))\) and the action is invariant. For the chart first coordinate this follows from A (8) by integrating \(|G_a|\le C s^{-1}\Omega(|j|/s)\) from \(s\asymp\Delta\) to \(r_0\), obtaining \(O(\Omega(\Delta))\) for \(\log(Z/r)\). The threshold tail remains \(O_K(\Delta/N)\) in sum over turns by (11). Their unbinned or unordered-label product after \(m^2\) placements costs \(O_K(M\Delta\Omega(\Delta))=O_K(M^2 N^{-1}\log N)\). Dropping quantum corrections and transferring all four measures directly **only at this multiplicity** costs \(O(M^2/N)\) as before. Arbitrary ordered refinements retain the \(O_K(\Delta)\) exception. No orientation exception is needed with T's independent least-midpoint condition.
