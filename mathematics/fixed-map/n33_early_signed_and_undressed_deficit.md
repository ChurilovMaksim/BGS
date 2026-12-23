# Explicit finite signed and undressed two-hop deficits at the actual first Pell return

**Claim:** `BGS-TRACE-1107`.

This is only the original zero-character fixed-coupling \(U=e^{isA}M\), \(N=41^{33}\), \(s=N10^{-80}\), \(T=5N/41\), \(M^T=\omega I\). It uses the actual first-period modulus upper in TRACE-994 and the present elementary bare commutant estimates. No minimum Floquet gap, long clock other than this first \(T\), or nonnumerical semiclassical onset is used. The constants are extremely small; neither decay nor a result on an infinite subsequence follows.

Write \(C_T=\operatorname{tr}_N(AU^T A U^{-T})\), \(P_h=N^{-1}\sum_a|\sum_b|A_{ab}|^2e^{ih\theta_b}|^2\), and \(c_0=\operatorname{tr}_N A^2\). The claims are
\[
           c_0-C_T>6\cdot10^{-61},\qquad P_0-P_T>10^{-131}.
                                                               \tag{1}
\]
The second is a deficit from the exact finite \(P_0\), not from \(c_0^2\).

## 1. Bare Cartan orbit averages in operator norm

Put \(p=41\) and use the exact odd modular Weyl convention. A split bare dilation with multiplier \(\lambda\) of order \(T=5p^{32}\), after metaplectic change of coordinates, has eight cycles of length \(T_r=5p^{32-r}\) at each valuation \(r=0,\ldots,32\) and one fixed point \(0\). Its maximal eigenspace rank is \(8\cdot33+1=265\). If a Weyl label has **unit in both split coordinates**, then
\[
 \left\|\frac1T\sum_{j<T} \operatorname{Ad}(M^j)(W_v)\right\|_{\rm op}
          < 6\cdot10^{-6}.                                   \tag{2}
\]
Here is a direct proof. The orbital average compresses \(W_v\) to the eigenspaces of the dilation. In split position space write \(W_v=W(a,b)\), \(a,b\) both units. Bare eigenstates on each dilation cycle are normalized multiplicative characters of the order-\(T_r\) subgroup at modulus \(p^{33-r}\), restricted to a coset. The coset indicator extends as an average of eight characters of the full unit group, of coefficient \(\ell^1\) mass one. The two position arguments \(x,x+a\) cannot both be divisible by \(p\); up to interchanging via the adjoint, matrix entries are between valuation \(r\) and the unit annulus. Fixed-point entries have the trivial \(T_0^{-1/2}\) bound.

For \(r\ge11\), overlap and normalization give \(\sqrt{T_r/T_0}\le p^{-11/2}\). For \(0\le r\le10\), split \(x=x_0+p^\ell t\), \(\ell=\lceil(33+r)/2\rceil\), \(K=33-\ell\ge11\). Characters on \(1+p^{\ell-r}\mathbb Z\) modulo \(p^{33-r}\), and on \(1+p^\ell\mathbb Z\) modulo \(p^{33}\), linearize exactly because the corresponding squared steps vanish. With \(u=x_0/p^r\), the \(t\)-sum has phase proportional to \(b+c/u+\widetilde c/(p^r u+a)\) modulo \(p^K\), for character coefficients \(c,\widetilde c\) (their signs are immaterial). The allowed denominators are units; for \(r=0\) the extra exclusion \(u+a\equiv0\pmod p\) is fixed across the inner sum. The numerator is a quadratic with leading term \(bp^r u^2\), so its content has valuation \(d\le r\). A primitive quadratic modulo \(p^m\) has at most \(2p^{\lfloor m/2\rfloor}\) roots: if leading coefficient is a unit complete the square; if only its linear coefficient is a unit use its simple-root lift; otherwise there are no roots. Therefore stationarity occurs on at most \(2p^{-(K-d)/2}\) of the \(u\)-residues. They are sampled through all residues mod \(p^K\) since \(\ell-r\ge K\). The matrix-entry modulus after normalization by \(\sqrt{T_rT_0}=(5/p)p^{33-r/2}\) is at most \((2p/5)p^{-K/2}\); the eight-character extensions do not enlarge it. Multiplying by maximal rank 265 gives \(265(2p/5)p^{-11/2}<6\cdot10^{-6}\), as claimed.

The same estimate applies on normalized matrix HS space to an averaged left-right Weyl word
\[
   \frac1T\sum_{j<T} [X\mapsto W_{S^j u}X W_{S^j w}]
                                                               \tag{3}
\]
whenever \(\sigma(u,Su)-\sigma(w,Sw)\) is a unit mod \(p\). Indeed the doubled Weyl form on left/right labels is \(\sigma\oplus(-\sigma)\). The span of \((u,w),(Su,Sw)\) is a nondegenerate free symplectic plane over \(\mathbb Z/p^{33}\); exact Cayley--Hamilton makes it invariant. Its Weyl algebra is a copy of the dimension-\(N\) clock-and-shift matrix algebra acting with multiplicity on the full HS space: diagonalizing one Weyl generator gives equal-sized eigenspaces permuted transitively by the other. The restricted classical action is split with eigenvalues \(\lambda,\lambda^{-1}\) and the initial label has both split coordinates units since its pairing with its image is a unit. Thus the same dimension-\(N\) dilation calculation applies to its irreducible factor and bounds the operator norm of (3). Using modular midpoint Weyls makes both the doubled phase and intertwining exact.

## 2. A finite polynomial-free commutator gap on the bare commutant

Write \(A=A_7+G\), \(A_7=.45(W_v+W_{-v})\) for the \(u\)-frequency-seven rail (raw norm \(Q(v)=-98\)); its Weyl coefficient sum is .9. The rest has Wiener sum \(<.251\), since the audited full sum is \(<1.151\). Let \(R_*\) denote position parity and \(R_0=(R_*-I/N)/\sqrt{1-N^{-2}}\) its centered unit normalized-HS version. Parity commutes \(M,A_7\); its odd intersection with \(G\) is nonzero and \(\|[G,R_0]\|_{2,N}>.014\) from the \(0.01\sin u\) term alone.

For \(X\) commuting \(M\), its commutator norm with any Hermitian \(A_0\) equals the period average of the corresponding norms with \(A_{0,j}=\operatorname{Ad}(M^j)A_0\). The averaged cosine square is
\[
 \|[A_7,Y]\|_2^2
  =\operatorname{tr}_N(\overline{A_7^2}(YY^*+Y^*Y))
      -4(.45)^2\langle Y,(\mathcal Q_s+J_R\mathcal Q_s J_R)Y\rangle ,
\]
where \(\mathcal Q=\operatorname{Av}_{j<T}\operatorname{Ad}(W_{S^j v})\), \(\mathcal Q_s=(\mathcal Q+\mathcal Q^*)/2\), \(J_R(Y)=YR_*\), and overline on \(A_7^2\) is bare orbit averaging. Indeed \(W_u Y W_u=(\operatorname{Ad}W_u)(Y R_*)R_*\). The nonidentity part of \(\overline{A_7^2}\) has operator norm \(<.405\cdot6\cdot10^{-6}\) by (2).

The nonzero multipliers of \(\mathcal Q_s\) in the Weyl basis have real part at most .93 for reduced conductors \(p^j\), \(j\le3\), and at most \(1/(5p)\) for \(j\ge4\). To see the first-conductor bound, the normalized complete Cartan phase has representatives \(az+b/z\bmod41\), \(z\in(1,37,16,18,10)\), with \(a,b\) not both zero. The minimum sum of the five squared centered residues is 74, verified by looping \(0\le a,b<41\), excluding \(0,0\). The elementary \(\cos(2\pi t/p)\le1-8t^2/p^2\) for \(|t|\le p/2\) gives the bound .93. For \(j\ge2\), decompose \(z=z_0+p^{\lceil j/2\rceil}t\). The inner phase survives only if \(a z_0^2=b\pmod{p^{\lfloor j/2\rfloor}}\); either there are no solutions or there is at most one residue in the order-five subgroup modulo \(p\) (squaring bijective there) and its unique Hensel lift. The normalized modulus is at most \(p^{1-\lfloor j/2\rfloor}/5\), which is at most .2 for \(j=2,3\) and at most \(1/(5p)\) thereafter.

The Weyl projections onto conductors at most \(p^3\) in the bases \(\{W_w\}\) and \(\{W_w R_*\}\) have product norm at most \(p^6/N\): each has dimension \(p^6\), and every cross inner product has modulus \(1/N\), by the unique fixed point of an affine parity map on the odd position grid. The norm of the sum of two orthogonal projections is at most \(1+\|\text{their product}\|\). It follows that for \(Y\perp I,R_*\),
\[
 \langle Y,(\mathcal Q_s+J_R\mathcal Q_s J_R)Y\rangle
   \le [.93(1+p^6/N)+2/(5p)]\|Y\|_2^2<.94\|Y\|_2^2 .
\]
Thus \(\|[A_7,Y]\|_2^2>.048\|Y\|_2^2\) for such \(Y\) commuting \(M\).

For bare commuting centered \(X=\xi R_0+Y\), \(Y\perp I,R_*\), the sum of the two separate squared commutators exceeds \(1.55\cdot10^{-5}\|X\|_2^2\): when \(\|Y\|_2\ge\|X\|_2/50\) use the cosine bound, and otherwise
\(\|[G,X]\|_2\ge .014|\xi|-.502\|Y\|_2 > .00395\|X\|_2\).
Their cross in \(\|[A,X]\|_2^2\) consists, after bare averaging, of four products: two on one side of \(X\) and two left-right products. In the first two, every label of \(A_7G\) or \(G A_7\) has unit split norm. For \(l=0\) the summed horizontal carrier \(b\) is nonzero and \(|b|\le16\); for \(l=\pm1\), the only possible singular integers in \([-15,15]\) from \(1-2b^2\equiv0\pmod{41}\) are \(\pm12\), which cannot equal \(\pm7+k\) for \(k=0,\pm1,\pm6,\pm7,\pm8\). So (2) bounds each such product average in op norm by \(.9(.251)(6\cdot10^{-6})\). For the two left-right products use (3): the \(A_7\) raw norm \(-98\) differs by a unit from every rest norm, in the literal list \(-162,-128,-127,-97,-72,-71,-50,-8,-2,-1,1\); the symplectic pairing difference is twice the norm difference in raw coordinates. Thus all four terms, including the factor two in the real cross, cost at most \(8(.9)(.251)(6\cdot10^{-6})\|X\|_2^2<1.085\cdot10^{-5}\|X\|_2^2\). This proves the claimed finite bare gap, with no bound on the operator norm of \(X\):
\[
           \|[A,X]\|_{2,N}^2\ge 4\cdot10^{-6}\|X\|_{2,N}^2
                   \quad([M,X]=0,\ \operatorname{tr}_N X=0). \tag{4}
\]

## 3. Transfer to actual finite positive and negative row gaps

For \(X\) commuting \(U\), \(\delta=\|[A,X]\|_2\), the identity \(M=K^*U\) and Duhamel give \(\|[M,X]\|_2\le s\delta\). Consequently
\(\|X-\Pi_M X\|_2\le(T-1)s\delta/2\), by bare period conjugate averaging. If \(X\) is centered unit HS and \(\delta\le4.5\cdot10^{-29}\), then \(Ts<3.4\cdot10^{25}\) implies \(\|\Pi_M X\|_2>.999\), while \(\|[A,\Pi_M X]\|_2\le(1+\|A\|Ts)\delta<.00181\). This contradicts (4). Hence the actual positive commutant gap is \(\gamma_N>2\cdot10^{-57}\) at this finite dimension.

For clarity the lower row bound is explicit here. TRACE-1045 supplies its bare three-date classical inequality \(\sum_{j=0}^2(g\circ S^j)^2>4\cdot10^{-8}\) everywhere (either orientation by shifting dates). Its finite trigonometric symbol \(H\) has Fourier support radius \(\le882\) and Wiener norm \(<4\). Quantize a positive anti-Wick frame by a unit vector constant on an interval of \(\ell=\lfloor\sqrt N\rfloor\) position sites and zero elsewhere, with all grid Weyl translates. The multiplier on a frequency of radius \(\le1000\) differs from one by at most \(20|v|_\infty/\sqrt N\): the overlap of a translate loses at most \(|v|_\infty/\ell\) of its sites, and the modulation and midpoint phase on the remaining interval are bounded by \(2\pi |v|_\infty(\ell+|v|_\infty)/N\). Thus \(\|\operatorname{AW}(H)-\operatorname{Op}(H)\|<80000/\sqrt N<8\cdot10^{-22}\). Bare covariance is exact and the finite Weyl product phase error in the three squares is \(<225/N\) (pairwise \(|\sigma|\le18\), unchanged by the metaplectic). Replacing the two nontrivial bare conjugations by actual ones costs \(<2\cdot10^{-26}\), by the one-step norm bound. Hence \(\sum_{j=0}^2\operatorname{Ad}(U)^j A^2\succeq 3\cdot10^{-8} I\). Testing each actual eigenstate gives \(r_a=(A^2)_{aa}\ge r_0=10^{-8}\).

Set \(W_{ab}=|A_{ab}|^2\), \(P_{ab}=W_{ab}/r_a\), \(\pi_a=r_a/(Nc_0)\), and \(R=\|A\|^2<1.325\). The exact row-normalized positive gap is larger than \(\gamma=7.5\cdot10^{-58}\), from \(\gamma_N/(2R)\). For the finite negative gap one need not invoke any asymptotic entropy onset. For \(\|x\|_{\pi}=1\), write \(E=\langle x,(I+P)x\rangle_\pi\). Reverse triangle gives \(\langle |x|,(I-P)|x|\rangle_\pi\le E\), so \(\operatorname{Var}_{\pi}|x|\le E/\gamma\). Let \(u_a=x_a/|x_a|\) (arbitrary unit modulus at zero). Then
\(\|x-u\|_{\pi}^2=2(1-\mathbb E_\pi|x|)\le2E/\gamma\). Thus
\(\langle u,(I+P)u\rangle_\pi^{1/2}\le (1+2/\sqrt\gamma)\sqrt E\).
For \(D_u=\operatorname{diag}(u_a)\) unitary, ordinary cubic telescoping gives
\[
  \|A D_u+D_u A\|_2=\|A+D_u A D_u^*\|_2
       \ge 2|\operatorname{tr}_N A^3|/(3\|A\|^2)>.0067 .
\]
In fact the exact classical \(\int g^3=-2691/200000\); write \(g=V+a h\), integrate \(p\) to \(V^3+\frac32Va^2\), and use the Fourier coefficients of \(V\) with denominator 800 and of \(a\) with denominator 400. The constant-term numerators are \(-6988800\) and \(16640\), so their combination over \(800^3\) is \(-6988800+6(16640)\). The three Weyl factors differ from their classical multiplication by phase error \(O(N^{-1})\), bounded by \(300/N\) by their fixed support and Wiener sums; hence \(|\operatorname{tr}_N A^3|>.0134\). The exact Markov-factor identity gives \(\langle u,(I+P)u\rangle_\pi>5\cdot10^{-5}\). Finally \((1+2/\sqrt\gamma)^2\le9/\gamma\), proving the explicit finite negative gap \(\delta_->4\cdot10^{-63}\).

TRACE-994 gives \(|q_T|<.9996877\), hence \(1-|q_T|^2>.000624\). Apply \(\gamma_N\) to the centered actual \(U^T\) to obtain the first bound of (1). The exact raw Loewner comparison \(P_0-P_T\ge r_0\delta_-(c_0-C_T)\) then proves the second. These are one-dimensional finite lower deficits and do not certify meaningful suppression, persistence, or a full BGS result.
