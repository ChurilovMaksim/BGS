# An all-label conductor bound for the final two-factor clock slice

**Claim ID:** BGS-TRACE-999.

This is a finite statement at literal \(\tau=10^{-80}\), zero boundary character. It treats the entire two-factor term at one specified total lag, with no phase mask and no label exclusions.

## 1. Statement and clock identification

Let \(N=41^n\), \(T=5N/41\), \(h=8T\), and \(m=h-1\). On four replicas ordered \(+,-,+,-\), write \(W=W_1W_2\), where \(W_1=\operatorname{Ad}_U\otimes1\), \(W_2=1\otimes\operatorname{Ad}_U\) in the matrix-unit representation, and \(U=e^{iN\tau A_N}M_N\) is the original map. Let \(D\) be positional multiset matching, the projection onto tuples \((i,j;k,l)\) satisfying \((i=j,k=l)\) or \((i=l,k=j)\). Let \(Q=D-P\), where \(P\) projects onto the vectorized identity and two-replica swap. Let \(F=D(1-\Pi_c)\), with \(\Pi_c\) the common-translation average over the order-41 subgroup of \(\mathbb Z_N\). Thus \(F\) is the primitive center conductor and \(F\le Q\).

For the canonical anchors of [TRACE-995](native_projected_central_signed_tower.md), put
\[
 b_1=(5N-1)/4,\qquad b_2=(7N+1)/4,\qquad q=b_2-b_1=(N+1)/2.
\]
Use \(B(z)=\sum_{s=-8}^8 s(9-|s|)z^s/240\), \(H_i(z)=z^{b_i}B(z)\), and the unchanged terminal
\[
 X=H_1(W_1)H_2(W_2)(1-W_1^q)(1-W_2^q),\qquad
 E=\mathbf1_{|\lambda-1|\le1/(2T)}(W).
\]
The same result is valid with exact phase 1 omitted from \(E\). Write \(C_r=QW^rQ\). For \(Y=W^{-m}\) (physical terminal), or \(Y=1\) (frozen terminal), set
\[
 S_N(Y)=\frac{1}{N^2}\Re\sum_{t=1}^{m-1}
       \operatorname{Tr}(F C_{m-t} C_t F X E Y).
\tag{1}
\]

**Theorem.** For either choice of \(Y\), at the three literal levels one has
\[
 |S_{41^{30}}(Y)|<7.34\cdot10^{-6},\qquad
 |S_{41^{31}}(Y)|<0.003203,\qquad
 |S_{41^{32}}(Y)|<0.506 .
\tag{2}
\]
Here every ordered positive two-lag placement is included, with no restrictions on relative eigenphases, label multiplicities, or the labels in the terminal trace. It is not a bound for the sum over all total lags, for additional factors of the chronological inverse, or for the canonical unmarked statistic.

The physical clock identification follows before any bound. For \(j_0<j_1<j_2\), take the interaction-picture projectors \(W^{-j_2}FW^{j_2}\), \(W^{-j_1}QW^{j_1}\), \(W^{-j_0}FW^{j_0}\). In the trace with \(XE\), commuting \(XE\) with \(W\) and cycling gives
\[
 \operatorname{Tr}\bigl(F W^{j_2-j_1}Q W^{j_1-j_0}F XE W^{-(j_2-j_0)}\bigr).
\]
Take \(j_2-j_0=m\) and \(j_1-j_0=t\); insert \(C_{m-t}C_t\) using \(F\le Q\). The unnormalized placement coefficient \(h-m\) is exactly 1. In the two-factor term of the inverse it also equals the unnormalized Fejér weight at lag \(m\). The frozen version is defined separately by omitting the displayed dephasing \(W^{-m}\); the proof estimates it without identifying the two observables. For the Hermitian frozen compression the estimates apply to the term and its adjoint, with the adjoint terminal as appropriate, and averaging costs no factor.

## 2. Conductor support and literal spectral arc bounds

Write \(W_0\) for the corresponding fourfold operator built from the bare \(M_N\). For \(j=0,\ldots,n\), let \(P_j\) be the center-conductor projection inside \(D\), with conductor \(41^j\) and \(j=0\) the trivial character. The bare character compression from [TRACE-990, §1](native_hard_pilot_and_bare_center_blocks.md) gives
\[
 P_iW_0^rP_j=0\quad(i\ne j),\qquad
 P_jW_0^rP_j=0\quad(j\ge1,\ T_j\nmid r),\qquad
 T_j=5\cdot41^{j-1}.
\tag{3}
\]
Specifically, in center and relative position variables \(D\) splits as a center equality condition times the union of the two relative signs. The center bare Markov factor is a circulant subgroup average with eigenvalue zero at character \(a\) unless \(b_r a=0\bmod N\), where \(b_r\) is the off-diagonal cat entry. The 41-adic Pell valuation yields exactly the times in (3); negative times follow by adjoints. Only the bare compression is used in (3).

Let \(k\ge1\), \(P_{\mathrm h}=\sum_{j\ge k}P_j\), \(R_{\mathrm l}=Q-P_{\mathrm h}\). The identity and swap belong to the trivial center conductor, so these are orthogonal projections with sum \(Q\). The free simultaneous translation action permutes the matching matrix-unit basis in orbits of size \(N\), so every center character has multiplicity \(2N-1\). There are \(41^{k-1}\) characters with conductor below \(41^k\). Hence
\[
 r_{\mathrm l}=\operatorname{rank}R_{\mathrm l}
 \le (2N-1)41^{k-1}\le(2/5)N T_k,\qquad F=P_n .
\tag{4}
\]

Set \(\epsilon=(158/25)N\tau\), which bounds \(\|W-W_0\|\). Indeed the literal kick has operator norm at most its symbol's Fourier absolute sum \(1+4/10+4/100+4/100+1/10=79/50\) (the product \((1-\cos14\pi x)(1+\cos2\pi x)\) has absolute sum at most 4). Integrating the kick exponential and telescoping the four tensor factors gives the stated \(\epsilon\).

Fix a radian arc \(I\) of radius \(\alpha\) centered at \(\theta\), put \(r=1-d\) with \(\epsilon<d<1\), and let \(G=1-r e^{-i\theta}W\), \(G_0=1-r e^{-i\theta}W_0\). Since \(G=G_0(1-G_0^{-1}r e^{-i\theta}(W-W_0))\) and \(\|G_0^{-1}\|\le1/d\), one has
\[
 \|G^{-1}P_{\mathrm h}\|\le(1-r\epsilon/d)^{-1}\|G_0^{-1}P_{\mathrm h}\|.
\tag{5}
\]
For the last norm, expand \((G_0^{-1})^*G_0^{-1}\) as a Poisson series and compress it by \(P_{\mathrm h}\). By (3), cross conductors vanish and each remaining block has positive-index support only on multiples of \(T_j\), each coefficient a contraction. This gives
\[
 \|G_0^{-1}P_{\mathrm h}\|^2
 \le\frac{1+2\sum_{\ell\ge1}r^{\ell T_k}}{1-r^2}
 \le\frac{1+2/(dT_k)}{1-r^2}.
\]
The last inequality follows from \(r^{-T_k}\ge1+dT_k\). On the actual arc \(I\), \(|1-r e^{i\phi}|^2=d^2+2r(1-\cos\phi)\le d^2+\alpha^2\) for \(|\phi|\le\alpha\). Applying \(P_I(W)G\) in (5) yields the operator inequality
\[
 P_I(W)P_{\mathrm h}P_I(W)\le \rho(k,d,\alpha)P_I(W),\qquad
 \rho(k,d,\alpha)=
 (1-r\epsilon/d)^{-2}\frac{d^2+\alpha^2}{1-r^2}
 \left(1+\frac{2}{dT_k}\right).
\tag{6}
\]
This holds for every arc center of the actual \(W\); it assumes no literal conductor symmetry. Let \(\rho_F=\rho(n,d_F,1/T)\). The outer radian radius of \(E\) is \(2\arcsin(1/(4T))\le1/T\), so \(\|EF\|^2\le\rho_F\). The same holds for the punctured \(E\). For the middle estimate use \(\rho_{\mathrm h}=\rho(k,d_{\mathrm h},\pi/J)\), where \(J=m-1=8T-2\).

## 3. Compact cosine frame for the whole placement interval

The following positive majorant replaces relative spectral strip estimates. Regard the circle in turns and let
\[
 v(x)=\sqrt{2J}\cos(\pi Jx)\,\mathbf1_{\{|x|\le1/(2J)\}}
\]
in a centered fundamental interval, extended periodically. It is real, even, and \(\int v^2=1\). For each \(s\) let \(v_s(W)\) be the self-adjoint spectral multiplier \(v(\theta-s)\). Its support is an actual arc of turn length \(1/J\) and radian radius \(\pi/J\), so (6) gives
\[
 v_s(W)P_{\mathrm h}v_s(W)\le\rho_{\mathrm h}v_s(W)^2,\qquad
 \Phi(P_{\mathrm h})=\int v_s(W)P_{\mathrm h}v_s(W)\,ds\le\rho_{\mathrm h}1 .
\tag{7}
\]
The integral uses normalized Haar in the window shift \(s\), not an average of physical clocks or maps. It is only an operator majorant. In the spectral representation the kernel in (7) is the autocorrelation of \(v\), which gives the norm-convergent identity
\[
 \Phi(P_{\mathrm h})=
 \sum_{\ell\in\mathbb Z}|\widehat v(\ell)|^2\,W^{-\ell}P_{\mathrm h}W^\ell
\]
(the sign is immaterial as \(v\) is even). Parseval gives \(\sum_\ell |\widehat v(\ell)|^2=1\), and each summand is positive. For an integer \(|\ell|\le J/2\), on the support of \(v\) the two cosine arguments obey \(0\le 2\pi|\ell x|\le \pi J|x|\le\pi/2\). Hence
\[
 \widehat v(\ell)=\int v(x)\cos(2\pi\ell x)\,dx
 \ge \sqrt{2J}\int_{-1/(2J)}^{1/(2J)}\cos^2(\pi Jx)\,dx
 =\frac{1}{\sqrt{2J}} .
\tag{8}
\]
Choose an integer midpoint \(t_0\) for the actual placement interval \(t=1,\ldots,J\), so \(|t-t_0|\le J/2\). Positivity in (7)–(8) and conjugation by \(W^{-t_0}\) give
\[
 0\le K_{\mathrm h}:=\sum_{t=1}^J W^{-t}P_{\mathrm h}W^t
 \le 2J W^{-t_0}\Phi(P_{\mathrm h})W^{t_0}\le2J\rho_{\mathrm h}1.
\tag{9}
\]
There are no phase bins, cyclic parity factors, masks, or logarithmic sidelobe bounds in (9). For the low part \(K_{\mathrm l}=\sum_{t=1}^J W^{-t}R_{\mathrm l}W^t\) is positive and \(\|K_{\mathrm l}\|_1=Jr_{\mathrm l}\).

## 4. Signed trace and directed finite constants

Cycle the exact summand in (1) with \(F\le Q\). With
\[
 \mathcal A_Y=F X E Y F W^m=(FE)(XY)(EF)W^m ,
\]
the equality uses that \(X,Y,E\) are mutually commuting, and the sum of complex traces in (1) is precisely \(\operatorname{Tr}(\mathcal A_Y(K_{\mathrm h}+K_{\mathrm l}))\). All original label indices in this trace are retained. The bound \(\|\mathcal A_Y\|\le\|X\|\rho_F\) follows from (6). The Hilbert–Schmidt factorization similarly gives \(\|\mathcal A_Y\|_1\le\|X\|\rho_F\operatorname{rank}F\le\|X\|\rho_F(2N^2-N)\). Thus (4) and (9) imply
\[
 |S_N(Y)|\le J\|X\|\rho_F\left[4\rho_{\mathrm h}+\frac{2T_k}{5N}\right].
\tag{10}
\]
This uses a positive clock frame only to bound the actual signed trace; it does not replace the trace by the positive central mass of \(D\) or \(Q\).

For the true \(q\) no approximation is needed: \(|1-z^q|\le2\) on the circle, so \(\|X\|\le4\sup|B|^2\). To check \(\sup|B|<329/400\), write \(-iB(e^{ix})=\sum_{s=1}^8s(9-s)\sin(sx)/120\). The weights sum to 1 and are symmetric about \(s=9/2\), so the derivative is bounded by \(9/2\). On \(x=j/512,\ 0\le j\le1610\), use the exact sine Taylor polynomial through degree 127 at each \(sx\); the Lagrange error is bounded by \(26^{128}/128!<10^{-20}\). The exact grid maximum of the absolute polynomial is \(<817999/10^6\). Every \(x\in[0,\pi]\) is within \(1/1024\) of the grid; add \(9/2048\) and the Taylor error. The other half circle follows by oddness.

Take \(k=\lfloor n/2\rfloor+1\), \(d_F=3\epsilon\) and \(d_{\mathrm h}=1/(8\sqrt N)\). For \(n=30,31,32\), the replay checks \(Td_F>1000\), \(d_F,d_{\mathrm h}<10^{-3}\) and \(8\pi\sqrt N/J<10^{-3}\), using \(\pi<22/7\). Then (6) gives
\[
 \frac{\rho_F}{\epsilon}
 \le \frac{27(1+10^{-6})(1+1/500)}{4(2-10^{-3})}
 <17/5.
\]
At even \(n\), \(\epsilon\sqrt N<33/2000\) and \(T_k/\sqrt N=5\), whence
\[
 \rho_{\mathrm h}\sqrt N
 \le(250/217)^2(1+10^{-6})(21/5)/[8(2-10^{-3})]<9/25 .
\]
For \(n=31\), \(8\epsilon\sqrt N<10^{-3}\), \(\sqrt N/T_k<641/500\) and \(T_k/\sqrt N<25/32\) (use \(32/5<\sqrt{41}<641/100\)). Hence
\[
 \rho_{\mathrm h}\sqrt N
 \le(1000/999)^2(1+10^{-6})(10756/500)/[8(2-10^{-3})]<27/20 .
\]
Substitute these bounds in (10), taking \(J\le8T\). The resulting envelope is
\[
 \left(\frac{329}{400}\right)^2\frac{544}{41}\epsilon\sqrt N
 \begin{cases}
 86/25,&n=30,32,\\
 457/80,&n=31.
 \end{cases}
\tag{11}
\]
Its directed 12-decimal quotient floors (using the stated rational upper square root at odd \(n\)) are \(0.000007338983,\ 0.003202916274,\ 0.505810102970\). The exact strict comparisons to the bounds in (2) are made directly, not inferred from floors.

## 5. Verification and limits

The companion standard-library Python replay checks the bare Pell onset, weights and exact Taylor grid, literal anchors, ranks and angular scales, the rational upper guards in (6), and the final strict inequalities in (11). Ordinary and optimized runs are byte-identical. The analytic bare factorization is the stated TRACE-990 input; the replay does not diagonalize a physical matrix or approximate its traces.

The proof resolves all positive placements, relative phases and label histories of the **specified** two-factor term. It neither sums all total lags (whose Fejér coefficients also change), nor controls higher insertion orders. Its finite prefactor contains \(\epsilon\sqrt N\), of order \(\tau N^{3/2}\); the displayed bounds cannot be passed to the fixed-strength tower limit. No claim follows here about the sign of the physical signed remainder, the unmarked canonical \(V_N\), or its limit.
