# Level 28: Schur–Weyl rescue of the double-direct radial Ward bound

This note supplies the structural power estimates needed in the independent level-28 Ward guard. It does not import the consecutive-bin proof for the shadow; that signed terminal is separately audited in the accompanying note. All Hilbert–Schmidt norms below are unnormalized.

## 1. Weighted Schatten-four for a bare Fourier band

Fix \(p=41,N=p^{28},T=5N/p\), \(\Lambda=10^{16}\), and \(s=N10^{-80}\). In split torus coordinates a primitive native raw Weyl orbit is \((x_a,c/x_a)\), \(x_a=x_0\lambda^a\), \(a\in\mathbb Z_T\), with \(c,x_0\) units and \(\lambda\) of residue order 5. Take weights
\[
 w_a=\sum_{|j|\le\Lambda} m_j e_T(-ja).
\]
For a pair of orbit points with specified sum the sum of first split coordinates is a unit: \(x_b/x_a\equiv-1\pmod p\) is excluded by odd residue order. The second sum is then also a unit. The sum specifies the product of those two first coordinates, so the pair is a solution of a monic quadratic with fixed sum and product. For a represented pair, the number of ordered solutions is at most \(2p^{\min(v_p(x_a-x_b),14)}\): complete the square and lift two separated roots; in the deepest case both lie in the same \(p^{14}\)-ball. If \(v_p(x_a-x_b)\ge j\), then \(b\equiv a\bmod T_j\), \(T_j=5p^{j-1}\), by the exact Pell order. On any such progression, for \(j\le14\),
\[
 \sum_{b\equiv a\ (T_j)}|w_b|^2
   =T_j^{-1}\sum_b |w_b|^2
\]
by Parseval with no aliases: \(2\Lambda<p^{14}\le T/T_j\). Weighted Cauchy on each pair-sum fiber and the valuation layer expansion therefore give
\[
 \mathcal E(w)=\sum_{v_a+v_b=v_c+v_d}|w_a w_b w_c w_d|
 \le 2\left[1+\sum_{j=1}^{14}(p^j-p^{j-1})/T_j\right]
    \left(\sum_a|w_a|^2\right)^2
 =226\left(T\sum_j|m_j|^2\right)^2 .
\tag{1}
\]
Weyl trace orthogonality in the fourth Schatten moment changes this by at most the dimension factor \(N\); Weyl scalars have modulus one. Sum the raw 32 rails by the Schatten triangle inequality and their absolute coefficient sum \(a<1.151\). Thus a raw skew/Hermitian band with multiplier \(m_j\) has unnormalized \(S_4\) norm at most
\[
 C_4 \Big(\sum_j|m_j|^2\Big)^{1/2},\qquad C_4=a\,226^{1/4}s N^{1/4}\sqrt T <.165617 .
\tag{2}
\]
A seam opening in a band of width \(S\le\Lambda\ll T/3\) removes just the two off-diagonal corners between the first and last \(S\) bare level spaces. Their sum has Schatten norm no larger than the original matrix: compress to the two corner spaces and subtract its sign-conjugate, then divide by two. Thus opening costs a factor at most 2 in \(S_4\), and is contractive in \(S_2\) by block orthogonality.

## 2. Static Hamiltonian error in HS; linearized physical powers

Use the exact two dynamic gauges, retained low quadratic output, seam and midpoint and static multicut from TRACE-813/980 and the finite transport argument. We choose \(\Lambda=10^{16}\) only for the power comparison; the independent n28 angular/shadow proof can keep its own cutoff and seam because the actual \(U,M\) are the same. In the notation of that argument \(V=-iT(R+Y_{\le\Lambda})\); the quadratic correction has modal HS norm at most
\(\xi=180\sqrt N\,s^2T/\sqrt{\Lambda}<2.48\cdot10^{-9}\).
Consequently for any open sub-band of \(V\), use \(J_4=2C_4+\xi\) in (2). In an exact static step with surviving band \(F_b\) and removed band \(G_b\), the conjugation remainder integral is
\(\int_0^1 e^{-tK}([F_b,K]+t[G_b,K])e^{tK}\,dt\). Its unnormalized HS norm is at most \(\|K\|_4(2\|F_b\|_4+\|G_b\|_4)\), by Schatten Hölder. For a cutoff \(S\to C\ge1\) use \(\|K\|_4\le J_4/(\pi\sqrt{2C})\) by the square divisor sum; at \(C=0\) use \(J_4/\pi\). Iterate \(C=\lceil S/16\rceil\) until \(S=1\), then \(C=0\). The exact replay bounds the total static Hamiltonian HS error by \(2.908\) and the sum of these gauge \(S_4\) norms by \(.24\). The physical HS error from the static part over \(m\) steps is therefore \(<3|m|/T\) by unitary Duhamel and telescope, not a nuclear-to-HS square-root conversion.

The dynamic and opening/midpoint errors may still be combined in nuclear norm before taking the square root of the difference of unitaries. Choose a seam with both original opening error at most four times its mean and the squared cyclic-vs-open gauge-error sum at most four times its mean. Such a single seam exists by Markov. Indeed for each homogeneous mode \(j\) each off-seam block is deleted on \(|j|\) seams:
\[
 {\mathbb E}_{\rm seam}\sum_i\|K_i'-K_i\|_{\rm HS}^2
 \le \frac{\Gamma^2}{2\pi^2T}\sum_{j=1}^{\Lambda}j^{-1},\qquad
 \Gamma=\sqrt N\gamma .
\]
Then the sum of gauge HS differences is bounded by the square root of this estimate times four times the number of stages, giving \(<4\cdot10^{-12}\). Midpoint conjugation commutes with bare \(M^m\) and with the surviving static diagonal; when moved across the gauges it only phases each open homogeneous mode. The same phases may be attached to its cyclic proxy with the same error. Thus no extra large physical gauge is charged. The directed replay gives the actual physical dynamic-gauge return cost \(<33\), and
\[
 \sqrt{2N(e_{\rm dyn}+4 e_{\rm bridge})}<6.54\cdot10^7 ,
\]
where the factor four can conservatively also charge the uniform midpoint term. Total static-gauge HS size is \(<3.361\cdot10^9\) before turning \(Z\) back in a power; the usual power comparison gives \(A_m=\|U^m-M^m\|_2\le7\cdot10^9+6\cdot10^9|m|/T\) for all integers \(m\).

In the sharper form, set \(u=m/T\), \(t=|u|\). Linearize the product of static gauge exponentials and the surviving onsite generator in the physical comparison. For skew \(B_i\),
\[
 \left\|\prod_i e^{B_i}-1-\sum_i B_i\right\|_2
 \le\tfrac12\left(\sum_i\|B_i\|_4\right)^2
\]
by integral remainder and telescoping; noncommutativity is harmless. Here the generator sum is at most \(2\cdot.24+.17 t\). Move the left product through \(M^m\), replace the open linear gauge sum by its cyclic proxy, and drop the \(Y\) correction from the linear term in HS. The correction contributes at most \(\xi(t+2/\pi)\) since the static bands are disjoint. The result is a decomposition in the ORIGINAL physical coordinates
\[
 U^m-M^m=M^m V_{\rm lin}(m)+R_m,\qquad
 \|R_m\|_2 < 3.3\cdot10^7(1+t)+40(1+t)^2 .
\tag{3}
\]
Indeed the other bound is \(6.54\cdot10^7\sqrt t+33+3t+
\tfrac12(.48+.17t)^2+2\cdot4\cdot10^{-12}+\xi(t+2/\pi)\), and \(\sqrt t\le(1+t)/2\). The linear term is a raw band with \(m_0=iu\), and nonzero multipliers of modulus at most \(2/(2\pi |j|)\) (left minus right static gauges). In particular \(\sum |m_j|^2\le t^2+4/\pi^2<(1+t)^2\). The comparison did not align spectral eigenvectors. Multiplying both actual and bare powers on the left by \(M^b\) preserves the same \(V_{\rm lin}\) and residual bound. If a right \(M^b\) is also inserted, it only phases the linear coefficients and multiplies the residual by a unitary.

## 3. Exact bare chirp converts (1) to an entrywise fourth moment

Let \(g=\gcd(b_m,N)\) for the bare clock \(M^m\). For \(g<N\), its exact odd-modulus quadratic kernel has modulus \(\sqrt{g/N}\) on \(x\equiv y\bmod g\) and phase
\[
 Q_m(x,y)=\frac{-a_m(x^2+y^2)+2xy}{2b_m}
\]
in the raw convention (complete the quadratic first when \(g>1\), as TRACE-995). For \(M^mD_{(a,b)}\), the kernel is \(M^m(x,y-a)e_N(b(y-a/2))\). Partition labels by \(a\bmod g\); their matrix-entry layers are disjoint. On a fixed layer \(a=a_0+g c,\ x=y-a_0+g j\), choose a lift \(v=(b_m/g)^{-1}\bmod N/g\). Up to constant phase the chirp ratio to the \(a_0\) baseline is the character with coefficients
\[
 \bigl(b+(a_m-1)vc,\ -vc\bigr)
 \quad\text{in }(y\bmod N,\ j\bmod N/g).
\]
Indeed the phase difference is \((a-a_0)(a_m y-x)/b_m\) plus a constant. For \(g>1\), \(a_m\equiv1\bmod g\); if \(g=1\) there is no divisibility issue. The displayed map on label differences is linear and invertible: recover \(c\) and then \(b\). Changing the lift of \(v\) only alters the constant phase. Thus fourth-moment orthogonality on the layer is exact pair-sum orthogonality, with no aliases. The layer has \(N^2/g\) coordinate pairs and fourth-power kernel amplitude \(g^2/N^2\), giving the factor \(g\). If \(g=N\), \(M^m\) is scalar and each shift layer is ordinary character orthogonality in \(y\), giving the same factor. Restricting the weights to layers can only decrease the total full nonnegative additive energy in (1). After the raw-amplitude triangle inequality for the entry \(\ell^4\) norm, (1) therefore gives
\[
 \|M^m V_{\rm lin}(m)\|_{\mathrm{entry},4}^2
 \le \sqrt g\,a^2 s^2 T\sqrt{226}\,(t^2+4/\pi^2)
 <10^{-24}\sqrt g(1+t)^2 .
\tag{4}
\]
The same proof uses the bare exponent \(m+b\) after multiplying by \(M^b\) on the left or right, while the multipliers still depend on \(m\). Thus mixed physical arms in the hard terminal estimate are included.

Equations (3)–(4) are designed for the nuclear double-direct estimate: split \(\Delta=L+R\), use \(\||L|^2\|_1\le\sqrt N\|L\|_{\mathrm{entry},4}^2\), \(\||R|^2\|_1\le\|R\|_2^2\), and either Frobenius/Hadamard Cauchy bound for the mixed term, instead of \(\||\Delta|^2\|_1\le\|\Delta\|_2^2\) followed by squaring. The average of \(g_m\) over a \(T\)-block is exactly 225. This supplies the physical structural input to the separately checked Ward and shadow combination. It is not an asymptotic power comparison.

Exact replay (standard-library Python) verifies all directed constants in (2)–(4), stage count and weighted alias conditions, the physical \(A_m\) guard, and the unchanged original bare/to-literal gauge premises. Ordinary and -OO runs are byte-identical.
