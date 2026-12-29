# Sharp cooling for permutation-matched W6 moments, and unconditional negative saturation of the unmatched sector at linear order

Use the actual fixed deterministic W6 coefficients \(\beta(X)=\beta_{N,m}(\mathfrak h X)\) for every odd \(N\) and \(N<m<2N\). The bare roots are \(G_m=\ker(L^m-I)\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2,\ H=\log\lambda\). Write \(b_X=|\beta(X)|\), \(D_m=\sum_X b_X^2\), and \([X]\) for its genuine geometric orbit, with least period \(d(X)\). By the actual trace formula the unmarked balanced \(2r\)-shore sum is
\[
 T_{m,r}=\left|\sum_X\beta(X)\right|^{2r}
        =|\operatorname{Tr}U_N^m|^{2r}\le N^{2r}.
\]
An overall sector phase cancels here. At this band \(D_m=1+O(e^{-c m})\) by TRACE1249, \(b_X\le C5^{-m/2}\) uniformly including proper repeats by TRACE1227 (3)–(4) and \(\Lambda_\gamma\ge5^{d(\gamma)}\). All orbit rotations have the same complex \(\beta\). The exact hard \(r\)-match requires precisely that the multiset of the \(r\) positive geometric orbit labels equal the multiset of the \(r\) negative ones, with multiplicity but *counted only once*. Write \(M_{m,r}\) for its actual signed subtotal (also its absolute subtotal), and \(A_m=M_{m,1}\).

**Theorem.** Uniformly along any integer sequences \(r=r_{N,m}\ge1\) with \(\log r=o(m)\),
\[
 A_m=m(1+O(e^{-c' m})),\qquad M_{m,r}=(1+o(1))r! A_m^r
                                      =(1+o(1))r! m^r.                 \tag{1}
\]
For every fixed \(\delta>0\), if also \(r\ge(e+\delta)N^2/m\), the complete, unrestricted **unmatched** signed sector satisfies
\[
 \sum_{\mathrm{unmatched}}\prod_{i=1}^r\beta(X_i)\overline{\beta(Y_i)}
          =-(1+o(1))r!m^r.                                             \tag{2}
\]
Thus a true native large-order moment has complete negative interference of the size of its entire positive Wick contribution, already at linear order in the physical dimension. The coefficient \(e\) is the Stirling comparison with the dimension cap, not claimed to be a necessary onset of signed cancellation. This says nothing by descent about the second moment or its open canonical interaction.

There is also a sharp and explicit *positive measurement* of that hard matched sector, permitting all bounded individual-root tests. Use the fixed physical sensor \(V\) and homoclinic activation energy \(\Delta>0\) of 72296cfe2e2250f121ecce1785c3ffd3446923efa96690e53c9dd07f718ce614 (AH). It suffices to take the symmetric analytic full-projection example there; the positive comparisons below in fact only need its nonnegative Hölder hypotheses, not symmetry. For \(X,Y\in G_m\) set
\[
 W_s(X,Y)=\exp[-K E_m(X,L^sY-X)],\quad
 U(X,Y)=1-\prod_{s=0}^{m-1}(1-W_s(X,Y)),
\]
using the actual conjugacy in \(E_m\), as in AH. Put \(\mathcal M\) for the hard multiset predicate and introduce a once-counted *union over genuine matchings*,
\[
 U_r(\mathbf X,\mathbf Y)=1-\prod_{\sigma\in S_r}
           \left(1-\prod_{i=1}^r U(X_i,Y_{\sigma(i)})\right),\qquad
 E_{m,r}=\sum_{\mathbf X,\mathbf Y}\prod_i b_{X_i}b_{Y_i}
                  |U_r(\mathbf X,\mathbf Y)-\mathbf1_{\mathcal M}|.
\]
No counting of permutation witnesses or of multiple alignments on an imprimitive orbit enters this positive replacement. Evaluation cost is not claimed polynomial in \(r\). For every fixed \(0<\delta<1/\Delta\), with the upper statement valid for all \(\delta>0\),
\[
 \begin{array}{ll}
 K\ge(\Delta^{-1}+\delta)\log(mr) &\Longrightarrow
                   E_{m,r}/(r!m^r)\longrightarrow0,\\
 0\le K\le(\Delta^{-1}-\delta)\log(mr)&\Longrightarrow
                   E_{m,r}/(r!m^r)\longrightarrow+\infty .
 \end{array}                                                          \tag{3}
\]
The sharp leading scale is \(\log(mr)\), not just \(\log m\) at growing order. In the first range the full \(U_r\)-marked signed subtotal equals (1) to relative \(o(1)\), and multiplication of its comparison with the hard predicate by *any* individual tuple test of modulus at most one costs at most \(E_{m,r}\). Under (2) also the actual complementary \(1-U_r\) signed subtotal is \(-(1+o(1))r!m^r\). We do not claim a critical window prefactor or identify small signed error from large positive error in the opposite range.

## 1. Exact hard multiset weights and the dimension cap

Let \(\gamma\) run over distinct geometric orbits in \(G_m\), \(d_\gamma\mid m\), and put \(a_\gamma=d_\gamma^2 b_\gamma^2\), \(A_m=\sum_\gamma a_\gamma=\sum_X d(X)b_X^2\). The number of roots with \(d<m\) is \(O(m\lambda^{m/2})\) by summing the true determinants \(|G_d|\) over proper divisors. Hence \(0\le mD_m-A_m\le C m^2\lambda^{m/2}5^{-m}\). In particular \(p_*=\max_\gamma a_\gamma/A_m\le C m5^{-m}\). On the hard matched set the phases cancel term by term since every geometric label has equal positive and negative multiplicity. For the finite law \(p_\gamma=a_\gamma/A_m\), let \(n_\gamma\) be the occupancies of \(r\) independent draws; these draws are merely a combinatorial description of the deterministic sum. Precisely
\[
 M_{m,r}=\sum_{\sum n_\gamma=r}
       \left({r!\over\prod_\gamma n_\gamma!}\right)^2
                  \prod_\gamma a_\gamma^{n_\gamma}
       =r!A_m^r\,\mathbb E\big[(\prod_\gamma n_\gamma!)^{-1}\big].
\]
The expectation lies between \(1-\binom r2p_*\) and 1 by the elementary two-draw collision union bound. Under \(\log r=o(m)\) this gives (1), including replacement of \(A_m^r\) by \(m^r\). No fixed-order error is extrapolated without tracking its dependence on \(r\). Finally \(r!\ge(r/e)^r\); for \(r\ge(e+\delta)N^2/m\), \(N^{2r}/(r!m^r)\le[e/(e+\delta)]^r\to0\). Subtracting the *complete* hard subtotal from \(T_{m,r}\) proves (2). Both \(M_{m,r}\) and \(T_{m,r}\) are real by construction. The corrected fixed-order primitive Wick theorem TRACE1134 uses a different corrected outer-band expansion; it is not the literal growing-order statement here. Existing exact primitive matched-sector results and the ordinary pairing combinatorics are predecessors, not new randomness or a proof of (2) at low order.

## 2. Simultaneous alignment escape in absolute mass

Write \(Z_m(K)=\sum_{X,Y}b_Xb_Y W_0(X,Y)\) and \(E_{m,1}=\sum b_Xb_Y(U-\mathbf1_{[X]=[Y]})\). There are fixed \(K_0,c,C>0\) with, uniformly over all \(K\ge K_0\),
\[
 \sum_{X,Y}b_Xb_Y W_s(X,Y)W_t(X,Y)\le Ce^{-c m}
                         \quad(0\le s<t<m),                            \tag{4}
\]
\[
 E_{m,1}=m[Z_m(K)-D_m]+O(m^2e^{-c' m}).                              \tag{5}
\]
For (4), a displacement \(v\in G_m\) specifies one centered periodic carry word, injectively, in the fixed finite alphabet of AH §1. If at most \(\eta m\) carries are nonzero, its possible values form a set of size at most \(\sum_{j\le\eta m}\binom mj M^j\le e^{h_\eta m}\) eventually, \(h_\eta\to0\). All other values have \(E_m(X,v)\ge v_0\eta m\) uniformly in physical base, by the true nonzero-carry witness. If either of \(v_s=L^sY-X\), \(v_t=L^tY-X\) is of this latter type, the raw positive mass bounded by \(|G_m|^2(\max b)^2\) costs \(O(e^{2Hm})\) and the mask gains \(e^{-K v_0\eta m}\). Choose first small fixed \(\eta\), then large fixed \(K_0\).

If both displacements have few carries, choose \(v_s,v_t\) from at most \(e^{2h_\eta m}\) pairs. The equation \(L^s(L^{t-s}-I)Y=v_t-v_s\) has at most \(|G_{\gcd(m,t-s)}|\le C\lambda^{m/2}\) solutions on \(G_m\), since a periodic point fixed by both powers is fixed by their greatest common divisor (use Bézout and invertibility on the torus). Then \(X=L^sY-v_s\) is fixed. Their total positive mass is \(\le C\exp[(2h_\eta+H/2-\log 5)m]\), exponentially small for \(\eta\) as chosen. This includes coincident exact alignments on short roots. The proof does not suppose a quadratic number of alignment overlaps is individually zero. It uses only nonnegativity of the masks, one genuine dimension-two orbit count, and \(\log5>H/2\).

Pointwise \(0\le\sum_s W_s-U\le\sum_{s<t}W_sW_t\) by the two Bonferroni inequalities for numbers in \([0,1]\). Each one-offset mass is exactly \(Z_m(K)\) by cyclic invariance. Also \(U=1\) on the geometric predicate. Subtract \(A_m\) and use (4) and \(mD_m-A_m=O(m^2 e^{-c m})\) to obtain (5). In particular, even above the cooling threshold the very small per-alignment leakage can be recovered in the all-offset Boolean weight up to an independent exponentially small absolute error; an upper union bound by itself is insufficient in the ensuing growing-order lower estimate.

## 3. Exact visible mismatches and both sides of the growing-order threshold

In the formulas below write \(e_1=E_{m,1}\), \(h(X,Y)=\mathbf1_{[X]=[Y]}\). For every \(r\ge1\) the following is a pointwise-positive argument at the level of deterministic tuples, without an assumption about phase independence:
\[
 r\,r! A_m^{r-1} e_1\left[1-\left(\binom{r-1}2+2(r-1)\right)p_*\right]
 \ \le E_{m,r}\ \le\
         r!\left[(A_m+e_1)^r-A_m^r\right].                           \tag{6}
\]
For the upper, \(U_r=1\) on every hard matched tuple; off it every hard matching product is zero and \(U_r\le\sum_\sigma\prod_i U(X_i,Y_{\sigma(i)})\). One may replace each summand in this last bound by \(\prod U-\prod h\) **off** the hard set, then sum this nonnegative difference on the whole space. The pairs in any *fixed* permutation have independent indices in that unrestricted sum, giving the upper in (6). In particular no unjustified factor \(r!\) multiplies the normalized relative bound.

For the lower, choose a missing positive index, a missing negative index and a bijection of the other \(r-1\) positive/negative indices. On those \(r-1\) pairs choose true matched geometric labels, all distinct and avoiding both full labels of the two missing roots. Choose the missing roots with different geometric labels. This tuple has \(r-1\) visibly paired labels and two unmatched labels, so it admits a **unique** such partial description. The \(r^2(r-1)!=r\,r!\) discrete descriptions are disjoint, including \(r=1\) by the empty product. The complete permutation pairing the two missing indices gives a soft weight \(U_r\ge U(X_*,Y_*)\), whereas the hard predicate is zero. At fixed missing roots the matched mass of the \(r-1\) other pairs is at least \(A_m^{r-1}\) times the probability their independent labels are distinct and avoid both distinguished ones. Their failure probability is at most \([\binom{r-1}2+2(r-1)]p_*\), uniformly over those two roots. Summing the outside weight of the two missing roots gives exactly \(e_1\), proving (6).

Consequently when \(\log r=o(m)\), the normalized \(E_{m,r}\) vanishes if and only if \(r e_1/A_m\to0\), and diverges when \(r e_1/A_m\to\infty\). For \(K\) above the scale in (3), choose AH's fixed \(\epsilon>0\) small so \((\Delta-\epsilon)(1/\Delta+\delta)>1\). Then \(mr e^{-K(\Delta-\epsilon)}\to0\); the upper (2) in AH gives \(r(Z_m-D_m)/D_m\to0\). Equation (5) transfers this, since \(rm e^{-c'm}\to0\). Conversely choose \((\Delta+\epsilon)(1/\Delta-\delta)<1\). For \(K_0\le K\le(1/\Delta-\delta)\log(mr)\), the lower (2) in AH and \((1+x)^{b m}\ge1+b m x\) for \(b m\ge1\) show \(r(Z_m-D_m)/D_m\ge c r m e^{-K(\Delta+\epsilon)}\to\infty\). Again (5) transfers this, including when the one-offset excess by itself tends to zero at growing \(r\). For still smaller bounded or vanishing \(K\), direct monotonicity of the positive Boolean error (it is zero on the fixed hard set) extends the lower. Combining with (6) proves (3). No critical prefactor, signed lower bound from unsigned leakage, equality of unrelated clocks, uniform fixed-order Heisenberg sine law, or inference from a compatible ensemble is used here.
