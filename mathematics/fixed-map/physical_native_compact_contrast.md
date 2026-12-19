# The actual canonical compact-window contrasts at \(41\)-power dimensions

Registered scope: **BGS-TRACE-911**.

On the literal four compatible fibres of [TRACE-610](physical_native_four_fibre_cross_color.md), let \(w(s)=16(1-4|s-3/2|)_+^2\), \(N=41^n\), \(n\ge1\), and \(\tau=10^{-80}\). Put \(V_\xi(t)=N^{-2}\sum_m w(m/N)K_{\xi,m}(t)\), where \(K_{\xi,m}\) is the true squared trace in the half-translation gauge. For every nonzero vector \(\gamma\in\mathbb Q^4\) with \(\sum\gamma_\xi=0\),
\[
 F_{N,\gamma}(\tau)=\sum_\xi\gamma_\xi V_\xi(\tau)
\]
is transcendental. In particular these four energies are all different, and the zero-boundary-sector energy does not equal their mean at any \(N\) on this tower. For \(\gamma=(3/4,-1/4,-1/4,-1/4)\) the first three literal contrasts are respectively negative, negative, and positive. Neither the finite nonvanishing nor the small-dimension sign reversal decides a limiting sign, size, or the two-point CUE comparison.

## 1. Parity and period

Use the half-position/half-momentum bit order of TRACE-610, and let \(\widehat\gamma(e)=\sum_\xi\gamma_\xi(-1)^{\xi\cdot e}\). It vanishes at \(00\), and the other three entries are not all zero. Let \(S^m=\left(\begin{smallmatrix}a&2b\\b&a\end{smallmatrix}\right)\), \(c_m=b/[4(a-1)]\) modulo \(N\) when the denominator is a unit. The raw Fourier coefficients in TRACE-610's formula (6), before cancelling the \(Q=-1,1\) terms, give the three sine groups
\[
\begin{split}
G_{10}(\theta)&=100\sin(2\theta)+900\sin(98\theta),\\
G_{01}(\theta)&=-6\sin(-\theta)+3\sin(71\theta)+3\sin(127\theta),\\
G_{11}(\theta)&=-6\sin(\theta)+6\sin(97\theta).
\end{split}
\]
Thus at \(5\nmid m\), the derivative of the clock contrast divided by \(Nm\) is \(-2\sum_e\widehat\gamma(e)G_e(2\pi c_m/N)/1000\). The position parity is that of \(k\) and momentum parity that of \(l\) in \(Q=2k^2-l^2\); the \(\pm1\) terms must not be discarded for arbitrary \(\gamma\).

Modulo 41 the element \(3+2\sqrt2\) has order 5 under the split embedding with \(\sqrt2\equiv17\). Its fifth power minus one is \(41(82+58\sqrt2)\), with unit quotient. Its inverse has the same depth. Binomial lifting gives period \(5\cdot41^{n-1}\), and \(S^m-I\) is a unit matrix modulo 41 precisely off the multiples of 5. The recurrence \((a,b)\mapsto(3a+4b,2a+3b)\) gives \(c_m\bmod41=(31,13,28,10)\) on the four nonzero classes modulo 5. At \(5\mid m\), every raw nonzero Fourier label of the kick is outside the image of \(I-S^m\): its coordinates are bounded by 9 and not both zero modulo 41. Conjugation by a member of the kernel multiplies the inserted trace by a nontrivial Weyl phase. Such a kernel element exists because the image of \(I-S^m\) is the symplectic annihilator of that kernel. Hence all nonzero insertions vanish. The zero insertion cancels from the zero-sum contrast.

## 2. Finite congruence for the canonical weight

Write \(N=4k+1\), so \(k\equiv10\bmod205\), since \(41^2\equiv41\bmod820\). The positive-support clocks run from \(5k+2\) to \(7k+1\); the midpoint splits after \(6k+1\). With \(W_m=m(4m-5N)^2\) on the left and \(m(7N-4m)^2\) on the right, the derivative equals \(16/N^3\) times the weighted sum of the above normalized clock derivatives. Both halves satisfy \(W_m\equiv16m^3\bmod41\). Every full interval of 205 clocks contributes zero to \(\sum_{5\nmid m}m^3c_m^j\bmod41\) by CRT and \(\sum_{u\bmod41}u^3=0\). The remaining clock residues are \(52,\ldots,71\). The three residues for \(j=1,3,5\) are \(20,38,17\), all nonzero. The odd-moment matrix of the three sine polynomials in the displayed order is
\[
 \left(\sum_{Q\ {\rm in}\ G_e} {\rm coefficient}(Q)Q^j\right)_{j,e}
 \equiv\begin{pmatrix}4&26&2\\29&18&31\\0&35&37\end{pmatrix}\pmod{41};
\]
its determinant is \(8\bmod41\).

Scale the rational vector so the three nonconstant Walsh entries are 41-integral with at least one unit. In the cyclotomic local ring with \(z=\zeta_N-1\), use only the finite congruence
\[
 (1+z)^a\equiv \sum_{j=0}^5 \frac{(aL)^j}{j!}\pmod{z^6},
 \qquad L=z-z^2/2+z^3/3-z^4/4+z^5/5 .
\]
This holds for every integer \(a\), including negative ones; it is not an evaluation of the infinite 41-adic logarithm of \(\zeta_N\). Subtracting the negative exponent gives the sine expansion after multiplication by \(2i\). At least one of the first three odd coefficients is a unit by the invertible matrix and the nonzero residual moments; all lower nonunit coefficients vanish modulo \(z^6\) since 41 is divisible by \(z^{\varphi(N)}\), where \(\varphi(N)\ge40\). The first unit controls the leading term because \(L=z+O(z^2)\). Thus the weighted derivative at zero is nonzero. The common rational prefactor is irrelevant to nonvanishing.

The finite spectral-projection expansion makes the real-coupling function an entire exponential polynomial with algebraic coefficients and frequencies. Group equal frequencies. The derivative proves nonconstancy, which is not changed by subtracting an algebraic candidate value. Lindemann–Weierstrass at the distinct algebraic exponents \(i\tau\nu\) therefore excludes every algebraic value at the literal nonzero algebraic \(\tau\). This uses the compact clock weight itself, not an interpolated or Abel weight.

## 3. Literal sign certificates for the first three dimensions

The finite interval replay computes the normalized pin-minus-mean derivative in
\[
 (-5.438,-5.436),\quad(-2.139,-2.137),\quad(21.663,21.666)
\]
at dimensions \(41,1681,68921\). It uses the exact modular Cayley recurrence, Machin's rational bounds for \(\pi\), and a quadrant-reduced integer sine recurrence with an accumulated explicit rounding and alternating-tail allowance. In this direction all nonzero Walsh entries equal one and the \(Q=\pm1\) terms cancel.

Uniformly for real \(t\), \(\|A_\xi\|<2\). If \(p_m(t)=\mathrm{Tr}(e^{iNtA_\xi}M_N)^m\), ordinary product differentiation gives \(|p_m^{(j)}|\le N(2Nm)^j\) for \(j=0,1,2\), so \(\bigl|(|p_m|^2)''\bigr|\le 16N^4m^2\). With \(w\le16\), fewer than \(N/2\) contributing clocks, \(m<2N\) and \(\sum|\gamma_\xi|=3/2\), the safe bound is \(|F_{N,\gamma}''|\le 1536N^5\). The finite replay charges this bound in a Taylor interval for \(F(\tau)/\tau\). It does not claim that the Taylor sign persists as \(N\to\infty\) at fixed \(\tau\).
