# Four compatible fibres and exact nonvanishing of the winding cross term

**BGS-TRACE-610.** 12 December 2026. This is a signed theorem for a specified subtotal of the **original** orbit decomposition, not an averaged model for the pin. The four finite fibres below are an exact way of computing that subtotal. The arithmetic assertion concerns all roots; the separate exponentially small primitive correction gives no lower bound for the primitive subtotal. No asymptotic lower bound or spectral law is claimed.

## 1. Exact identity with the original odd-comb signs

Use odd \(N\ge3\), \(M_N,T_N,A_N,U_N(\tau)=e^{iN\tau A_N}M_N\) of odd_trace_and_algebraic_rigidity.md (2.1)–(2.4), with its corrected plane symbol (5.2). In the finite label convention \(v=(l,k)\) (hop first),
\[
 T_N(l,k)u(x)=e_N(k(x+\overline2 l))u(x+l),\quad
 S=\begin{pmatrix}3&4\\2&3\end{pmatrix},\quad
 L=S^{-1},\qquad M_NT_N(v)M_N^{-1}=T_N(Sv).
\]
Here \(e_N(s)=\exp(2\pi i s/N)\); bars or fractions inside \(e_N\) denote modular inverses. Put \(h=(2\pi N)^{-1}\), \(V=e^{iN\tau A_h}\mu_L\), \(\zeta_N=e^{2\pi i(3N-1)/8}\), \(R_n=(-1)^{n_qn_p}\mathcal T_n\). For \(X\in F_m=\mathrm{Fix}(L^m)\), choose \(n_X=(L^m-I)\widetilde X\), \(c(X)=n_X\bmod2\). Use
\(\beta_X=\zeta_N^m\mathfrak T_h(R_{-n_X}V^m)\) as in (7.8); dropping the common scalar changes no pair result.

For \(\xi\in(\mathbb Z/2)^2\) take the fibre where \(R_n\) acts as \((-1)^{\xi\cdot n}\). Define \(U_\xi\) to be the descent of **\(\zeta_NV\)** to this fibre. It is a one-step unitary there, since \(VR_n=R_{Ln}V\) and \(L\equiv I\bmod2\). In particular \(U_0=U_N(\tau)\), not its complex conjugate. The all-character extension in the final section of physical_dense_winding_mass_and_sign_20261202.md gives
\[
 S_\xi=\sum_X(-1)^{\xi\cdot c(X)}\beta_X=\mathrm{Tr}\,U_\xi^m.
\tag{1}
\]
Indeed replace the comb periodization by \(\sum_n (-1)^{\xi\cdot n}R_n\). The fibre grid shifts by \(\xi_p/(2N)\) and each summed integer position translate \(a\) receives the factor \((-1)^{\xi_q a}\). The frame calculation is unchanged, and the factor multiplying the whole sector is constant over its winding coset. The sign of \(n_X\) is immaterial for these characters, but the original odd-lattice factor in \(R_n\) must be retained.

Define the real ordered cross-color sum
\[
 D_{N,m}(\tau)=
 \sum_{c(X)\ne c(Y)}\overline{\beta_X}\beta_Y
 =|\mathrm{Tr}\,U_0^m|^2-\tfrac14\sum_{\xi}|\mathrm{Tr}\,U_\xi^m|^2 .
\tag{2}
\]
The equality follows by four-character orthogonality. Since \(c\) is invariant under rotation, no same-orbit pairs enter. By the general relinking theorem this sector is disjoint from **every** connected forward relinking with zero total circulation modulo 2, including arbitrarily many localized encounters. It can contain long winding chains of individually small jumps.

At the literal \(\tau=10^{-80}\), \(N<m<2N\), restricting both endpoints to primitive roots changes (2) by \(O(e^{-c m})\) for some \(c>0\). This last assertion uses the **signed** estimate in physical_uniform_twist_full_primitive_shadow_20261206.md §7, step 2 and §§2–6, not an absolute count at even clocks. Specifically the imprimitive Fourier sum is \(O(N^C e^{-c_1m})\) for each character of \(F_m\), including our four since \((L^m-I)^T\xi/2\) is integral. On the half-repeat \(m=2d\) the color is even automatically by \(n_m=(I+L^d)n_d\). The actual signed oscillator-swap bound for that sector is essential. The full sums are \(\le N\) by unitarity, so the polynomial factor is absorbed. No part of the arithmetic proof below requires this analytic input.

## 2. Half translations and the bare boundary

Let \(w=(w_q,w_p)\in\{0,1\}^2\), \(z=w/2\), \(g=(L-I)z\in\mathbb Z^2\), \(\xi=(w_p,w_q)\bmod2\). The plane translation \(\mathcal T_z\) takes the trivial comb unitarily onto the \(\xi\)-fibre: commuting \(R_n\) through it produces \(e^{2\pi iN(n_p z_q-n_q z_p)}=(-1)^{\xi\cdot n}\), and the comb residues are permuted with unit phases. On the trivial fibre
\[
 \mathcal T_{-z}\mu_L\mathcal T_z
 =e^{\pi i N\det(z,Lz)}(-1)^{g_q g_p}R_g\mu_L
 \quad\leadsto\quad
 e^{\pi i N\det(z,Lz)}(-1)^{g_q g_p}\zeta_N^{-1} M_N.
\]
We use \(\det(z,Lz)=z_q(Lz)_p-z_p(Lz)_q\). In the kick the same conjugation shifts the symbol by \(z\). The ordinary-half plane factor \((-1)^{kl}\) and the descent factor \((-1)^{kl}\) still cancel. Thus \(U_\xi\) is unitarily equivalent to
\[
 e^{\pi i N\det(z,Lz)}(-1)^{g_qg_p}
       e^{iN\tau A_w}M_N,\qquad
 A_w=\sum_{k,l}c_{kl}(-1)^{kw_q+lw_p}T_N(l,k),
\tag{3}
\]
where \(c_{kl}\) are the **raw** coefficients in (2.4) before any reduction modulo \(N\). At \(\tau=0\) the four squared traces agree exactly at every clock, so \(D_{N,m}(0)=0\), including exceptional bare returns. This equality does not persist in general.

## 3. Arithmetic nonvanishing for the full cross term

**Theorem.** For any odd \(N\ge3\), assume
\[
 I-S^m\ \text{invertible modulo }N,\qquad S^m\ne-I\bmod N .
\tag{4}
\]
Then \(D_{N,m}(\tau)\ne0\) for **every nonzero real algebraic** \(\tau\). In particular this holds at the literal coupling for all primes \(p>7\) and \(m=p+2\), and at all but \(O(p/\log p)\) integer clocks \(p<m<2p\) for each such prime. The assertion is exact nonvanishing of the finite expression (2); the magnitude could tend to zero arbitrarily fast as dimensions grow. The finite trace comparison is defined also outside the small hyperbolic interval, where this argument makes no claim that its exact analytic sectors are represented by classical periodic roots.

**Proof.** Write \(G=S^m=\begin{pmatrix}a&2b\\b&a\end{pmatrix}\), \(a^2-2b^2=1\), and
\[
 c=\frac{b}{4(a-1)}\pmod N,\qquad \omega=e_N(c)=e^{i\theta}.
\]
The denominator is a unit by (4). If \(c=0\), then \(b=0\) and \((a-1)(a+1)=0\), hence \(a=-1\), contrary to (4). Thus \(\omega\) has odd order \(d>1\), possibly a proper divisor of \(N\).

The Weyl basis permuted by conjugation gives \(|\mathrm{Tr}\,M_N^m|^2=|\ker(I-G)|=1\). With \([u,v]=u_1v_2-u_2v_1\) and \(v=(l,k)=(I-G)u\), conjugating \(M_N^m\) by \(T_N(u)\) gives \(e_N(-[u,Gu]/2)T_N(v)M_N^m\). Since \([u,Gu]=-bQ(u)\), \(Q(l,k)=2k^2-l^2\), and \(Q((I-G)u)=2(1-a)Q(u)\), this yields
\[
 \frac{\mathrm{Tr}(T_N(l,k)M_N^m)}{\mathrm{Tr}(M_N^m)}
 =\omega^{2k^2-l^2}.
\tag{5}
\]
Cyclicity in differentiating (3), followed by cancellation of the even-even modes in (2), gives
\[
 -\frac{D_{N,m}'(0)}{2Nm}
 = \Im\sum_{(k,l)\notin(2\mathbb Z)^2} c_{kl}\omega^{2k^2-l^2}
 =\frac{100\sin2\theta+900\sin98\theta+
         3\sin71\theta+6\sin97\theta+3\sin127\theta}{1000}.
\tag{6}
\]
For explicit verification the raw kick has \(r=1+\cos(2\pi q)-\cos(14\pi q)-(\cos(12\pi q)+\cos(16\pi q))/2\) and \(\cos\alpha_0=-3/5\). Pairing \((k,l)\) with \((-k,-l)\) removes the pure sine part in the coefficient sum. In units \(1/1000\) the \(l=0\) odd modes give \(Q=2,98\) with weights 100 and 900. The \(l=\pm1\) modes have \(Q=-1,1,71,97,127\) with weights \(-6,-6,3,6,3\); the first two cancel in the imaginary part. Thus the large \(Q=98\) is genuinely present and has no opposite exponent in the unreduced polynomial. The next argument handles *all* residue collisions, including small composite moduli.

If (6) vanished, clearing the factor \(2i\) gives a rational Laurent polynomial in \(\omega\), so the sine identity vanishes at every primitive \(d\)-th root. If \(d\nmid98\), the order \(f=d/\gcd(d,98)\) of \(\omega^{98}\) is odd and \(>1\). One of its conjugates has imaginary part of magnitude at least \(1/2\): for \(f=3\) this is immediate; for \(f\ge5\) choose a power of 2 in \([f/8,f/4]\), coprime to \(f\). The units modulo \(d\) map onto the units modulo \(f\) by prime-power lifting or CRT. Therefore some conjugate makes the 900 term have magnitude at least 450, greater than the other coefficients' total 112. If \(d\mid98\), the 900 term is zero and the same argument applies to \(\omega^2\) of order \(d\), giving at least 50 against 12. This proves \(D'_{N,m}(0)\ne0\).

For each \(w\) the Hermitian matrix \(A_w\) has algebraic entries, eigenvalues and spectral projections (use its distinct eigenvalues in Lagrange interpolation). The matrix \(M_N\) is algebraic. Expand the finite products in the spectral projections for \(A_w\), including the conjugated squared-trace factors for real \(\tau\). After grouping **all equal frequencies across all four fibres**, \(D_{N,m}(\tau)=\sum_j a_j e^{i\tau\nu_j}\) with algebraic \(a_j\) and distinct real algebraic \(\nu_j\). The nonzero derivative implies some grouped coefficient is nonzero. [Lindemann–Weierstrass](https://arxiv.org/abs/2306.14352), in the distinct-exponent form of Theorem 3.2, at the distinct algebraic numbers \(i\tau\nu_j\) proves the assertion. This argument does not bound the absolute value away from zero as \(N\) varies.

For an odd prime the eigenvalues \(3\pm2\sqrt2\) are distinct over the quadratic field or base field and have product 1, so (4) excludes exactly \(S^m=\pm I\). Frobenius gives \(S^{p-(2/p)}=I\bmod p\) with the Legendre symbol \((2/p)\). At \(m=p+2\) the power is \(S\) or \(S^3\); the two lower left entries are 2 and 70, both nonzero for \(p>7\). The times of the exceptional scalar returns are multiples of the least \(j>0\) with \(S^j=\pm I\bmod p\). Its positive integer lower left entry \((\lambda^j-\lambda^{-j})/(2\sqrt2)\) is divisible by \(p\), forcing \(j>\log p/\log\lambda\). This proves the claimed count of clocks, not any bound on their signed sizes.

## 4. Two rigorously opposite signs at the literal kick, on a finite range only

Let \(1000<p\le10^{26}\) be prime with \(p\equiv5,7\bmod8\). If \(p\equiv5\), use \(m_1=p+2\), \(m_2=p+3\). If \(p\equiv7\), use \(m_1=2p-1\), \(m_2=p+1\). These strict Heisenberg-band clocks satisfy \(S^{m_1}=S\), \(S^{m_2}=S^2\) modulo \(p\). We have
\[
 D_{p,m_1}(10^{-80})>150m_1\,10^{-80},\qquad
 D_{p,m_2}(10^{-80})<-0.99\,p m_2\,10^{-80}.
\tag{7}
\]
In particular \(p=1013\), \(m_1=1015,m_2=1016\) gives consecutive opposite signs. This is a **finite-range full-root** statement. The range does not extend to an asymptotic fixed-coupling bound. Neither sign in (7) is asserted after primitive restriction.

For \(m_1\), \(c=\overline4\) and \(\theta=j\pi/2+\pi/(2p)\) for some odd \(j\). In (6) the \(2,98\) terms, after division by 1000, are \(-.1\sin(\pi/p)-.9\sin(49\pi/p)\le-88.4/p\) by the concavity chord. The other three cancel at \(\theta=j\pi/2\) and have zero first derivative there; their remainder is at most \(.012(127\pi/(2p))^2/2<240/p^2\). Thus \(D'(0)>160m_1\). For \(m_2\), \(c=3\overline{16}\), so \(\theta=j\pi/8+3\pi/(8p)\), \(j=-3p^{-1}\bmod16\). Then \(j=1\) or \(3\bmod8\) in the two cases. At the unperturbed angle \(j\pi/8\) the sine factors of 2 and 98 both equal \(\sqrt2/2\). Their weighted average changes by at most \(98\cdot3\pi/(8p)<116/p\). The other three together cost at most .012. The right of (6) is therefore \(>1/2\), giving \(D'(0)<-pm_2\).

For the Taylor bound, \(\sum |c_{kl}|<2\) follows directly from \(\|r\|_1=4\) in Fourier norm. Move \(M^m\) to the right in each return, conjugating the kicks by powers of \(M\). Each conjugate has Weyl coefficient norm at most 2. The Weyl product law makes this norm submultiplicative and (5) bounds each resulting single-Weyl trace by 1. Therefore \(\exp(2pm|\tau|)\) majorizes each absolute trace Taylor series coefficientwise, and \(\exp(4pm|\tau|)\) does so for each squared trace on the real axis. Including both terms of (2) the remainder after first order is at most \(16(pm\tau)^2 e^{4pm|\tau|}\). At the literal coupling and the stated finite range this is \(<.64m\tau\), since \(m<2p\), \(p^3\tau\le.01\) and \(e^{4pm\tau}<2\). This proves (7).
