# An all-rank tail transfer for signed dictionary avoidance

**BGS-TRACE-1024.**
Consider the literal zero-character fixed map \(U=U_N\), \(\tau=10^{-80}\), \(N=41^n\). This note uses the coefficient, signed eligibility reduction and rank-one sewing of [the three-cycle theorem](native_foreign_three_cycle_cancellation.md) and the permutation class resummation of [the maximal-positive-gap theorem](native_maximal_rank_determinant_resummation.md). It retains lower-positive, upper-positive and inactive arrivals, including shared overlaps and same-source collisions. The no-foreign coefficient reduces exactly, after the controlled sewing approximation, to a determinant in physical dimension \(N\). The complete coefficient has a tail-space regularized determinant and an explicit singleton trace. On conjugate contours the completed tail transfer is positive semidefinite. None of these statements evaluates the complete no-long-word remainder or proves the canonical form-factor limit.

Write \(U=\sum_v W_v\), \(W_v=\kappa_vF_v\), \(p_v=|\kappa_v|^2\), \(B=\sum_vp_v W_v\), \(p_*=\max p_v\), \(\gamma=\sum p_v^2\). Use ordinary physical \(\operatorname{Tr}\) and \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). For each clock \(m\) and cutoff \(L=\lceil 7m/100\rceil+O(1)\), elementary order \(1\le k\le14\) has free clock \(M=m-kL>0\). As in the preceding theorems, after extracting \([x^M y^M]\) at this \(k\), sum with \(f(m/N)=(m/N)^2w(m/N)\): \(m^2\) comes from choosing the two physical roots, the trace-log gives sign \((-1)^k\) and division by \(k\), and sewing contributes \(N^{-k}\) with ordinary traces. Define \(q=xy\), \(D_x=(I-xU)^{-1}\), \(D_y=(I-yU^*)^{-1}\),
\[
 F_0=D_x-I,\quad G_0=D_y-I,\quad
 F_1=(1-q)D_x-I,\quad G_1=(1-q)D_y-I,\quad
 H=F_0+G_0,\quad P=I+H=(1-q)D_xD_y .
 \tag{1}
\]
The two \(F_1,G_1\) also equal \((1-q)F_0-qI,(1-q)G_0-qI\), respectively. Keeping the last terms is necessary at duration one.

## 1. Inactive corner and the local equality difference

Let \(\alpha\) be the upper successor, \(\beta\) the lower, \(\pi=\beta^{-1}\alpha\). At an arrival \(j\) its upper and lower predecessors are \(h=\alpha^{-1}j\), \(i=\beta^{-1}j=\pi(h)\). After sewing, the local matrix is the lower connector adjoint times the upper connector, in that order. Write \(a_t\) and \(b_t\) for the ending suffix grades of \(h\) and \(i\), counting \(t=1\) at the terminal site. When the upper and lower gaps are \(-r,-s\), \(r,s\ge0\), let \(d=r-s\). For \(d\ge0\), put \(u=s\). The shared prefix prescribes
\[
 E_{u,d}(b,a)=\prod_{t=1}^u{\bf1}_{a_{d+t}=b_t},
\]
and the exact predecessor test is \(E_{u,d}-E_{u+1,d}\). For \(d<0\) interchange the two shores. The leftover upper word for \(d\ge0\) is the adjoint of the weighted suffix \(W_{a_1}\cdots W_{a_d}\). In verifying this, use unitaries for the common prefix products, which cancel in their original order. Both copies of those sites were already charged to the suffix variables. Only surplus positions carry additional \(W\)-weights. This also covers either zero width, because the genuine equality subtraction at the lower touching gap supplies exactly the veto when both gaps are nonpositive.

For a fixed surplus \(d\), summing the common depth, including its signed duration multiplier, gives the elementary telescope
\[
 \sum_{u=0}^{J}q^{-u}(E_{u,d}-E_{u+1,d})
       =1+(1-q)\sum_{u=1}^{J}q^{-u}E_{u,d}-q^{-J}E_{J+1,d}.
 \tag{2}
\]
Use the upper multiplier \(x^{-d}\) for \(d\ge0\) and the lower multiplier \(y^{d}\) for \(d<0\) in addition to this formula. The last endpoint is controlled below in the Hilbert–Schmidt limit of nonsingleton kernels, and in the separate periodic singleton trace. No pointwise infinite identity on every tail is needed. The important exception to using the right side as an infinite trace is \(h=i,d=0\): then both widths are equal, the lower continuation is natural, and every original difference on the left is zero. It must be removed before any infinite singleton trace. When \(h\ne i\), equality of two sampled tail values does not mean equality of the source labels, so no additional geometric exclusion occurs.

This identity is conditional on the tail labels. In particular it remains valid when another corner uses some of those labels. The active corner pairs give the same telescoping as before: a nonzero negative prefix with its opposite predecessor substitution combines with the next length, supplying \(F_1\) or \(G_1\); the zero prefix gives \(F_0\) or \(G_0\). At an arrival with both gaps positive the complete guard has already canceled under sewing. These are all three surviving kinds of local transition.

## 2. Tail operators and the all-rank transfer

Use \(\mathscr H=L^2(p^{\mathbb N};\mathbb C^N)\), with inner product given by the iid tail law and the usual physical inner product. Define
\[
 (Sg)(b)=\sum_c p_cW_c^*\,g(c,b_1,b_2,\ldots),\qquad
 (M_ug)(b)=\mathbb E_a[{\bf1}_{a_{1:u}=b_{1:u}}g(a)].
 \tag{3}
\]
Thus \(M_0\) projects onto constant tails, not onto a scalar physical vector. Here \(R=(I-S/x)^{-1}\) and \(L=(I-S^*/y)^{-1}\) will denote tail resolvents, not the word cutoff \(L\) in the introduction; when needed write \(L_{\rm tail}\) for the latter resolvent to avoid ambiguity. Put
\[
 R_x^{\rm tail}=(I-S/x)^{-1},\qquad R_y^{\rm tail}=(I-S^*/y)^{-1},\qquad
 \mathcal M=\sum_{u\ge0} q^{-u} M_u .
 \tag{4}
\]
We use the superscripted notation below. \(M_u S^d\) has kernel \(E_{u,d}(b,a)(W_{a_1}\cdots W_{a_d})^*\) with respect to the iid law; this follows by applying \(S\) \(d\) times in (3). Its mirror \(S^{*d}M_u\) gives the other surplus. For finite tail cutoffs, normalized basis vectors carry \(\sqrt{p(\mathbf a)p(\mathbf b)}\) in the transfer matrix, so a cycle trace charges each physical source its iid probability exactly once. There is no independent law for two appearances of the same ending suffix grade.

The active terms and (2) give the full generic transfer
\[
 \begin{split}
 \mathcal Q={}& H M_0+G_1M_0(R_x^{\rm tail}-I)
                        +(R_y^{\rm tail}-I)M_0 F_1\\
 &+M_0R_x^{\rm tail}+R_y^{\rm tail}M_0-M_0\\
 &+(1-q)\big((\mathcal M-M_0)R_x^{\rm tail}
             +R_y^{\rm tail}(\mathcal M-M_0)-(\mathcal M-M_0)\big).
 \end{split}
 \tag{5}
\]
For example the upper-positive active branch starts with \(F_0M_0\) and then inserts the lower suffix string on its left, giving \((R_y^{\rm tail}-I)M_0F_1\). The upper-only mirror is \(G_1M_0(R_x^{\rm tail}-I)\). The second line in (5) is precisely the inactive depth-zero basis: zero-zero once and nonzero surplus on either side. The third line comprises the matched-depth tails in (2). All matrix products act in the explicit local order, so neither physical phases nor grade equality tests have been commuted past a free propagator.

For a nonsingleton sewn cycle the local matrices run along the pairs \(h\to i=\pi(h)\); summing all tail labels and inactive/active alternatives therefore gives \(\operatorname{Tr}_{\mathscr H}\mathcal Q^\ell\) for its length \(\ell\ge2\). Before taking the infinite-tail limit this is the ordinary finite normalized-law transfer trace, not a phase average. As in the [preceding sewing proof](native_foreign_three_cycle_cancellation.md), it applies after the controlled signed eligibility and fixed-core replacement. The sums are uniform over bounded cutoff perturbations.

For clarity, the infinite series are used only on the annulus of coefficient extraction with \(|x|,|y|>\sqrt\gamma\) and \(|q|>\sqrt\gamma\), where \(q=xy\); \(|x|=|y|=e^{-1/N}\) satisfies all these conditions for large \(N\). In the Hilbert–Schmidt norm normalized by \(\sqrt N\) on the operator tail space,
\[
 \|S\|\le\sqrt\gamma,\quad SS^*=\gamma I,\quad
 \|M_u\|_{\mathrm{op}}\le p_*^u,\quad
 \|M_u\|_{2,\mathrm{norm}}=\gamma^{u/2}.
 \tag{6}
\]
Here \(S^*g(a)=W_{a_1}g(a_2,a_3,\ldots)\). In the finite cylinder basis, \(M_u\) is the conditional projection onto the first \(u\) sites times multiplication by their probability; thus its nonzero eigenvalues are the prefix probabilities, each with physical multiplicity \(N\). These identities prove (6). In particular \(\mathcal Q\) is Hilbert–Schmidt, with physical normalization \(N^{-1/2}\|\cdot\|_{\rm HS}\); it need not be trace class. Geometric tails in \(d,u\) are exponentially small in their chosen fixed cutoffs, using (6). For \(\ell\ge2\), the difference between finite and extended \(\operatorname{Tr}\mathcal Q^\ell\) is bounded by the telescoping expansion with two Hilbert–Schmidt factors and \(\ell-2\) bounded factors. For fixed \(k\le14\) all other losses on the contour are polynomial in \(N\), so a fixed sufficiently large truncation makes the error \(O(N^{-D})\) for any prescribed \(D\). The same holds for the finite telescope endpoint at \(u\) in nonsingleton cycles. Do not remove the \(k\)-truncation after extending negative powers of \(x,y\).

## 3. The singleton correction and the no-foreign matrix

For a singleton \(h=i\) the same physical ending suffix is used on both sides. Equal-width inactive terms vanish before (2). For \(d>0\) the condition \(E_{u,d}(a,a)\) makes the first \(u+d\) grades periodic along the \(d\) residue classes. Its probability is at most \(p_*^u\) by successive conditioning; the exact average with surplus is an ordered product of \(d\) factors \(\sum_v p_v^{\,n_j}W_v^*\), with \(n_j=1+\lfloor (u+d-j)/d\rfloor\) for \(1\le j\le d\), in reverse residue order. The upper and lower nonzero surplus tails therefore converge in ordinary physical operator norm after this diagonal special treatment. Define
\[
 T_{\rm per}=\sum_{d,u\ge1}q^{-u}
 \left[x^{-d}\mathbb E_a(P_d(a)^*E_{u,d}(a,a))
       +y^{-d}\mathbb E_a(P_d(a)E_{u,d}(a,a))\right],
 \qquad P_d(a)=W_{a_1}\cdots W_{a_d}.
\]
It has norm \(O_\tau(p_*^{3/2})\) on the chosen annulus. Depth zero contributes \(\sum_{d\ge1}x^{-d}(B^*)^d=R_x\) and \(\sum_{d\ge1}y^{-d}B^d=R_y\). Combining these terms with the two active singleton branches using (1) gives the ordinary singleton power sum
\[
 s_1^{\rm full}
   =\operatorname{Tr}_N\!\left[
           H+(1-q)\big(R_yD_x+D_yR_x+T_{\rm per}\big)\right].
 \tag{7}
\]
Here \(R_x=(B^*/x)(I-B^*/x)^{-1}\) and \(R_y=(B/y)(I-B/y)^{-1}\), now physical operators. In particular (7), not an unregularized trace of (5), is the singleton prescribed by the actual finite coefficient.

For the no-foreign coefficient, the upper-positive lower-touching term keeps just bare \(F_0\); the lower-positive upper-width correction remains. At an inactive arrival the only permitted lower width is zero, with its true restart and, if natural, subtraction. Thus the generic tail transfer off singletons reduces to
\[
 \mathcal Q_{\rm nf}=P M_0+(1-q)D_y M_0(R_x^{\rm tail}-I).
\]
Its image is constant-tail. On constants \(M_0(R_x^{\rm tail}-I)M_0=R_x\), by exact iid averaging. Put
\[
 \widetilde P=P+(1-q)D_yR_x .
 \tag{8}
\]
Every nonsingleton has trace \(\operatorname{Tr}_N\widetilde P^\ell\). At a singleton natural both-touch subtracts \(I\) once, so \(s_1^{\rm nf}=\operatorname{Tr}_N(\widetilde P-I)\). This is an all-rank physical-dimension reduction, not the maximal-positive formula with its \(-qI\) endpoint discarded by assumption. In the uncharged specialization \(B=0\) and with all equality tails omitted, the nonsingleton matrix is precisely \(P\) and the singleton is \(\operatorname{Tr}_N(P-I)\).


## 4. Fredholm resummation with the actual singleton

For a fixed \(k,m,L\), first use finite suffix cutoffs and then the estimates above. Let \(s_\ell=\operatorname{Tr}_{\mathscr H}\mathcal Q^\ell\) for \(\ell\ge2\), and use (7) for \(s_1\). These are the power sums in the cycle product of the [Schur–Weyl/hook resummation](native_maximal_rank_determinant_resummation.md). That resummation is a polynomial in the first \(k\) power sums, so it remains valid at this specialization even though \(s_1\) is not \(\operatorname{Tr}\mathcal Q\). Equivalently put
\[
 \mathcal L(t,z)= -\frac zN\,s_1+
     \log\det\nolimits_2(I-tz\mathcal Q/N)-
     \log\det\nolimits_2(I+(1-t)z\mathcal Q/N).
 \tag{9}
\]
Here \(\log\det_2(I+X)=\sum_{\ell\ge2}(-1)^{\ell+1}\operatorname{Tr}(X^\ell)/\ell\) close to zero. This removes the divergent singleton from the auxiliary operator before putting it back with its correct geometric value. With indeterminate \(v\) marking cycles, the coefficientwise Borel generating function is
\[
 \int_0^1\big(\exp(v\mathcal L(t,z))-1\big)\,dt .
\]
Multiply the \(z^k\) coefficients by \((k-1)!\), extract \([x^{m-kL}y^{m-kL}]\) at each fixed \(m,L,k\), and sum with \(f(m/N)\). The power normalization is always \(N^k\), not the tail-space dimension. The formula is for the prescribed elementary-order cutoff; the inverse Borel operation is coefficientwise, not an integral assertion for arbitrary high order after extending negative powers.

For the no-foreign coefficient (8) gives a finite exact specialization:
\[
 \exp(\mathcal L_{\rm nf}(t,z))
      =e^{z}\frac{\det_N(I-tz\widetilde P/N)}
                       {\det_N(I+(1-t)z\widetilde P/N)} .
 \tag{10}
\]
The factor \(e^z\) corrects precisely the missing natural singleton, not a phase gauge. Setting \(B=0\) in (10) replaces \(\widetilde P\) by \(P\), and agrees with the uncharged shell after completing the inactive corner. The full minus the no-foreign coefficient is obtained by subtracting their Borel generating functions; the distinction does not require subtracting one entire log from the physical observable.

## 5. Conjugate positivity and quantitative Abel comparisons

Let \(y=\bar x\), \(\rho=|x|\), \(\sqrt\gamma<q=\rho^2<1\), and denote \(R=R_x^{\rm tail}\), so \(R_y^{\rm tail}=R^*\). Write \(D=D_x\), and put \(P_{\rm dens}=\operatorname{tr}_N P\ge0\), \(P=(1-q)D^*D\). The following tail covariance inequality is central:
\[
 S^*M_u S\preceq M_{u+1}.
 \tag{11}
\]
For a prefix \(b\) of length \(u\), abbreviate the conditional tail average of \(g(c,b,\cdot)\) by \(g_c(b)\). The corresponding quadratic form for \(S^*M_uS\) has weight \(p(b)^2\) and vector norm \(\|\sum_c p_c W_c^*g_c(b)\|^2\). Cauchy bounds this by \((\sum_c\|W_c\|_{\rm op}^2)\sum_c p_c^2\|g_c(b)\|^2=\sum_c p_c^2\|g_c(b)\|^2\), giving exactly the form of \(M_{u+1}\). Thus
\[
 V=\mathcal M-M_0-q^{-1}S^*\mathcal M S\succeq0.
\]
Substitute (1) into (5) and use
\(M R+R^*M-M=R^*(M-q^{-1}S^*MS)R\), for selfadjoint \(M\), to get
\[
 \frac{\mathcal Q}{1-q}
       =(D+R-I)^*M_0(D+R-I)+R^*V R\succeq0 .
 \tag{11a}
\]
The calculation retains the full noncommuting physical amplitudes. In fact \(\mathcal Q\) is not trace class on these conjugate contours: the positive increments \(M_{u+1}-S^*M_uS\) each have ordinary trace \(N(1-\gamma)\); their positive weighted sum in \(V\) has infinite trace and the invertible \(R\) cannot remove this divergence. The regularized determinant and the separate singleton term are therefore essential. Positivity on the conjugate contour uses the completed inactive terms, not an absolute word bound. On a given parent tail \(b\), the increment \(M_{u+1}-S^*M_u S\) has a child block \(p(b)[\operatorname{diag}_c(p_c)\otimes I-V_bV_b^*]\) with row matrices of \(V_b\) equal to \(\sqrt{p_c}W_c\); \(V_b^*V_b=\gamma I\). This is another finite covariance expression for the same positivity.

Set \(\mathcal Q_0=P M_0\). Since \(\|R-I\|_{\mathrm{op}}\ll\sqrt{\gamma}\), \(\|V\|_{2,\mathrm{norm}}\le\|\mathcal M-M_0\|_{2,\mathrm{norm}}\ll\sqrt\gamma\), and
\(\|DM_0\|_{2,\mathrm{norm}}^2=P_{\rm dens}/(1-q)\), (11a) gives
\[
 \|\mathcal Q-\mathcal Q_0\|_{2,\mathrm{norm}}
       \ll \sqrt{\gamma}\,\sqrt{(1-q)(1+P_{\rm dens})}.
 \tag{12}
\]
One expands the crossed terms in \((D+R-I)^*M_0(D+R-I)\) using the operator bound on \(R-I\); the quadratic one costs \(O((1-q)\gamma)\). The no-foreign transfer satisfies the corresponding bound directly from (8) or its tail-space representation. At \(\rho=e^{-C_0/N}\) with fixed \(C_0>0\), these operators have norm \(O(N)\), and \(\|\mathcal Q_0\|_{2,\mathrm{norm}}^2\le C P_{\rm dens}/(1-q)\) because \(P\ge0\).

For complex \(|z|\) in a fixed sufficiently small disk, expand the regularized log series. In the normalized tail norm, the trace difference at order \(\ell\ge2\) is at most
\[
 \ell N\,\|\mathcal Q-\mathcal Q_0\|_{2,\mathrm{norm}}
       (\|\mathcal Q\|_{2,\mathrm{norm}}+\|\mathcal Q_0\|_{2,\mathrm{norm}})
       \max(\|\mathcal Q\|,\|\mathcal Q_0\|)^{\ell-2}.
\]
It follows from telescoping and two Hilbert–Schmidt factors. The factor \(N\) is precisely the physical normalization, not an effective number of tail states. In (9) the degree-two and higher log difference from the uncharged reference is thus
\[
 O\!\left(\frac{|z|^2\sqrt\gamma}{N}(1+P_{\rm dens})\right).
\]
The singleton formulas (7)–(8) add at most
\[
 O\!\left(|z|\|B\|_2\sqrt{(1-q)P_{\rm dens}}
           +|z|(1-q)p_*^{3/2}\right)
 \tag{13}
\]
in the full case and just the first term in the no-foreign case. Indeed \(\|R_x\|_2,\|R_y\|_2=O(\|B\|_2)\), and the singleton periodic tail is the small operator already handled in §3. These estimates compare the all-rank logarithms on an actual conjugate contour. Cauchy in the complex \(z\) disk and then angular integration give estimates on radial Abel generating functions, with density moments from taking fixed powers of these logs. They do not extract the individual radial coefficients or the signed canonical time band. Positivity (11a) is not a positivity assertion about those Laurent coefficients, so a separate coefficient or Tauberian estimate is required for a timed cancellation.
