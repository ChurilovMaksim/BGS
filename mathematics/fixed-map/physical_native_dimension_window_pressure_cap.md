# Positive action measure and pressure caps in odd-dimension windows

**BGS-TRACE-785.** Keep the original pinned zero-character odd-dimensional \(U_N\) and fixed \(\tau=10^{-80}\). Write \(p=P_F(-\varphi/2)>0\) as in TRACE-113, \(z_{N,m}=\operatorname{Tr}(U_N^m)/N\), and \(\nu_N\) for the normalized counting measure of its eigenphases in turns. Let \(I\) be any block of \(Y\) consecutive odd dimensions in \([X,2X]\), \(L=\log X\), and
\[
H=\left\lfloor \frac{2L+\log Y}{2p}\right\rfloor.
\]
For a fixed nonnegative nonzero \(w\in C_c^2(1,2)\), or the canonical squared tent, put \(W_N^w=\sum_m w(m/N)\) and \(b_N^w=(\log N)\sum_m w(m/N)|z_{N,m}|^2/W_N^w\). Then, uniformly in \(I\),
\[
\mathbb E_I\!\left[\left(b_N^w-\frac{2pL}{2L+\log Y}\right)_+\right]\ll_w L^{-1}.
\]
The same bound holds with \(b_N^w\) replaced by \((\log N)\sup_a\nu_N(B(a,(\log N)^{-2}))\). In particular there is one set of odd exceptions \(E\) with \(\sum_{N\in E}1/N<\infty\), outside which every fixed such clock weight has \(\limsup b_N^w\le 2p/3\). For any fixed \(0<c<3/(2p)\), the dyadic mean of \(\sum_{1\le m\le\lfloor c L\rfloor}|z_{N,m}|^2\) is \(O_c(X^{-\delta_c})\) for some \(\delta_c>0\). These are upper bounds for the whole physical form factor, not a value or an order-one bound for it. For the canonical tent the shifted and centered masses are both \(8N/3+O(N^{-1})\) by TRACE-725, so either normalization gives the same cap. TRACE-725 bounds the old coefficient by \(A=\log a\); letting \(A\) decrease to \(p\) through the TRACE-113 choices gives the previous all-level cap \(p\).

## 1. One positive action measure at all auxiliary integral levels

Set \(e(t)=\exp(2\pi i t)\), \(\sigma(n,z)=n_qp-n_pq\), and use the kick vector field \(X_F=-J\nabla g/(2\pi)\). Use the positive amplitude in the corrected flat trace of TRACE-765 and TRACE-778:
\[
\mu_m=\sum_{F^m x=x} a_m(x)\delta_{A_x},\qquad
a_m(x)=|\det(I-DF_x^m)|^{-1/2},\qquad \widehat\mu_m(k)=\int e(kt)\,d\mu_m(t).
\]
By TRACE-783's full-root pressure estimate, \(\mu_m(\mathbb T)\ll e^{pm}\); TRACE-113 gives \(p<\log(\lambda)/2\). The guiding-level cap for its uncorrected Fourier transform is
\[
|\widehat\mu_m(k)|\le C k[(1+C/k)^m+.54^m]\quad (k\ge k_0,\ m\ge1).
\tag{1}
\]
Here even \(k\) are used as *auxiliary integral prequantum levels*, not as a hypothesis about even-dimensional physical statistics. The parity extension of TRACE-765 B–G is as follows. Its section multiplier \(j_k(n,z)=(-1)^{k n_qn_p}e^{-i\pi k\sigma(n,z)}\) is the \(k\)th power of the level-one cocycle, preserved by \(L_{\rm cat}\equiv I\bmod2\). The lifted horizontal orbit with \(z_m=z_0+n\) uses the inverse \(j_k(n,z_0)^{-1}\); along each kick the horizontal generator contributes \(ik(g-\pi\sigma(z,X_F))\). Thus the root phases are powers of the same unit phase, with no parity-dependent orbit offset. The deck cocycle and its invariance under the bare lift show independence of the lift of a root. A common scalar calibration of the guiding propagator changes only a unit phase per clock.

The gauge \(v=e^{i\pi kqp}u\) is \(q\)-periodic and satisfies \(v(q,p+1)=e(kq)v(q,p)\). In the Zak expansion \(\sum_n f_{[n]}(p-n/k)e(nq)\), multiplication by \(e(d\cdot z)\) acts by \(e(d_2(s+a/k)) f_{[a-d_1]}(s+d_1/k)\). Removing the transverse factor \(e(d_2(s+d_1/(2k)))\) leaves the guiding factor \(e(d_2(a-d_1/2)/k)f_{[a-d_1]}\), which under the positive finite Fourier transform is \(W_d\psi(j)=e(d_1(j+d_2/2)/k)\psi(j+d_2)\). The half is ordinary, not modular. After removing the transverse metaplectic operator, the bare unitary commutes with the irreducible transverse Weyl pair, hence equals a guiding unitary tensored with identity. The weighted oscillator estimates and Riesz extraction in B–G apply with the same guiding norm and rank \(k\), for either parity. For scalar coefficient zero, TRACE-778 section 1 bounds the perturbation from the conditioned corrected band by the Riesz derivative on the same lift. Thus the band comparison to the unitary is \(O(1/k)\), as in TRACE-778 section 1. The inner trace remainder is \(O(k .54^m)\), uniformly for all positive clocks. As in TRACE-765 §G, before simplification the flat trace has extra factor \([(1-\Lambda_x^{-1})\det(I-D\mathcal R_x^{(m)})]^{-1}=1+O(.2^m)\) per root. Removing it costs \(O((.2\lambda/\sqrt5)^m)=O(.53^m)\) in the unnormalized trace by the root and amplitude bounds in §G. The remaining positive-amplitude trace sum is \(\widehat\mu_m(k)\) up to the common unit calibration. The \(O(1/k)\) band comparison and §G flat trace hold for each clock and imply (1), without reading the \(m\asymp k\) restriction of the later TRACE-778 approximation into this argument.

At physical odd \(N\asymp X\) and \(m=O(L)\), normalized scalar-zero comparison gives
\[
|z_{N,m}-\gamma_{N,m}\widehat\mu_m(N)/N|\ll m/X+.54^m,\qquad |\gamma_{N,m}|=1.
\tag{2}
\]
This follows by telescoping the \(O(1/N)\) band error and adding the inner trace remainder. For the smallest clocks we use the short-time estimate of TRACE-113 directly, not the inner remainder in (2).

## 2. Positive Fejér block bound

Let \(A_j=|\widehat\mu_m(j)|^2\). Choose \(k_0\) in (1) with \(2C/k_0\le p\); for \(k_0\le |j|\le m\) the squared sum is \(O(m^3 e^{pm})=O(e^{2pm})\). For \(|j|<k_0\) use the total positive mass, and for \(|j|\ge k_0\) and \(|j|>m\) use \(A_j=O(j^2)\). Thus \(\sum_{|j|<2K}A_j\ll e^{2pm}+K^3\). For the nonnegative Fejér kernel \(F_{2K}(t)=\sum_{|j|<2K}(1-|j|/(2K))e(jt)\),
\[
\sum_{h\le j<h+K} A_j
\le 2\sum_{|\ell|<2K}(1-|\ell|/(2K))A_{h+\ell}
\le 2\sum_{|\ell|<2K}(1-|\ell|/(2K))A_\ell .
\]
Indeed the middle sum without 2 is integration of \(e(ht)F_{2K}(t)\) against the positive action difference measure, hence its modulus is at most the unmodulated integral. Cover the span of \(I\) by \(O(Y/K)\) blocks with \(K=\min(Y,\lfloor e^{2pm/3}\rfloor)\). It follows that
\[
\mathbb E_I A_N/N^2\ll X^{-2}(e^{4pm/3}+e^{2pm}/Y).
\tag{3}
\]
Below a fixed sufficiently small positive multiple of \(L\), TRACE-113 gives polynomially decaying total squared normalized traces. Above that clock up to \(H\), the total squared comparison remainder in (2) is polynomially small. In (3) the two normalized exponentials at \(H\) are at most one since \(Y\le X\). The two exponentials decay geometrically in \(H-m\); therefore
\[
\mathbb E_I\sum_{1\le m<H}(1-m/H)|z_{N,m}|^2\ll H^{-1}.
\tag{4}
\]
The same holds for \(|z_{N,m}|\) by Cauchy at each clock and another geometric sum (the polynomial error remains negligible). For full dyadic intervals any fixed \(c<3/(2p)\) leaves polynomial slack when summing (3) below \(cL\), giving the stated prefix estimate.

## 3. Physical spectral cap and sparse exceptions

For \(r=(\log N)^{-2}\) and \(|t|\le r\), use \(1-\cos t\le t^2/2\) and the exact Fejér second moment to get \(F_H(t)\ge H(1-\pi^2(H^2-1)r^2/3)\). Integrating about any center against \(\nu_N\) bounds its arc mass by
\[
\sup_a\nu_N(B(a,r))\le
\frac{1+2\sum_{1\le m<H}(1-m/H)|z_{N,m}|}{H(1-O(L^{-2}))}.
\]
The pair difference probability of \(|t|\le r\) is at most this maximal arc mass. The normalized clock kernel \(W^{-1}\sum_m w(m/N)e(mt)\) has modulus at most one everywhere, and \(O_w((N\|t\|)^{-2})\) off zero by two discrete differences and bounded variation of \(w'\); this includes the squared tent. Integrating the kernel against the physical spectral pair difference measure therefore bounds \(b_N^w\) by \((\log N)\sup_a \nu_N(B(a,r))+O_w(L^5/X^2)\). Equation (4) and \(\log N/H=2pL/(2L+\log Y)+O(1/L)\) give the asserted averaged positive-part cap.

For full dyadic windows use \(H-\lceil D\log L\rceil\) in place of \(H\). The weighted mean for moduli in (4) decreases to \(O_D(L^{-1-2pD/3})\). By Markov the weighted random term is \(\le 1/L\) off a fraction \(O_D(L^{-2pD/3})\) of each dyadic block. Choose \(D>3/(2p)\), so the sum over blocks of these fractions is finite. Each level in a block contributes \(O(1/X)\) to the harmonic sum; thus \(\sum_{N\in E}1/N<\infty\), and the common arc cap there is \(2p/3+O_D(\log L/L)\) outside \(E\). This one exceptional set works for every fixed clock weight, since only the final deterministic kernel tail depends on the weight.

No conclusion is drawn here about the difference-primitive signed contribution or the limiting constant \(8/3\). Even auxiliary levels enter only the action Fourier bound; all spectral conclusions use the original odd-dimensional physical family.

[Finite verification and scope](../../evidence/research/20261215_dimension_window_pressure_cap/README.md).
