# Principal caustic packet: exact arithmetic and sparse echo exclusions

**BGS-TRACE-1030.**

Scope: the literal fixed map \(U=KM\) on \(N=41^n\), \(\tau=10^{-80}\), after the principal caustic reduction of the TRACE-1022 linear four-cycle term. Let \(D_0=\sum_{k\in I_N}d_k W_{k,0}\) be the actual extracted principal multiplication packet at \(q_0=1/14\), with \(I_N\) a consecutive interval of \(O_\tau(\sqrt N)\) integers and \(\sup_k|d_k|\ll_\tau N^{-3/2}\). Its actual charged trace at integer \(j\) is
\[
 t_j=\operatorname{tr}_N(D_0 M U^{j-1})
     =\operatorname{tr}_N(D_0 Q_j M^j),\qquad
 Q_j=M(U^{j-1}M^{-(j-1)})M^*.
\]
Use the exact prescribed native values for the three unmarked traces \(q_d=\operatorname{tr}_N U^d\), and the unchanged first clock difference and duration kernel. No comparator replaces any of those three lines.

The four-cycle exponent-count estimate from the calibrated caustic reduction says that for any complex array \(b_j\),
\[
 \left|\mathcal S_{k,4}^{\rm lin}[b]\right|
 \ll_{\tau,k} N^{-1}\Big(\sup_j(|q|*|q|*|q|)(j)\Big)
                         \sum_{|j|\le 2N}|b_j|
 \ll_{\tau,k} \frac{N}{(\log N)^{3/2}}
                         \sum_{|j|\le 2N}|b_j|.
 \tag{1}
\]
Here we extend the three unmarked native traces as zero outside the necessary clocks; use the existing native \(\ell^1\) and \(\ell^2\) logarithmic bounds. In particular (1) is for the finite signed band, not an Abel coefficient.

## Exact metaplectic exclusion inside the actual coherent echo

Take \(g_j=1\) if \(5\nmid j\), \(g_j=41^{\min(n,1+v_{41}(j/5))}\) otherwise, with \(g_0=N\). For any Weyl label \(v\), TRACE-786 proves
\[
 \big|\operatorname{tr}_N(W_v M^j)\big|
   = (g_j/N)\mathbf 1_{v\equiv0\bmod g_j}.
 \tag{2}
\]
Unit scalar phases in ordinary versus strictly modular Weyl conventions do not affect (2). The bound for negative \(j\) follows as well by adjunction and Weyl relabeling, or directly from the same fixed-label kernel. Because the support is on a single horizontal label line, midpoint multiplication and (2) give, uniformly in the chosen Weyl label \(w\),
\[
 \left|\operatorname{tr}_N(D_0 W_w M^j)\right|
 \ll_\tau N^{-3/2}(g_j/N)(1+\sqrt N/g_j)
 \ll_\tau N^{-2}+g_jN^{-5/2}.
 \tag{3}
\]
Indeed the other coordinate of \(w\) must first be divisible by \(g_j\), and then \(k\) must lie in just one residue class modulo \(g_j\). This estimate uses no cancellation of the Gauss phases and includes exact high-conductor returns.

For each \(j\), expand the **actual unitary echo** \(Q_j=\sum_w c_w(j)W_w\), with \(\sum_w|c_w(j)|^2=1\). Choose any deterministic, possibly \(j\)-dependent set \(E_j\) of at most \(R_N\) labels, and let \(b_j\) be the corresponding contribution to \(t_j\) with all actual coefficients retained. By Cauchy and (3),
\[
 \sum_{|j|\le2N}|b_j|
 \ll_\tau \sqrt{R_N}\big(N^{-1}+N^{-5/2}\sum_{|j|\le2N}g_j\big)
 \ll_\tau N^{-1}\sqrt{R_N}.
\]
The last step uses \(\sum g_j=O(N\log N)\) by the exact divisibility decomposition, including \(j=0\). Thus (1) proves
\[
 |\mathcal S_{k,4}^{\rm lin}[b]|
 \ll_{\tau,k}\frac{\sqrt{R_N}}{(\log N)^{3/2}},
\]
which is \(o(1)\) if \(R_N=o((\log N)^3)\). This is an exact subtraction of a selected portion of the native echo, not a random model. In particular the actual scalar echo part \(c_0(j)I\) is negligible, as is the unweighted pure cat comparison \(t_j^M=\operatorname{tr}_N(D_0M^j)\) with the other lines held native. Every set of coefficients \(|c_w(j)|\ge1/\log N\) can be removed simultaneously, since there are at most \((\log N)^2\) of them at each clock. Separately, the actual full term on \(g_j\ge\sqrt N\) is negligible: by the conductor law there are only \(O(\sqrt N)\) such clocks and \(|t_j|\le\|D_0\|_{1,N}\ll_\tau N^{-3/2}\log N\), so use (1). The genuinely remaining sum is the coherent many-small-coefficient echo at the low-conductor bulk clocks. Unitarity gives only the per-clock \(\ell^2\) normalization of this echo; (2) does not bound its full signed pairing.

## A local obstruction to carrier integration by parts

There is no rapid surviving horizontal carrier in the actual operator \(A_0=D_0K^*\) on a bounded Fresnel tube. Indeed the backwards mixed kick satisfies \(S_{-\tau}(q_0,p)=-S_0\), \(S_{-\tau,q}(q_0,p)=-S_1\) exactly on the same invariant rail. Write \(x=\sqrt N(q-q_0)\), and let \(F(x)=\int_{-C}^{C}|A(s)|^2A(s)e^{2\pi i sx}ds\) from the audited profile. Uniformly for \(x\) in a fixed compact set, the mixed amplitude, after scaling by \(N\) and removing the plane-wave phase, has principal term
\[
 F(x)\,B_{0,-\tau}(q_0,p)
               e^{i S_{-\tau,qq}(q_0,p)x^2/2}.
\]
The two large carriers cancel exactly in this expression. The approximation follows by the Riemann sum for \(D_0\) and Taylor expansion of the backwards mixed phase. Local principal mixed-amplitude error is \(O_{C,\tau}(N^{-3/2})\) pointwise on the compact tube, hence \(O(N^{-7/4})\) in grid RMS (only \(O(\sqrt N)\) affected rows). The exact backwards transport remainder costs \(O_\tau(N^{-2})\) in normalized Hilbert--Schmidt norm after \(L^\infty\)-multiplying by \(D_0\). Fourier expansion in \(p\) represents the local model as a near-diagonal family of weighted position shifts sampling the actual \(U^j\) entries; it does not give a new bound on these long-time entries. The hard spatial tail is not discarded at the required timed scale here. In particular neither an oscillation of \(e^{2\pi i k_0(q-q_0)}\) alone nor the smallness of the bare return already settles the native charge.

## Explicit arithmetic and ordering checks

The identity defining \(Q_j\) is valid for *all* integers with group powers: \(Q_jM^j=M(U^{j-1}M^{-(j-1)})M^{j-1}=MU^{j-1}\), so no \(K\) or \(M\) moved through another matrix. In particular at the exact zero clock \(Q_0=MU^{-1}=K^*\) and \(t_0=\operatorname{tr}_N(D_0K^*)\); its bare marked leg is \(\operatorname{tr}_N D_0\), not \(t_0\). For all sufficiently large \(N\) the packet band does not contain \(k\equiv0\bmod N\), since the fixed tiny slope \(\beta_0\) is nonzero and the width is \(O(\sqrt N)\), so that bare zero-clock leg actually vanishes. This observation is not used in the estimate. For negative \(j\), \(\operatorname{tr}_N(W_v M^{-j})=\overline{\operatorname{tr}_N(W_{-v}M^j)}\) by trace cyclicity and adjunction in the Weyl convention up to an irrelevant unit scalar, and \(g_{-j}=g_j\). For \(j=0\), orthogonality of the Weyl basis gives exactly (2) with \(g_0=N\).

For each \(j>0\), \(g_j=1+\sum_{a=1}^n(41^a-41^{a-1})\mathbf1_{5\cdot41^{a-1}\mid j}\). Hence \(\sum_{1\le j\le 2N}g_j\le 2N(1+8n)\), and doubling then adding \(N\) handles the signed clocks. Let \(a_*=\lceil n/2\rceil\). The nonzero clocks with \(g_j\ge\sqrt N\) lie among the multiples of \(5\cdot41^{a_*-1}\), giving at most \(2\lfloor2N/(5\cdot41^{a_*-1})\rfloor\) such nonzero clocks. The three unmarked sequences in every estimate above are the original \(q_d\) of \(U\); \(b_j=t_j^M\) is only a comparison for the *one marked line*. For the sparse subtraction the coefficients on that line are actual \(c_w(j)\), with no comparison at all.

## Exact exclusion of entire position-shift lines and overlap of two native filters

There is a complementary removal supporting many Weyl labels at each time. For each \(j\) and position \(x\), allow an arbitrary deterministic set \(L_j(x)\) of at most \(r_N\) shifts \(\ell\). Keep in row \(x\) of the actual echo \(Q_j\) just the entries \((Q_j)_{x,x+\ell}\) with \(\ell\in L_j(x)\). The full retained row is an exact additive mask, not a surrogate unitary. If \(L_j(x)\) is independent of \(x\), a retained shift represents an entire horizontal Weyl coefficient line, with \(N\) labels; in particular retaining only \(\ell=0\) retains the full position-diagonal echo.

In this position basis every entry of \(M^j\) obeys \(\left|(M^j)_{y,x}\right|\le \sqrt{g_j/N}\). To see it, \(e_x\) is an eigenvector of the primitive position modulation. By exact covariance, \(M^je_x\) is an eigenvector of its Weyl-conjugate, whose shift component is an off-diagonal entry of the cat matrix power. Its modulus therefore repeats along the shift orbit of length \(N/g_j\); unit column norm proves the cap. For \(5\mid j\ne0\), the two off-diagonals of \((S^5-I)/41\) are units modulo 41; the same binomial lifting as in TRACE-786 gives their 41-adic valuations \(1+v_{41}(j/5)\), truncated at n. For \(5\nmid j\), the equal diagonal entries and off-diagonals differing by the unit factor two show that if either off-diagonal vanished modulo 41 then \(S^j\) would be scalar \(\pm I\); this contradicts its order five. Thus the relevant shift divisor is exactly \(g_j\). The \(j=0\) and inverse powers satisfy the same statement. By Cauchy–Schwarz in the retained row and \(\sum_y |(Q_j)_{xy}|^2=1\),
\[
 \left|\sum_{\ell\in L_j(x)}(Q_j)_{x,x+\ell}(M^j)_{x+\ell,x}\right|
  \le \sqrt{r_N g_j/N}.
\]
The conductor law gives \(\sum_{|j|\le 2N}\sqrt{g_j}=O(N)\): at layer \(a\), at most \(O(N/41^{a-1})\) nonzero clocks contribute, with weight \(41^{a/2}\), a summable geometric series, and the zero clock costs \(\sqrt N\). By \(\|D_0\|_{1,N}\ll_\tau N^{-3/2}\log N\),
\[
 \sum_{|j|\le2N}\left|\operatorname{tr}_N(D_0[\text{retained rows of }Q_j]M^j)\right|
 \ll_\tau N^{-1}\sqrt{r_N}\log N.
\]
Thus (1) makes any \(r_N=o(\log N)\) such lines or row-adaptive entries per row negligible. This is separate from the sparse Weyl-atom removal.

The low horizontal Fourier-period filter proved below is different from the time divisor \(g_j\). With \(Q=41^e\le\sqrt N\) it retains only the actual position-grid points \(q=v/Q\), which do not approach the rail closer than \(1/(14Q)\). Its retained normalized multiplier mass is \(O_\tau(N^{-5/2}Q\log(2Q))\). In the expanded bilinear sum the position grid filter is applied on the left of the sparse echo projection. Its mixed term is also negligible: apply the entry cap \(\sqrt{g_j/N}\) after a Weyl translation, bound \(\sum_{w\in E_j}|c_w(j)|\le\sqrt{R_N}\), and sum \(\sqrt{g_j}\) over actual clocks. After (1) the intersection bound is
\[
 O_{\tau,k}\!\left(\frac{\sqrt{R_N}\,Q\log(2Q)}
                   {N(\log N)^{3/2}}\right)=o(1).
\]
The same bound with \(\sqrt{r_N}\) applies to the intersection with the position-shift filter, by row Cauchy–Schwarz. For global shift sets \(L_j\), the projection onto those shift lines commutes with the projection onto a designated Weyl-atom set (each Weyl label has one translation component); their overlap is thereby a subset of the sparse atoms. The output-position grid projection is applied last and need not commute with the sparse Weyl projection. More generally, first omit high-time-conductor clocks, then remove any row-adaptive mask with \(r_N=o(\log N)\) entries per row from the actual echo, then remove any \(R_N=o(\log^3N)\) selected Weyl atoms from that remaining matrix (its normalized HS norm is at most one), and finally apply the position-grid projection on the left. The preceding mixed-term bounds and the triangle inequality justify the ordered removal; a later projection may refill earlier deleted entries or Fourier coefficients, so no simultaneous support or commutation assertion is made for row-adaptive masks. All three untouched traces are native. The residual is the high-denominator output-row evaluation of the remaining coherent echo at low time conductor; the estimates impose no cancellation on that residual.


## Low horizontal Fourier-period filtration

For each integer j set \(Y_j=MU^{j-1}=Q_jM^j\), a unitary, and \(a_j(k)=\operatorname{tr}_N(D_{k,0}Y_j)\), where \(D_{k,0}\) multiplies position x by \(e(kx/N)\) in the q-frequency convention. For \(Q=41^e\mid N\) let \(P_Q\) be averaging of the k-sequence over shifts \(k\mapsto k+Qh\), not a spectral projector of U. Exact finite character orthogonality selects the actual output positions \(x=Nv/Q\). Consequently the corresponding linear charged term is exactly
\[
 t_j^{(Q)}=\frac1N\sum_{v=0}^{Q-1}D_0(v/Q)(Y_j)_{Nv/Q,Nv/Q}.
\]
Since \(Q\equiv(-1)^e\pmod {14}\), the grid is at least \(1/(14Q)\) away from q0=1/14 and the harmonic-distance sum is at most \(C Q\log(2Q)\). Using the actual principal packet bound \(|D_0(q)|\ll N^{-1}/(1+\sqrt N d(q,q_0))\) and unitarity, \(\sup_j|t_j^{(Q)}|\ll N^{-5/2}Q\log(2Q)\). Formula (1) gives a negligible entire linear contribution for all Q≤√N. The same applies by adjunction to the mirror. This is exact native arithmetic, not an approximation of the spectrum by the cat. The nested filtration is a position-output grid on actual diagonal data; it should not be confused with the time divisor \(g_j\). A shifted mesh grid has at most one exceptional nearest site, whose normalized weight is O(N^-2), so the analogous fixed shifted-grid removal is also o(1). The high reduced spatial denominator data are not bounded by the removal.
