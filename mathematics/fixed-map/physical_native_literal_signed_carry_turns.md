# Signed half-lattice returns, a two-turn chirp, and a residue-sensitive clock filter

**BGS-TRACE-643**. Independently reviewed analytic source.

12 December 2026. **Finite theorem, for independent audit.** As in physical_native_literal_raw_clock_bands, physical_native_finite_floquet_clock_transition and physical_native_finite_floquet_overlap_transport, use the unmodified, pinned, zero-twist operator \(U=e^{itA}M,\ t=N\cdot10^{-80}\), and the canonical test \(b_*\) of physical_native_literal_canonical_pair_discrepancy. No change of classical parameters, no auxiliary ensemble. In this note R is odd, \(P=\left(\begin{smallmatrix}1&2\\1&1\end{smallmatrix}\right),\ S=P^2\), and \((1+\sqrt2)^R=h_R+v_R\sqrt2,\ N=h_R\). The two dimensions are
\[
 \begin{array}{c|l}
 207&8580979595478143954656616202175343242743343779428011232600606964941898988567007\\
 209&50013614231178403976379674550980327111580402874222196929138047356118934742162401 .
 \end{array}
\]
In particular \(t>.5\) in the second case. Put \(p_j=\operatorname{Tr}(U^j)/N,\ M^R=\rho I\). The following table gives **complex discs** for the actual traces, not just absolute upper bounds. The centre coordinates displayed here are rounded; the radii include that rounding.
\[
\begin{array}{c|r|r|r|l}
 R&r&\Re z&\Im z& |\bar\rho^r p_{rR}-z|\\\hline
207&1&.73005258&.00021429&<.000036\\
207&2&.28367516&.00066765&<.0089\\
209&1&.0000180014&.0000010849&<.00000044 .
\end{array}
\tag{C1}
\]
In particular
\[
 \begin{array}{c|l}
 207&.7300<|p_{207}|<.7301,\quad .2747<|p_{414}|<.2926,\\
 209&1.75\cdot10^{-5}<|p_{209}|<1.85\cdot10^{-5}.
 \end{array}
\tag{C2}
\]
Both first returns have strictly positive imaginary part after removal of the bare scalar. The earlier finite spherical transfer (pell_u207_spherical_certificate_20261129) gave \(|p_{414}|<.689061\). In particular the two adjacent **odd** first returns display a fall in normalized magnitude by a factor exceeding 39,000 between these two dimensions; no monotonicity or asymptotic law is asserted.

For the complete Heisenberg band and the full weighted pair test define
\[
 E_R=\frac RN\sum_{N<j\le2N}|p_j|^2,\qquad
 D_R=\frac{R}{NJ_0}\Delta_{2,N}(b_*),\qquad
 J_0=\int_0^2 w(x)\,dx,\quad w=|\widehat b_*|^2 .
\]
Then
\[
 \boxed{\ \max(E_{207},D_{207})<.543,\quad
          \Delta_{2,h_{207}}(b_*)>.043,\qquad
          \max(E_{209},D_{209})<.528.\ }
\tag{C3}
\]
The upper estimates are on the **R/N resonance scale** for sums of squared normalized traces, which is much coarser than the CUE scale. The proof uses (C1) only at short clocks and positivity to pass to complete bands; no long propagation of an approximate phase is used.

## 1. A finite polynomial with a Wiener-norm remainder

Use the raw plus-shift Weyl convention, \(T(a)T(b)=e_N(\overline2\det(a,b))T(a+b),\ MT(a)M^{-1}=T(Sa)\), \(e_N(v)=\exp(2\pi i v/N)\). Use the 32 actual raw coefficients \(a_u\) of A (odd-sector (2.1)–(2.4),(10.1); generated in the guard as Gaussian integers over 4000). They are supported on \(|u_1|\le1,|u_2|\le9\), with \(\sum |a_u|\le593/500<6/5\). The plane-midpoint coefficients are \(g_u=(-1)^{u_1u_2}a_u\). Let \(c_u\) be the ordinary Fourier coefficients of
\(\sum_{j=0}^K(itg)^j/j!\), converted back to raw by the **same** sign, discarding coefficients of modulus strictly below \(1/L\). Use
\[
 (K,L)=(6,10^{10})\quad(R=207),\qquad
 (K,L)=(10,10^{12})\quad(R=209).
\]
With \(C=\sum c_uT(u)\) the label \(\ell^1\) norm of \(e^{itA}-C\) is at most
\[
 \varepsilon=\text{outward discarded mass}
        +10^{-70}+2(6t/5)^{K+1}/(K+1)!.
\tag{C4}
\]
Indeed the signed plane basis has exact product phase \(\exp(i\pi\det(a,b)/N)\), by cancellation of parity. For degree at most ten the total omitted phase differs from 1 by at most \(\pi\cdot18\cdot45/N\); absolute monomial weights sum to \(<3\), and the remaining exponential tail satisfies (C4) since \(6t/5<.61\). Projection to labels modulo N does not increase absolute sums. In particular each normalized trace through j steps differs from its polynomial replacement by at most \((1+\varepsilon)^j-1\), by telescoping with the exact unitary. The guard also verifies a majorant
\[
 e^{itA}:\quad \ell^1\le L_*=
 \begin{cases}1.1&R=207,\\1.584&R=209,\end{cases}
\tag{C5}
\]
in an explicit sense: each kept coefficient receives the positive majorant \(m_u=(1+\lfloor10^{15}|c_u|\rfloor)/10^{15}\), with additional mass at most \(\varepsilon\) for the residual labels. No cancellation is required for this majorant.

## 2. Exact finite carry reduction

The identity \(P^{2R}-I=2N P^R\) for odd R follows from trace \(2h_R\) and determinant \(-1\) for \(P^R\). In particular \(M^R=\rho I\) by exact covariance and irreducibility. Write a polynomial term of the first return as labels \(u_j\) in time order \(0\le j<R\); for the second return use two blocks \(u_j,v_j\) and put \(w_j=u_j+v_j\). For the first return put \(w_j=u_j\). A term has nonzero normalized trace precisely if
\[
 \sum_{j=0}^{R-1} S^j w_j=0\bmod N.
\]
This is equivalent to a **unique cyclic path in the doubled integer lattice**
\[
                  z_j-S z_{j+1}=2 w_j,\quad z_R=z_0 .
 \tag{C6}
\]
Indeed \(z_0=2(I-S^R)^{-1}\sum S^j w_j\) is integral precisely under this condition, since \(P^R\) is unimodular; forward recovery uses the integral inverse of S. When all \(w_j=0\), all carries vanish. For a single turn the long Weyl phases even telescope locally: write \(Z_j=\overline2 z_j\bmod N\). The product \(T(Z_j)M T(-Z_{j+1})\) equals \(T(w_j)M\) times \(e_N(-\overline2\det(Z_j,S Z_{j+1}))\), and the former factors telescope in the ordered product to \(\rho I\). The estimates below need only absolute values away from the all-zero path.

Let \(b_w=m_w\) for one turn and \(b_w=\sum_u m_u m_{w-u}\) for two. Thus the omitted contributions of any prescribed nonzero carry path are bounded by \(\prod b_{w_j}\). Here \(b_0>0\); normalize all edges by \(b_0\). For \(\lambda=3+2\sqrt2\) and \(Y=2\max_{w:b_w>0}(|w_1|+(10/7)|w_2|)\), all cyclic paths obey
\[
 |z_{j,1}+\sqrt2 z_{j,2}|\le Y/(\lambda-1)<5Y/24,
 \qquad
 |z_{j,1}-\sqrt2 z_{j,2}|\le Y/(1-1/\lambda)<29Y/24
\]
by the scalar recurrences and the maximum principle. The replay includes all integer states in an outward enlargement of these bounds; both coordinates are below 1000 in modulus. Replacing \(\sqrt2\) by 1.414 and adding 1 to both right sides suffices.

Use the normalized edge from \(z\) to \(S^{-1}(z-2w)\), rounded **up** to a multiple of \(10^{-15}\). At zero its loop equals 1. Let H be the row from zero to nonzero, C' the column back to zero, and T' the nonzero-to-nonzero matrix. Put
\[
 a=\sum_{j\ge0} H(T')^j C',\qquad b=\mathrm{Tr}((T')^R).
\]
The omitted terms with some nonzero carry have total modulus at most
\[
                     b_0^R\{(1+a)^R-1+b\}.
 \tag{C7}
\]
Indeed for paths visiting zero choose the nonempty subset of the R labelled dates starting excursions, and then their lengths and interiors. Relaxing all length and disjointness requirements yields a factor \(a\) for each start. Paths never visiting zero give b. The count is cyclic with fixed labels, without an extra choice of origin.

For explicit finite bounds use \(q_i=\|(T')^i\|_\infty,\ 0\le i\le10\) in the row-sum norm, with \(q_{10}<1/8\). Then \(b\le(\#\mathrm{states})q_{10}^{20}\max_{i<10}q_i\) here, and the tail of a starting at \(j=20\) is at most
\[
 \|H\|_1\,\|(T')^{20}C'\|_\infty
        \bigg(\sum_{i<10}q_i\bigg)/(1-q_{10}).
\]
All iterates on nonnegative vectors are rounded upwards on the \(10^{-15}\) grid. The three guard runs (207 first, 207 second, 209 first) use 3973, 15481, 12273 states respectively and 4,687,965 directed edges in total including the three zero loops.

## 3. The signed all-zero path and the two-turn chirp

After removing \(\rho\), the all-zero first return is just \(c_0^R\). For two turns after removing \(\rho^2\), the condition is \(v_j=-u_j\) at **every** j. Put \(W_j=S^j u_j\) and \(d_u=c_u c_{-u}\). The exact folded sum is
\[
 \sum_{\mathbf u}\prod_j d_{u_j}\
        e_N\left(\sum_{i<j}\det(W_i,W_j)\right).
 \tag{C8}
\]
In fact each within-block determinant occurs twice, cancelling the modular half, and the cross-block determinant sum is \(\det(\sum W_i,-\sum W_j)=0\). One must not replace \(d_u\) by \(|c_u|^2\) or discard the chirp without a bound.

With \(s_u=m_um_{-u},\ s=\sum s_u\), the difference between (C8) and \((\sum d_u)^R\) has modulus at most
\[
 s^{R-2}\sum_{j=1}^{R-1}(R-j)\sum_{u,v\ne0}
 s_u s_v\,\min\left(2,\frac{44}{7N}\mathrm{dist}(\det(u,S^jv),N\mathbb Z)\right).
 \tag{C9}
\]
Telescope the unit-modulus factors, and use determinant invariance and \(2\pi<44/7\). The replay computes this upper bound with only the 25 largest nonzero \(s_u\) individually, charging 2 to the remaining pairs. The result at 207 is \(<.00845\).

Combining (C4), (C7), (C9) gives the following details, with zeros for unused chirps:
\[
 \begin{array}{c|r|l|l|l}
 R&r&\text{nonzero paths below}&\text{replacement below}&
 \text{total radius below, about the unrounded centre}\\\hline
207&1&.00003460&.00000067&.00003527\\
207&2&.000440&.00000134&.008867\\
209&1&3.807\cdot10^{-7}&4.801\cdot10^{-8}&4.287\cdot10^{-7}.
\end{array}
\]
The guard powers the exact Gaussian rational centres and checks (C1) and (C2) directly with outward errors. These are signed trace estimates for the unmodified operator, without needing an isolated cluster decomposition.

## 4. A short positive clock filter

For independent uniform eigenangles of U (including multiplicities), let \(d\) be their circular distance in radians. As in physical_native_finite_floquet_overlap_transport §3, both \(E_R,D_R\) are bounded by \(R\mathbb E\min(1,10/(Nd))\), using geometric sums, \(w\) nonincreasing, \(\pi w(0)/J_0<10\), and discarding the negative CUE term. For any finite set of distinct nonnegative clocks \(A_*\subset[0,620]\),
\[
 \max(E_R,D_R)\le
 \frac R{|A_*|^2}\sum_{a,b\in A_*}|p_{a-b}|^2+10^{-31}.
 \tag{C10}
\]
Indeed \(|\,|A_*|^{-1}\sum_{a\in A_*}e^{iad}|^2\) is nonnegative everywhere and at least \(1-620^2/(2N)\) for \(d\le N^{-1/2}\). Elsewhere the desired majorand needs only an additional \(10/\sqrt N\). Its expectation expands exactly as stated. This is a **one-sided** finite-scale comparison.

For \(S^j=\left(\begin{smallmatrix}a_j&2b_j\\b_j&a_j\end{smallmatrix}\right)\) put \(g_j=\gcd(N,a_j-1,b_j)\). Then
\[
 |\operatorname{tr}(T(u)M^j)|\le(g_j/N)\,1_{\{u=0\bmod g_j\}} .
 \tag{C11}
\]
The modulus bound follows as in physical_native_literal_raw_clock_bands by tracing conjugation on Weyl labels, since the two Smith factors of \(S^j-I\) have the same odd part: for an odd prime dividing \(a_j-1\), \((a_j-1)(a_j+1)=2b_j^2\) gives twice the valuation of \(b_j\). For the support statement, \(T((N/g_j)e_i)\) commutes with \(M^j\) on each coordinate. Conjugating the twisted trace gives zero unless both components of u vanish modulo \(g_j\).

Consequently \(|p_j|\le(g_j/N)L_*^j\) away from the scalar returns. At 207 this is \(<10^{-20}\) for all \(1\le j\le620,\ 207\nmid j\). Choose
\[
 A_*=\{0,\ldots,206\}\cup\{414,\ldots,620\}.
\]
The only nonzero differences divisible by 207 are \(\pm414\). Thus (C10) is bounded by \((1+.2926^2)/2+10^{-30}<.543\). The lower bound in (C3) follows directly from the two positive clock terms and the canonical quadrature as in physical_native_finite_floquet_overlap_transport §4:
\[
 \Delta_{2,h_{207}}(b_*)>.1139(.7300^2+.2747^2)-.026>.043 .
\]

With the sharper directed upper \(\mathrm{CUE}_N<.020688\) in raw_clock_parabolic_poisson §3, the **same two clocks** in fact yield \(\Delta_{2,h_{207}}(b_*)>.0486\). This last refinement does not require the angular-transport or parabolic-density arguments there, just the finer cost of the reference term.

## 5. Suppression of the exceptional composite residues at 209

At 209 choose \(A_*=\{0,\ldots,395\}\). For each j use (C2) at 209 itself, and otherwise (C11) with the following explicit improvement for \(300\le j\le395\). The only nonunit \(g_j\) in this range are \(8119=h_{11}\) and \(9369319=h_{19}\). Write \((g,n,q)=(8119,11,4)\) or \((9369319,19,8)\). The guard checks \(S^n=I\bmod g,\ 7\nmid g\).

Use an upper probability distribution of labels for the one-step Weyl expansion, by dividing the positive envelope of (C5) by 1.584 and padding to total 1. Thus
\[
 |p_j|\le (g/N)1.584^j\,
       \Pr\{\textstyle\sum_{i<j}S^i Y_i=0\bmod g\},
 \tag{C12}
\]
with independent labels from this envelope, since scalar Weyl phases have modulus one. This is a proof device, not a randomized dynamics. By the three explicit majorants \(m_{(0,0)},m_{(0,\pm7)}\), we can choose each label with probability \(3/4\) as \((0,7) Z\), where \(Z\) takes \(-1,0,1\) with probabilities \(1/6,2/3,1/6\); use arbitrary leftover law otherwise. Indeed the masses needed are \(1/8,1/2,1/8\), respectively.

For each of the \(2q\) residues \(i=0,\ldots,2q-1\) choose the fifteen dates \(i+kn,\ 0\le k<15\). They are distinct and lie below 300. Expose all other dates, the ternary flags at these dates, and every nonternary outcome. For each residue the unknown sum \(X_i\) of its active ternary variables lies in \([-15,15]\). Group even residues and odd residues separately. In either group the map
\[
       (X_{2i})_{i<q}\longmapsto\sum_{i<q} S^{2i}(0,7)X_{2i}\bmod g
 \tag{C13}
\]
is injective on the indicated integer box; the other group has the additional invertible factor S. Identify vectors with \(x+\sqrt2 y\) so S multiplies by \(\lambda=3+2\sqrt2\). Cancel the invertible \(7\sqrt2\bmod g\). A nonzero difference yields \(\sum_{i<q} e_i\lambda^{2i}\), \(|e_i|\le30\), nonzero by last-digit dominance since \(\lambda^2>33\). The absolute algebraic norm is bounded by
\[
       \frac{900\cdot5.83^{2q-2}}{(1-1/33)^2}<g^2,
\]
so it cannot be divisible by g in both integer coordinates.

Given the flags let \(\eta_k\) be the sum of squares of probabilities for the sum of k independent ternary variables. By (C13) each group has squared \(\ell^2\) norm exactly the product of the \(\eta_k\)'s of its components. By Cauchy–Schwarz the conditional probability in (C12) is at most the product of the square roots over **both** groups, for every required residue. Average over independent flags and use \((\mathbb E\sqrt{\eta_K})^2\le\mathbb E\eta_K\) for \(K\sim\mathrm{Binom}(15,3/4)\). The improvement factor is thus
\[
 \theta_j=(\mathbb E\eta_K)^q,\qquad
 \mathbb E\eta_K<.148
\]
by exact finite convolution. Use \(\theta_j=1\) at the other nonreturn clocks. Substitution in
\[
 \frac{209}{396}\left[1+2\sum_{j=1}^{395}(1-j/396)|p_j|^2\right]
\]
gives an upper bound \(<.527968\), proving (C3). The accompanying replay uses only the Python standard library, unbounded integers and rational comparisons. Printed floating values are diagnostic only.
