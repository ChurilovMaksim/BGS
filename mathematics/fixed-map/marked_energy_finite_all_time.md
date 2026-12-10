# A finite all-time pair-mark error bound for the original unitary

**Claim ID:** `BGS-TRACE-372`

**10 December 2026.** A bound on the actual coherent marked energy, including any Heisenberg-time window. This estimates its distance from the *actual* central energy; it does not approximate that unknown central energy by CUE. It is not a fixed-coupling asymptotic pair law.

Use the original [December 9 compatible primitive marks and common phase](physical_full_pair_equivalence_two_primitive_marks_20261209.md), for odd \(N\ge3\), real \(\tau\), and integer \(m\ge1\). Let \(Y_m\) be the arithmetic mean of the two opposite marked traces *before* taking the square. With \(j=1\) and the phase \(\eta_m\) of that note,
\[
 |\eta_m Y_m-\operatorname{Tr}U^m|\le e_N:=
 \frac{C_1^2 N\tau^2+C_2 |\tau|}{4},\quad
 C_1=2\pi\,(7491/1000),\quad C_2=(2\pi)^2(51871/1000).             \tag{1}
\]
The same bound for opposite fixed integer marks of charge \(j\) is \(j^2e_N\), with the corresponding common \(j^2\) phase. The trace words and the estimate are still valid if geometrical samples coincide in small dimensions. They need not all be distinct noncentral data then.

For any finite nonnegative time weights with \(\sum_m b_m\le BN\), put
\(\mathcal E_Y=N^{-2}\sum_m b_m |Y_m|^2\) and define \(\mathcal E_U\) using the bare central traces. Then
\[
 |\sqrt{\mathcal E_Y}-\sqrt{\mathcal E_U}|\le \sqrt B\,e_N/\sqrt N. \tag{2}
\]
For \(\tau=10^{-80}\) and every odd \(3\le N\le10^{308}\), this is less than \(0.00056\sqrt B\). There is **no time cutoff**: for instance \(b_m=1\) on \(N<m\le2N\) gives \(B=1\). The unnormalized-by-\(\mu\) energies are meant. For the December 9 convention replace \(\sqrt{\mathcal E_Y}\) and \(\sqrt{\mathcal E_U}\) on the left by their values divided by \(\mu\), and divide the same bound on the right by \(\mu>0\). If comparing \(\sqrt{\mathcal E_Y}/\mu\) directly to \(\sqrt{\mathcal E_U}\), add the term \((1/\mu-1)\sqrt{\mathcal E_U}\). Since \(\sqrt{\mathcal E_U}\le\sqrt{BN}\) and the [physical normalization](primitive_edge_normalization.md) gives \(1-\mu<106\tau^2\) at literal coupling, the *direct normalized* estimate in that same dimension range is
\[
 \left|\sqrt{\mathcal E_Y}/\mu-\sqrt{\mathcal E_U}\right|
 \le\frac{\sqrt B}{\mu}\left[(C_1^2/4+106)\tau^2\sqrt N
     +C_2|\tau|/(4\sqrt N)\right]<0.00067\sqrt B .                \tag{3a}
\]
 Despite its size, the certified dimension range at literal coupling is finite; (2) is not small as \(N\to\infty\) with \(\tau\ne0\) fixed.

## Exact translated product and second difference

Write \(\lambda=3+2\sqrt2\), \(u=(1/2,-1/(2\sqrt2))\), \(s=-\lambda^{-1}(1/2,1/(2\sqrt2))\) and
\[
 d_\ell=[\lambda^{-\ell}u+\lambda^{-(m-1-\ell)}s]/(1-\lambda^{-m}),
 \qquad \sum_{\ell=0}^{m-1}\|d_\ell\|_\infty\le
 \frac{\|u\|_\infty+\|s\|_\infty}{1-\lambda^{-1}}=1/\sqrt2 .       \tag{3}
\]
Terms for this inequality are on the lifted plane; cancellations do not have to survive modulo a small fibre. The exact centered-word identity gives \(\eta_m Y_m=\tfrac12\operatorname{Tr}(P(1)+P(-1))\), \(\operatorname{Tr}U^m=\operatorname{Tr}P(0)\), with
\[
 P(t)=\prod_{\ell=0}^{m-1} U_\ell(t),\quad
 U_\ell(t)=\exp\{iN\tau\operatorname{Op}_N g(\cdot+t d_\ell/N)\}M_0
\]
in increasing \(\ell\). These operators are unitary for every real \(t\). Let \(A_\ell(t)=N\tau\operatorname{Op}_N g(\cdot+t d_\ell/N)\). Direct differentiations of the physical finite Weyl series give
\[
 \|A'_\ell(t)\|\le C_1|\tau|\|d_\ell\|_\infty,\qquad
 \|A''_\ell(t)\|\le C_2|\tau|\|d_\ell\|_\infty^2/N .
\]
Here \(C_r=(2\pi)^r\sum_{k,l}(|\Re c_{kl}|+|\Im c_{kl}|)(|k|+|l|)^r\);
expansion of the actual midpoint symbol gives the two displayed rational sums. No commuting-generator derivative is assumed: unitary Duhamel gives \(\|U_\ell'\|\le\|A_\ell'\|\) and \(\|U_\ell''\|\le\|A_\ell''\|+\|A_\ell'\|^2\), the two ordered integrations having total simplex volume one. Differentiate the product twice and use unitarity at real \(t\):
\[
 \sup_t\|P''(t)\|\le C_1^2\tau^2(\sum\|d_\ell\|_\infty)^2+
         C_2|\tau|N^{-1}\sum\|d_\ell\|_\infty^2 .
\]
The centered second difference divided by two is bounded by one half of this supremum (integrate the triangular Taylor kernel). Now (3), \(|\operatorname{Tr}A|\le N\|A\|\), and rescaling \(t\mapsto jt\) prove (1). Equation (2) is the triangle inequality for the weighted Euclidean norm; the phases \(\eta_m\) each have modulus one. In particular a finite nonzero central band-energy deficit certified by other means cannot be discarded simply by appealing to the extremely small, but fixed, mark.

## Evaluation: the full signed marked post-Heisenberg window changes sign on three neighboring dimensions

Use the original positive mask \(w(t)=|\widehat b_*(t)|^2\), \(W=\int_1^2 w(t)dt>0\), and define the normalized coherent marked score on the entire strict open window by
\[
 Q_Y^{\rm norm}(N)/W=N^{-2}\sum_{N<m<2N}(w(m/N)/W)
                         \left(|Y_m|^2/\mu^2-N\right).
\]
Subtract the **same** discrete background \(N\), not \(N/\mu^2\). The [existing sibling certificate](heis_physical_sibling_109_20261203.md) and its [middle-dimension input](heis_physical_first_four_ternary_layers_109_20261203.md) give the corresponding bounds for the unmarked \(Q_U\). The bounds imply the following actual, finite signed result at \(\tau=10^{-80}\):
\[
 Q_Y^{\rm norm}(3^{109}-2)/W>1205.74,\qquad
 Q_Y^{\rm norm}(3^{109})/W<-0.02455,\qquad
 Q_Y^{\rm norm}(3^{109}+2)/W>2.6239.                                 \tag{4}
\]
Indeed the descending-mask right sum is bounded by the integral, so here \(\sum b_m\le N\). Since \(|Y_m|,|\operatorname{Tr}U^m|\le N\), (1) gives
\[
 |Q_Y^{\rm norm}(N)-Q_U(N)|/W\le 2e_N+N(\mu^{-2}-1)<1.1\cdot10^{-77}
 \quad(N=3^{109}-2,3^{109},3^{109}+2).
\]
The second inequality uses \(1-\mu<106\tau^2\) and \(N<10^{53}\). The companion replay executes the original exact certificates, checks their **rational** margins before and after paying this cost, and does not compute a matrix of dimension \(3^{109}\). Approximate displays of the original lower/upper/lower margins are 1205.744560775, −0.024556638, and 2.6239390417. This is a true positive/negative oscillation of signed, normalized energy for the *physical noncentral marks*, not a conclusion for infinitely many dimensions or a conditional assertion that their energy has been compared with the limiting target.

For the different question of quantum endpoint norm truncation error, see the [sharp individual early-end budget](primitive_edge_operator_tail_lower.md).
