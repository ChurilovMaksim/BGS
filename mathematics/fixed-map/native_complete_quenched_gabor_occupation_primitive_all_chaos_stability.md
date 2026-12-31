# Complete native Gabor occupation at every Gaussian order: stability of the actual once-counted same-primitive response

On the original zero-character fixed-coupling tower \(N=41^n\), fix \(5N/4\le m\le7N/4\). Along the periodic sequence of compatible return characters \(\chi,\chi_1,\ldots,\chi_{m-1}\), insert at the output end of each actual step \(B^\chi(z)=\sum_{x\in\Gamma_N}e^{t z_x}E_x^\chi\), \(t=\sqrt{\lambda/N}\). Here the \(E_x^\chi=P_x^\chi/N\) are the actual normalized coherent Gaussian comb frame of c09649ff, and a SINGLE standard iid circular Gaussian array \(z\) is used at ALL dates, clocks and characters. Write \(p_\chi(z)\) for its full return trace, \(p_\chi(0)\) for the unperturbed trace, \(\beta(z),\beta(0)\) for their Fourier winding vectors with normalized return-character average. In particular \(\sum_X\beta_X(z)\) gives the physical trace. Circular Gaussian exponential moments of the finite word sum give \({\bf E}p_\chi(z)=p_\chi(0)\), exactly.

**Result.** For every \(0\le\lambda_N=o(\log\log N)\), uniformly on this band,
\[
 {\bf E}\|\beta(z)-\beta(0)\|_{\ell^2}^2
  = {\bf E}\,{\rm av}_\chi |p_\chi(z)-p_\chi(0)|^2
       \le N^{-1+o(1)} .                                                \tag{1}
\]
With probability \(1-O_D(N^{-D})\) the same bound holds simultaneously for every such \(m\), for each fixed \(D>0\). Denote by \(S_m(\lambda)\) the expected sum over all actual length-\(m\) primitive bare winding orbits \(\gamma\) of \(|\sum_{X\in\gamma}\beta_X(z)|^2\), the same once-counted projection as c09649ff. Then
\[
 0\le S_m(\lambda)-S_m(0)
    ={\bf E}\sum_\gamma|\sum_{X\in\gamma}(\beta_X(z)-\beta_X(0))|^2
    \le mN^{-1+o(1)}.                                                   \tag{2}
\]
In particular for every fixed \(\lambda>0\) the increase of the complete matched canonical sector \(N^{-2}\sum_m w(m/N)S_m\) lies between \((1811/120+o(1))\lambda/N\) and \(N^{-1+o(1)}\). The lower is the positive degree-one part calculated for the SAME field in c09649ff; the upper includes *all* higher degrees at once. We determine its sharp exponent, not the all-orders coefficient. Even a growing collection of chaos orders cannot give an order-one change to this sector in the indicated intensity regime. The physical full pair change is \(o(1)\) by 86f98956, so its signed full-minus-matched change is also \(o(1)\); the deformed complement here includes any imprimitive shore terms. No identification of the undeformed complementary constant, unmarked \(J_2\), or BGS is claimed.

## Uniform control at the actual compatible fibres

Put \(J=\lceil(\log N)^3\rceil,\ R=\lfloor N^{2/3}\rfloor\). Replace the natural means \(B^\chi\) by evaluating the single common integer polynomial \(B=\sum_{\|d\|_\infty\le R}y_d E_d\) in the corresponding moving Weyls, where \(y_d\) are the centered Weyl coefficients of the natural multiplier at the zero fibre. The comb calculation of c09649ff §2 shows that for all centered \(d,x,\chi\) the physical coefficient of \(E_x^\chi\) differs from its zero-fibre coefficient by \(O(N^{-2}e^{-cN})\) in the moving Weyl basis. By the same normalized plane Gaussian overlap, its modulus is \(\le CN^{-2}(e^{-c|d|^2/N}+e^{-cN})\). Thus the operator error uniformly in all fibres is \(\le CN^2e^{-cN^{1/3}}\max_x|e^{tz_x}|\). The identical comparison for the linear field \(X^\chi=\sum z_xE_x^\chi\) costs the same factor with \(\max|z_x|\). We have \(y_0=N^{-2}\sum_x e^{t z_x}\) exactly. No uniform fixed analytic strip is posited for these localized multipliers.

Let \(A=A_0(1+\lambda+D)\), where the absolute \(A_0\) will be large enough. Except on an event of probability \(O(N^{-cA})\),
\[
 \max_x|z_x|\le C\sqrt{A\log N},\quad
 |N^{-2}\sum z_x|\le C\sqrt{A\log N}/N,\quad
 |N^{-2}\sum z_x^2|\le C A\log N/N,\quad
 \sup_\chi\|X^\chi\|\le C\sqrt{A\log N/N}.                            \tag{3}
\]
The scalar estimates follow from Gaussian tails and the square mgf: for \(k\) independent ordinary normals the deviation of \(\sum (g_j^2-1)\) by \(C(\sqrt{ku}+u)\) has tail \(\le2e^{-u}\); write a product of two real coordinates as a difference of squares of orthogonal coordinates to bound the imaginary part. Use \(k=N^2,u=A\log N\). For each fixed fibre apply the real Hermitian Gaussian estimate \({\bf E}\operatorname{Tr}H^{2k}\le N(2k-1)!!\,N^{-k}\) to real and imaginary parts, since \(\sum (E_x^\chi)^2=I/N\) (normalized trace Gaussian integration by parts and weighted AM-GM as in 834e87bf). Take \(k\asymp A\log N\). For uniformity over the entire continuum cover the character cell with an \(N^{-8}\) mesh: B4's periodic gauge has phase \(e(\vartheta\cdot d/N)\) at each centered Weyl and first derivative \(O(1)\) for this phase. On the maximum event each of the at most \(N^2\) linear coefficients is bounded by \(C\max|z_x|\). Thus the common centered polynomial is \(CN^2\max|z_x|\)-Lipschitz in the cell; use the uniform exponentially small natural-comb error to interpolate. Boundary sides may be included twice. Polynomial mesh size is absorbed into the tail exponent.

Two-vector Cauchy and \(\sum E_x^\chi=I\) give \(\|\sum c_xE_x^\chi\|\le\max|c_x|\), including complex \(c_x\). Taylor expansion on (3) gives
\[
 \alpha=\sup_\chi\|B^\chi-I\|+\sup_\chi\|B(\chi)-I\|
 \le C[\sqrt{\lambda A\log N}+\lambda A\log N]/N,\quad
 |y_0-1|\le C[t\sqrt{A\log N}/N+t^2 A\log N/N+
                              (t\sqrt{A\log N})^3].                   \tag{4}
\]
In particular \(m\alpha=o(J),\ J\alpha=o(1),\ |y_0-1|\le N^{-3/2+o(1)}\). The bound on \(\sup_\chi\|B(\chi)-I\|\) also bounds left/right multiplication on the regular twisted integer-cover Hilbert space: take the Fourier series in the commuting central \(N\mathbb Z^2\) translates on each of the \(N^2\) residue classes, with the Weyl product phase in the choice of lifts. Each resulting central-character fibre is the Hilbert–Schmidt regular representation of the finite \(N\)-dimensional Weyl matrix algebra, where the left/right norms are the ordinary matrix norms. Taking a supremum bounds the direct integral.

## Three full return-character products and their exact integer lift

For \(B^L,B^R\) respectively \((B,B),(B,I),(I,I)\), the normalized verified-return-character average of the left trace times the conjugate right trace equals the sum of the integer-basis diagonal entries of \(Z^m\) with
\[
 Z=\mathscr L_{B^L}\mathscr R_{(B^R)^*}\mathcal V,\qquad
 \mathcal V=P_0+Q .                                                    \tag{5}
\]
Here \(P_0\) is the identity-frequency vacuum and \(Q\) is the actual unmeasured integer adjoint on all NONZERO labels, extended by zero on the vacuum. This identity concerns the common polynomial approximation. For the actual comb the trace product error is \(O_D(e^{-c N^{1/3}/2})\) on (3), by telescoping the genuine fibre matrix products with the preceding operator error and \(N^{O(1)}(1+\alpha)^{2m}\) bound.

For (5), expand the finite exterior multipliers in the finite-fibre supertrace of the two whole returns. In TRACE695 B4–B6's notation the diagonal ends at \(v+Nw\) from centered \(v\); uniform averaging on the finite character group kills it unless \(w=(T^m-I)\ell\). Rebase the initial representative at \(v-N\ell\). Every free flight transports the alias by \(T\); at any specified left/right exterior Weyl multiplication the input/output aliases undergo the identical shift, so that successive scalar changes of representatives telescope, including the final diagonal. This bijects surviving histories with closed integer histories with the same complex coefficient. Both exterior multiplication orders are kept, exactly as iterating B6. \(T\) denotes the hyperbolic frequency matrix. No characters at intermediate dates have been averaged independently. At each fixed \(N,m\), ordered flight expansions have uniformly finite absolute sums over histories from a given input: the actual sine generator is bounded by \(CN|\tau|\) in column \(\ell^1\), irrespective of the integer input magnitude. Thus the finite-fibre sum over \(N^2\) starting residues and the finite Weyl polynomials is absolutely summable before rebasing (though not uniformly in \(m\)); the resulting closed diagonal is absolutely convergent at these fixed parameters. No claim that \(Z\) itself is trace class.

Replace \(\mathcal V\) with \(S_0=P_0+\Psi\) in this diagonal. At \(v\ne0\) truncate the kick following its flight after \(\lfloor(.1r(v)+J)/9\rfloor\) ordered terms, with \(r(v)=\max(|u(v)|,|s(v)|)\), exactly B8–B10. Keep the identity unchanged; no nonzero reaches integer zero during one uninterrupted flight. The positive omitted column satisfies \(\|(\Psi-Q)e_v\|_1\le 2\exp[-18(.1r(v)+J)]\). Summing its Hilbert norms over all \(v\) shows **trace norm**, not just Hilbert–Schmidt norm, of \(\Psi-Q\) is \(\le Ce^{-18J}\), by the rank-one column decomposition. Since both exterior multiplication norms have product \(\le(1+\alpha)^2\) and \(\|S_0\|\le1+Ce^{-18J}\), telescoping bounds the absolute trace of the difference by \(Cm e^{-18J}(1+C\alpha+Ce^{-18J})^m=O(e^{-17J})\). Only a trace-class difference is used.

A retained closed path of the post-mark labels obeys \(v_{i+1}=Tv_i+f_i+d_i\) with \(r(f_i)\le .1r(v_i)+J,\ r(d_i)\le4R\), since each exterior mark shifts by radius at most \(2R\). This holds also on a vacuum flight. At a cyclic maximum \(M\), if the stable component dominates, the preceding time gives \(M\le(\lambda_{\rm hyp}^{-1}+.1)M+J+4R\). Otherwise the following time gives \((\lambda_{\rm hyp}-.1)M\le M+J+4R\). Therefore all post-mark times lie in the same fixed set \(r\le8(J+4R)\). For its polynomial-rank projector \(P\), the retained diagonal equals the ordinary finite-rank trace
\[
 {\rm Tr}_P(S+D_*)^m,\quad S=PS_0P=P_0+S_1,\quad
 D_*=P(\mathscr L_{B^L}\mathscr R_{(B^R)^*}-I)S_0P.                   \tag{6}
\]
There is no intermediate projection between a nonblank flight and its following marks. We have \(\|D_*\|\le C\alpha\). The three actual vacuum coefficients \(a=\langle e_0,D_*e_0\rangle\) are \(a_{BB}=2\Re(y_0-1)+\|B-I\|_{2,\mathrm{cov}}^2,\ a_{BI}=y_0-1,\ a_{II}=0\); here \(\|B-I\|_{2,\mathrm{cov}}^2=\|(B-I)e_0\|^2\le\alpha^2\), by the tracial identity-frequency coefficient. In particular \(m|a|=N^{-1/2+o(1)}\) as an upper bound.

## Long blank compression and convergent vacuum cluster estimate

Uniformly for \(bJ\le g\le2N\) one has \(\|S_1^g\|\le e^{-10J}\) for some absolute \(b\); \(\|S^g\|\le(1+Ce^{-18J})^g\) for all \(g\). This is not inferred by interchanging projection with exponentiation. In a retained free path with both endpoints in \(P\), B10 gives \(r_i\le.3\max(r_{i-1},r_{i+1})+J\) and the supersolution \(2J+C(R+J)2^{-\min(i,g-i)}\). Thus at \(\ell=\lceil\log_2(1+C(R+J))\rceil\ll J\) and \(g-\ell\) the small projection \(r\le2J+1\) may be inserted exactly even with the \(P\) cuts present. In the nonzero middle compressed factor TRACE501's positive weighted column bound (2) costs \(e^{-22}\) per date and the summable \(e^{-\|v\|_\infty/10}\) at the first input. Removing endpoint weights costs at most \(e^{32(2J+1)}\); all intermediate coordinate cuts decrease this positive majorant. The middle norm is \(\le C e^{-22(g-2\ell)+32(2J+1)}\); the two outer caps have norm \(\le(1+Ce^{-18J})^\ell\). This proves the claimed bound upon enlarging \(b\), using genuine dispersive hyperbolicity.

Expand (6) by active dates \(D_*\); put \(K=\lceil bJ\rceil+2\). The empty calendar has trace \(1+O({\rm rank}(P)e^{-10J})\). In nonempty calendars replace powers at cyclic blank runs of length \(\ge K-1\) by \(P_0\). All errors together cost \(\le C{\rm rank}(P)m e^{-10J}(1+C\alpha+Ce^{-18J})^m=O(e^{-9J})\), by the long-blank norm and telescoping. Calendars without a long blank have at least \(m/K\) active dates. Their absolute sum is bounded by the polynomial rank times \((1+Ce^{-18J})^m\sum_{j\ge m/K}\binom mj(C\alpha)^j\), superpolynomially and indeed \(O(e^{-9J})\) small. Every other calendar splits at long vacuum arcs into disjoint clusters. A singleton yields exactly \(a\); an \(h\ge2\) cluster contributes at most \((C\alpha)^h\) by the short-gap norm bound, adjusting the constant. At most \(mK^{h-1}\) placed clusters of size \(h\) are possible: specify the first site after its preceding long gap and its successive short increments. Each admissible calendar gives a unique set of placed clusters (also on the circle). Dropping mutual exclusions bounds the sum of all absolute activities by the exponential of their singleton and larger placed sums. The larger activity is \(\le C mK\alpha^2/(1-CK\alpha)\) and two or more singleton clusters cost at most \(e^{m|a|}-1-m|a|\). Restoring the signed empty and single-singleton terms gives for the original natural returns
\[
 {\rm av}_\chi[p_\chi(B^L)\overline{p_\chi(B^R)}]
   =1+ma+O((m|a|)^2+mK\alpha^2+e^{-8J}).                             \tag{7}
\]
Here \(p_\chi(I)\) is the undeformed trace. In \(BB-2\Re BI+II\) both constants and the scalar linear parts cancel. The surviving linear term is \(m\|B-I\|_{2,\mathrm{cov}}^2\le m\alpha^2\). By (4), (7) proves the simultaneous quenched estimate in (1). Neither a rank-one assumption about the integer adjoint nor an independent Gaussian field on each primitive is used.

## Why exceptional Gaussian fields cannot dominate the expectation

In one actual fibre, \(E_x=E_x^\chi\) has \(\sum E_x=I,\ \|E_x\|=1/N\). Put \(\xi_x=\Re z_x\). Two-vector weighted Cauchy gives \(\|\sum e^{tz_x}E_x\|\le\|\sum e^{t\xi_x}E_x\|\), uniformly even for nonnormal complex multipliers. We claim, all \(m\le2N\),
\[
 {\bf E}\|B^\chi(z)\|^{4m}\le \exp\{C(1+\lambda)\log N\}.             \tag{8}
\]
The zero-intensity case is immediate. Otherwise clamp the real normals to \([-L,L]\), \(L=128(1+\lambda)/t\). For every unit vector \(v\), \(p_x=\langle v,E_xv\rangle\) have sum one and maximum \(1/N\). The clamped function \(f=\sup_v\log\sum p_x e^{t\xi_x}\) is Lipschitz in the original normals with constant \(l\le t e^{2tL}/\sqrt N\) by the gradient, preserved under a supremum and coordinate clamping. Its median is \(\le C(\sqrt{\lambda\log N}+\lambda\log N)/N\): the single-fibre real first-order matrix bound in (3) and \(\max|\xi|\le C\sqrt{\log N}\) hold on probability \(>.8\); Taylor's second-order maximum bound applies there with the clamp inactive. For any \(l\)-Lipschitz Gaussian function, \({\bf E}e^{v(f-{\bf E}f)}\le e^{Cv^2l^2}\): interpolate independent normals \(h,g\) by \(h\cos u+g\sin u\), integrate its derivative against \(g\cos u-h\sin u\), independent of the evaluation point for each \(u\); Jensen on the normalized \(u\)-integral and the ordinary conditional Gaussian mgf give the assertion. Smooth approximation handles Lipschitz functions. This also bounds the mean minus median by \(Cl\). At \(v=4m\), \(m^2l^2\le C\lambda e^{512(1+\lambda)}=(\log N)^{o(1)}\) as an upper bound for \(\lambda=o(\log\log N)\). For discarded tails \(\|B^\chi\|^{4m}\le e^{4mt\max|\xi|}\); the union and one-dimensional normal integral above \(L\ge16mt\) bound the contribution by \(C N^2(1+mt)e^{-L^2/4}\). This proves (8).

Hölder, not independence, gives \({\bf E}|p_\chi(z)|^4\le N^4\prod_{j<m}({\bf E}\|B^{\chi_j}(z)\|^{4m})^{1/m}\le N^{4+C(1+\lambda)}\). Cauchy on the exceptional event of (3) followed by the uniform return average gives its total contribution to (1) at most \(N^{-D-2}\), on increasing \(A_0\); also \(|p_\chi(0)|\le N\). This proves (1) unconditionally in the Gaussian field. Equation (2) follows by Cauchy on every orbit of \(m\) labels and the exact holomorphic mean. The finite sums of Gaussian exponentials are square-integrable and entire, so distinct homogeneous chaos orders are orthogonal; taking all of them is precisely (2), and c09649ff's strictly positive first order supplies the lower canonical bound. No equality on the proper-period component in the deformed model is invoked.

**Direct sources:** TRACE501 (2), TRACE695 B4–B10, TRACE556/FM013 true comb, c09649ff (physical lift and linear normalization), 86f98956 (full occupation tensor), elementary Gaussian trace moment estimate also used in 834e87bf. The arbitrarily many true dated multipliers and their three nonlinear return products are controlled here. No new external scientific contract.
