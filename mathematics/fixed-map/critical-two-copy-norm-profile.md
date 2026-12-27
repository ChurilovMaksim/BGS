# Exact critical Heisenberg two-copy norm profile governed by the physical conductor-one rate

**Registry:** BGS-TRACE-1732. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

**Research draft, 27 December 2026.** This strengthens the sharp weak-channel threshold, now identifying the entire scalar \(2\to2\) distance profile at bounded \(N\beta^2\), for the actual same-return channel at every compatible deck and time in a fixed positive Heisenberg band. It uses the new dimension-uniform effective-semigroup argument (companion Gibbs-density draft) with the *full* cover base diagonal, not an independence approximation. The four-leg lower here matches an exact physical one-body upper; no equality in Jensen or scalar surrogate is assumed.

## 1. Statement

Let \(p=41,N=p^n\to\infty\), \(\beta=Nt\), and \({\cal M}_{h,m}\) be the actual compatible common-cover balanced two-copy moment from F6, acting on \(\mathcal K=\mathrm{End}((\mathbb C^N)^{\otimes2})\) in normalized Hilbert--Schmidt norm. Let \(P_{\rm H}\) be its Haar projection (identity and swap). For any fixed \(B<\infty\), \(0<a_-<a_+<\infty\), uniformly in
\(N\beta^2\le B,\ a_-N\le m\le a_+N,\ h\bmod N\), for real \(\beta\),
\[
 \boxed{\quad
   \|{\cal M}_{h,m}-P_{\rm H}\|_{2\to2}
        = \exp[-m\beta^2\,\lambda_*]+o(1).
       \quad}                                               \tag{1}
\]
The same result holds on the actual one-body moment with its rank-one Haar projection. In particular if \(N\beta_N^2\to b\in[0,\infty)\) and \(m_N/N\to a>0\), the norm at **every** compatible deck tends to \(\exp[-ab\lambda_*]\); a sequence of deck labels is arbitrary. The uniform distance \(d_N\) of sharp-weak-haar-threshold.md over the native \([5N/4,7N/4]\) band thus converges to \(\exp[-(5/4)b\lambda_*]\). Globally on \(|\beta_N|\le10^{-12}\), the positive-norm threshold remains precisely \(N\beta_N^2\to\infty\), by the already separate upper theorem in that packet.

The constant is explicit and native. Put \(\sigma_g^2=1650797/4000000\) (TRACE1609), \(S=33015940\), and set
\[
\begin{split}
 C_0={}&6601788+13000800\cos(2\pi/41)
 +200\cos(8\pi/41)+203600\cos(10\pi/41)\\
 &+13121800\cos(12\pi/41)+40400\cos(14\pi/41)
 +100\cos(18\pi/41)+976\cos(20\pi/41)\\
 &+41000\cos(22\pi/41)+400\cos(24\pi/41)
 +100\cos(26\pi/41)+400\cos(30\pi/41)\\
 &+1800\cos(32\pi/41)+400\cos(34\pi/41)
 +100\cos(36\pi/41)+1976\cos(38\pi/41)
 +100\cos(40\pi/41).
\end{split}
\]
Then \(\rho_*=C_0/S\) and
\[
 \lambda_*=\sigma_g^2(1-\rho_*),\qquad
 \rho_*=.8348163577698\ldots,\quad
 \lambda_*=.0681711652607\ldots.                             \tag{2}
\]
The decimal displays characterize the scale; the finite formula is exact. In particular the previously proved Jensen upper-obstruction exponent \(\sigma_g^2\) is not the sharp critical HS channel rate. This paper does not compute the full eigenvalue distribution of the critical channel or its fourth scalar trace moment, nor a trace norm critical profile or any single characteristic.

## 2. Analytic interface, including full compatible arithmetic of the return

Let \(D=\mathscr R_r(M_N)\) for \(r=1,2\), \(C_vX=[\sum_{j=1}^r W_v^{(j)}, X]\), and write the actual centered Fourier score coefficients as \(g_v\) (native 32-term table). The full-cover weighted transfer is \({\cal T}=e^{i\beta K}{\cal L}_0\), \({\cal L}_0f(x)=D f(Rx)\), \(K f=\sum_v g_v e(v\cdot x)C_vf(x)\). Its constant base cell is the complete fibre \(\mathcal K_r\), not merely the neutral total sector. Let \(P\) denote constant base mode, \(Q=I-P\); \(\|Q{\cal L}_0 Q\|\le20/21\), \(\|K\|\le15\) in the fixed anisotropic norm for these r. The exact conditional matrix-valued partial trace of \({\cal T}^m{\cal D}_h\) was justified in F6, with \({\cal D}_h f(x)=\mathscr R_r(W_{Jh})f(x-h/N)\).

For clarity the effective positive generator on constants is
\[
 G=\sum_v c_v C_v^*C_v,\qquad
 c_v=\tfrac12|g_v|^2+
       \sum_{u:\ Tu=v}\Re(\overline{g_v}g_u),
 \tag{3}
\]
where the second term is zero unless \(u,v\) are the genuine two native positive-lag pairs. The ordinary unreduced Weyls satisfy \(C_v^*=C_{-v}\) and \(C_v C_{-v}=C_{-v}C_v\), since the collective Weyl is normal. The two paired signs are conjugate, so replacing their products by these real parts is exact in the sum. Specifically only \(\pm(1,-1)\to\pm(1,1)\) occur; each endpoint's \(|g_v|=1/400\), each \(\Re\overline{g_v}g_u=-.28/400^2\). Thus every actual coefficient \(c_v\) is *strictly positive*, including the affected upper endpoints which have \(c_v=.22/400^2\). By the actual covariance arithmetic \(\sum_v c_v=\sigma_g^2/2=:c_*\), independent of N and of r. No signed mixed Fourier matrix is replaced by its absolute value in (3).

The companion critical semigroup theorem is:
\[
 \boxed{\quad
 {\cal M}_{h,m}
   = e^{-m\beta^2\bar G_N}\ D^m\mathscr R_r(W_{Jh}) + E,\qquad
       \|E\|_{2\to2}=o(1),
 \quad \bar G_N=\frac1{P_n}\sum_{j=0}^{P_n-1}D^{-j} G D^j,\quad
 P_n=5p^{n-1}.
       \quad}                                               \tag{4}
\]
The error is uniform on the range stated in §1. We record the proof details of the analytic interface here to make explicit which effective model is used. On actual constant data \(x_j=P{\cal T}^jP\), ordinary L² unitarity gives \(\|x_j\|\le1\) even though the full Fourier weight is anisotropic. In block notation \(A=P{\cal T}P=D-\tfrac12\beta^2PK^2PD+O(\beta^3)\), \(B=P{\cal T}Q=i\beta PK{\cal L}_0Q+O(\beta^2)\), \(C=Q{\cal T}P=i\beta QKPD+O(\beta^2)\), \(F=Q{\cal T}Q=Q{\cal L}_0Q+O(\beta)\), \(\|F\|<q_0<1\). Eliminating Q in the exact power recurrence gives
\[
  x_{j+1}=A x_j+B\sum_{\ell=0}^{j-1}F^\ell C x_{j-1-\ell}.
\]
The norm expansions replacing \(BF^\ell C\) by \(-\beta^2PK{\cal L}_0^{\ell+1}KPD\) have a summable \(O(|\beta|^3(\ell+1)q_0^{\max(\ell-1,0)})\) bound: two endpoint perturbations cost \(O(\beta^3 q_0^\ell)\), and a telescoping \(F^\ell-(Q{\cal L}_0 Q)^\ell\) costs \(O(|\beta|\ell q_0^{\ell-1})\) times \(\beta^2\). Among the exact native **integer base-frequency** returns, only \(\ell=0\) survives. Also \(x_j-Dx_{j-1}=O(\beta^2)\) uniformly since all memory norm terms are \(O(\beta^2)\). Thus for \(j\ge1\),
\[
 x_{j+1}=e^{-\beta^2G}D x_j+O(|\beta|^3),
\]
by (3) and \({\cal L}_0 C_u P=e(Tu\cdot x)\,C_{Tu}D\) on the base-kick frequency. The initial error \(x_1-e^{-\beta^2G}D\) is \(O(\beta^2)\). \(G\ge0\), so its exponential and the intervening D are contractions; telescoping the recursion yields \(\|x_m-(e^{-\beta^2G}D)^m\|\le C(\beta^2+m|\beta|^3)\), uniformly.

The **nonzero** weighted Fourier diagonals of the actual deck partial trace must not be discarded without estimation. The block recurrence above gives \(\|Q{\cal T}^jP\|\le C|\beta|\). The exact first-P-visit formula then gives \(\|Q{\cal T}^jQ\|\le C\beta^2+q_0^j\): the first-crossing factor \(P{\cal T}Q=O(\beta)\) is followed by a Q exit from P. On each \(k\ne0\) with weighted unit embedding \(\iota_k\), \({\cal D}_h\) remains in that k block, and
\[
 \|P{\cal T}{\cal D}_h\iota_k\|\le C|\beta|e^{-|k|_\infty/20},\qquad
 \|Q{\cal T}{\cal D}_h\iota_k\|\le Ce^{-|k|_\infty/20}.
\]
Indeed the bare step goes to the same weighted \(Tk\ne0\) block with the stated scalar ratio and no P component; the subsequent kick differs from identity by \(O(|\beta|)\). Insert \(P+Q\) after this first step. Its contribution back into the k diagonal at time m is at most \(C(\beta^2+q_0^{m-1})e^{-|k|_\infty/20}\). The sum over all k converges uniformly, with no fibre-dimension loss. The k=0 block equals \(x_m \mathscr R_r(W_{Jh})\). Thus the actual full conditional channel is \((e^{-\beta^2G}D)^m\mathscr R_r(W_{Jh})+O(\beta^2+m|\beta|^3+q_0^{m-1})\) in operator norm. On the bounded critical scale this is \(o(1)\). No stronger trace-norm estimate is inferred from this step.

To homogenize the product, the companion's length-\(L=\lfloor N^{3/4}\rfloor\) blocks give
\[
 \sup_{j_0}\left\|\,L^{-1}\sum_{j=j_0}^{j_0+L-1}D^{-j}G D^j-\bar G_N\,\right\|=o(1). \tag{5}
\]
Here is an arithmetic verification. **Every** native physical seed v has both split coordinates units mod p: with \(\sqrt2=17\bmod41\), its inverse is \(-12\bmod41\); the support consists of \(v=(b,0)\), \(0<|b|\le9\), or \(v=(b,\pm1)\), \(|b|\le8\). The coefficients \(b\pm v_2/\sqrt2\) therefore cannot vanish mod41. Under any date shift, the split orbit still parametrizes two unit-scaled hyperbola coordinates. For any nonzero conjugation frequency of order \(p^s\), the ordinary phase \(e([T^jv,a]/N)\) is \(e_{p^s}(A\mu^j+B/\mu^j)\) with at least one of A,B a unit. If \(s\le n/2\), the length-L interval average differs from the complete period mean by at most \(2P_s/L=o(1)\), uniformly in its start. If \(s>n/2\), F8 (3), valid on every translated start by rephasing the two parameters by powers of \(\mu\), bounds the incomplete complex mean by \(58p^{-\lfloor s/2\rfloor/2}+O(n^2\sqrt N/L)=o(1)\). The complete mean is also \(o(1)\). The zero conjugation frequency is exact in both. The expansion of each \(C_v^*C_v\) into same-side mixed Weyls and opposite-side pure adjoint Weyl phases shows that these pure potential averages converge uniformly in all total sectors. For the mixed Weyls, the translated orbit additive-energy bound gives \(\|L^{-1}\sum W_{T^jv}^*\otimes W_{T^jv}\|\le(2N/L^2+O(n/L))^{1/4}=o(1)\), on genuine N-dimensional blocks. Over a full period \(P_n\) the same estimate with L replaced by \(P_n\) gives \(o(1)\); the orbit is injective also at that inclusive-length endpoint (distinct dates \(0,\ldots,P_n-1\)). Thus their difference is \(o(1)\). This proves (5) for both degrees, by the finite sum of coefficients in (3). No simultaneous diagonalization of the four-leg matrices is required.

The interaction product for \((e^{-\beta^2G}D)^m D^{-m}\) has factors \(e^{-\beta^2D^{j}GD^{-j}}\) for \(0\le j<m\) (reverse order convention is immaterial to this block argument). With \(\|G\|\le C\), one block of L factors differs from \(I-\beta^2\sum G_j\) by \(O((\beta^2 L)^2)\): for instance expand the product absolutely and bound the series beyond order one by \(\tfrac12(\beta^2\sum\|G_j\|)^2e^{\beta^2\sum\|G_j\|}\). The exponential of the sum has the same bound. All these blocks and exponentials are contractions. Replacing the sum by \(L\bar G_N\) costs \(o(\beta^2L)\), by the Duhamel estimate for two nonnegative generators. Telescoping the \(O(m/L)\) blocks gives \(O(m\beta^4L)+o(m\beta^2)=o(1)\); the last length <L costs \(O(\beta^2L)=o(1)\). Negative starting orbit orientation in (5) is covered by translating any interval of reversed signs. This proves (4), including the exact right closing Weyl factor at the original compatible deck.

## 3. Exact one-body spectrum and native rate

Use standard modular-half Weyl phases only for algebra (ordinary midpoint phase changes cancel in \(C_v^*C_v\)). Let
\[
 r_N(a)=c_*^{-1}\sum_v c_v\,\frac1{P_n}\sum_{j=0}^{P_n-1}
                     \Re e([T^jv,a]/N).
 \tag{6}
\]
It is real, \(r_N(0)=1\), and \(|r_N(a)|\le1\). For a label of conductor \(p^s\), the complete average equals its \(P_s\)-term mean at that conductor exactly, because \(P_s\mid P_n\). On one-body normalized Weyl \(W_a\), the identity
\(C_v^*C_v W_a=|1-e([v,a]/N)|^2 W_a\) shows
\[
  \bar G^{(1)}_N W_a
       =2c_*(1-r_N(a))W_a
       =\sigma_g^2(1-r_N(a))W_a.
\]
At \(s\ge2\) the ordinary complete coset-linear bound in the long-orbit packet gives \(|r_N(a)|\le2/P_{\lfloor s/2\rfloor}\le.4\): at least one of A,B is a unit, both must be units for a stationary unit root, at most two simple roots. Positivity of every \(c_v\) is used when averaging this bound. At \(s=1\), it reduces to an exact 1680-case weighted five-date table.

To give the arithmetic in integers, write \(g_{b,l}=(a_{b,l}+i d_{b,l})/4000\), and define \(h_v=2\cdot4000^2 c_v\). The exact native formulas are:
\[
 (a_{b,0},d_{b,0})=
 (2000\,1_{|b|=7}+100R_b-400\,1_{b=0},\ 5(R_{b+1}-R_{b-1})),
 \quad(a_{b,l},d_{b,l})=(-3(-1)^bR_b,-4l(-1)^bR_b)
\]
for \(l=\pm1\), with \(R_0=4,R_{\pm1}=2,R_{\pm6}=R_{\pm8}=-1,R_{\pm7}=-2\), zero elsewhere. Then \(h_v=a_v^2+d_v^2\), corrected by \(2(a_v a_u+d_v d_u)\) at the two upper endpoints \(Tu=v\). These yield integer \(h_v>0\), sum \(6603188\), total five-date weight \(S=33015940\). For each \(a=(a_1,a_2)\bmod41\), compute integer weights at residues \(d=\min([T^jv,a]\bmod41,-[T^jv,a]\bmod41)\), \(0\le d\le20\). Thus \(r_N(a)=S^{-1}\sum_d H_d(a)\cos(2\pi d/41)\) for labels of conductor one (with a denoting its primitive reduction).

The rational enumeration in the replay certifies: at \(a=(19,0)\), \(r\in(.8348,.8349)\); every nonzero \(a\) outside the ten-point orbit \(\{\pm T^j(19,0):0\le j<5\}\) has \(r<.786\). On that orbit equality is exact by reindexing full periods and cosine evenness. Exact residue histogram at \((19,0)\) is precisely the coefficients of \(C_0\) in §1. To obtain rigorous intervals, bound \(\cos x\) for \(0\le x\le\pi\) from above and below by alternating Taylor truncations through degrees 16 and 14, respectively; choose rational \(\pi_-,\pi_+\) separately in terms according to sign to bracket the coefficients. Their brackets can be certified by the Machin identity and alternating series as in the earlier finite replay. All weighted sums are rational since each \(H_d(a)>0\) or zero. Thus both the identity of the maximizer and the comparison to all higher conductors are certified without a rounded numerical maximization. Directed rational intervals additionally give \(.068171<\lambda_*<.068172\) for the exact rate, and the reported next-orbit upper is below .786. It follows for every tower n that \(\max_{a\ne0}r_N(a)=\rho_*\), and the one-body gap \(\lambda_*\) is **exactly** attained by the Weyls of conductor one at that orbit. This is independent of the total phase parameter \(\beta\), the deck and the time.

## 4. Sharp asymptotic lower on the *whole two-copy* Haar complement

Let \(\bar G_N^{(2)}\) be (4) at \(r=2\) and define \(\lambda_N=\min_{\|X\|_2=1,X\perp I,\mathrm{Swap}}\langle X,\bar G_N^{(2)}X\rangle\). Positivity in (3) makes the whole generator nonnegative selfadjoint, and both Haar lines are fixed zero vectors. All that matters to (1) is the smallest nonzero eigenvalue; we show
\[
                         \lambda_N\longrightarrow\lambda_*.
 \tag{7}
\]

First \(\lambda_N\le\lambda_*\) even at finite N: for the exact maximizing a from §3, \(Y=W_a\) is traceless and \(X=Y\otimes I\) is a unit traceless one-body embedding orthogonal both to I and to Swap. The latter follows from \(\operatorname{Tr}((Y\otimes I)\mathrm{Swap})=\operatorname{Tr}Y\). Each \(C_v\) and its adjoint preserve the embedding, so \(\bar G_N^{(2)} X=\lambda_* X\). This is an actual eigenvector, not a trial estimate that would require approximate eigenvector control.

For the other direction, decompose into total Weyl label sectors d. Within a sector the two orthonormal paired charts are \(W_a\otimes W_{d-a}\) and \((W_a\otimes W_{d-a})\mathrm{Swap}\), with mutual overlaps of modulus \(1/N\) proved by the two-factor swap trace (distinct total sectors are orthogonal). Each fixed v sends sector d to d+v under \(C_v\), so \(C_v^*C_v,\bar G_N\) preserve sectors. The normalized weighted generator \(c_*^{-1}\bar G_N^{(2)}\) expands on each sector into four diagonal unitary-square terms, two same-side mixed terms and four opposite-side terms. The diagonal is 4. The total same-side error in quadratic form is at most \(4\eta_N\|X\|^2\), where \(\eta_N\to0\) is the maximal complete-period mixed Weyl operator norm over native v (cf. §2). This uses N-dimensional blocks and additive energy exactly, not a whole \(N^2\) trace cost. The two pairs of opposite-side terms subtract twice the sum of two real chart potentials, each having diagonal
\[
                              r_N(a)+r_N(d-a).                \tag{8}
\]

For a growing cutoff \(S_n=\lfloor n/4\rfloor\), let \(K_n=(\mathbb Z/N)^2[p^{S_n}]\), of cardinality \(p^{2S_n}\), and \(E_d=K_n\cup(d-K_n)\). Include label zero in \(K_n\). For \(a\) off \(E_d\), (8) is at most \(2b_n\), where
\(b_n=2/P_{\lfloor (S_n+1)/2\rfloor}\to0\) by the full-period simple stationary bound. For n sufficiently large this formula is well-defined and dominates all such conductors. On \(E_d\), if \(d\ne0\) at most one label in (8) is zero, hence the maximum is at most \(B=1+\rho_*\) since all nonzero r are at most \(\rho_*<1\). If \(d=0\) and \(X\perp I,\mathrm{Swap}\), the a=0 coefficient vanishes **in both** charts, respectively by these two exact orthogonalities. Remove that one diagonal value in each chart; now the maximum on the rest is \(2\rho_*\le B\), as required. This is why the positive gap cannot hold without removing the Haar subspace. No condition on \(\sum_{a\ne0} f(a)\) in only one chart substitutes for the separate chart argument.

Let \(P_E,Q_E\) be the two exceptional-set projections. Their overlap obeys
\(\|P_EQ_E\|\le |E_d|/N\le2p^{2S_n}/N=o(1)\) by the HS norm of the restricted overlap matrix with entries of modulus \(1/N\). The norm of their sum is at most \(1+\|P_EQ_E\|\), by stacking the two projections and using the block Gram matrix. Thus each chart potential is bounded in quadratic form by \(2b_nI+(B-2b_n)P_E\) (or \(Q_E\)), with \(B-2b_n>0\) eventually. Their sum has upper
\[
 4b_n+(B-2b_n)(1+2p^{2S_n}/N)=1+\rho_*+o(1).
\]
Subtract twice this from 4 and subtract \(4\eta_N\). The resulting lower is \(2(1-\rho_*)-o(1)\) uniformly on the Haar complement of every sector. Multiplying by \(c_*=\sigma_g^2/2\) and summing orthogonally gives \(\lambda_N\ge\lambda_*-o(1)\). This proves (7); no appeal to commutation between the two chart projections or to scalar weights on the mixed operator has been made.

## 5. Profile and limitations

Both \(D^m\) and the true deck-closing \(\mathscr R_2(W_{Jh})\) are unitary and fix Haar on both sides; no commutation with \(\bar G\) is needed for the following norm identity. Since \(\bar G\) is selfadjoint nonnegative and vanishes on the invariant space, on the complementary subspace its smallest eigenvalue is \(\lambda_N\). Consequently
\[
 \|e^{-m\beta^2\bar G_N}D^m\mathscr R_2(W_{Jh})-P_H\|_{2\to2}
   =e^{-m\beta^2\lambda_N}.
\]
Combining (4) and \(\lambda_N\to\lambda_*\) gives (1) uniformly in every stated parameter; \(m\beta^2\) is bounded so no continuity issue at a large exponent. The one-body case uses the exact gap already found. At nonzero b the limiting distance does not depend on h, unlike the earlier coherent-amplitude *lower* which used the resonant h=0 clock only. The exact phase of that coherent amplitude remains the separate TRACE1609 law; it is not recoverable from a balanced operator norm. At b=0 distance tends to 1 (and is exactly 1 for \(\beta=0\)).

This establishes the actual critical norm profile for weak dimensionless coupling. It neither implies a pointwise pinned trace law nor says the full effective superoperator trace is approximated with small **unnormalized** error, because \(\|E\|_{2\to2}=o(1)\) in (4) may incur dimension \(N^4\) in the trace. In particular the strong logarithmic obstruction and separate strong sufficient estimates of the prior packet retain their different scope. All compatible deck chart returns continue to use a *single* common orbit for both copies.
