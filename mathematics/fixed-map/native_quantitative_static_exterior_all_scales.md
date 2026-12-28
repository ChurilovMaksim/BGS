# Quantitative static exterior transfer at every carrier and clock scale

**Registry:** BGS-TRACE-1548.

## Statement and boundary

Retain the literal fixed-coupling tower \(N=41^n\), \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), with zero boundary character. Let \(Q=\operatorname{Ad} U_N|_{I^\perp}\). In the exact kick eigenbasis let \(P\) be the centered diagonal projection of rank \(d=N-1\), and use the complementary projection \(R\). In this splitting write \(Q=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\), with the established uniform \(\|A\|\le\rho<1\) of TRACE-1363 (TRACE-1351 treats the separate classical gap). For any \(\eta\in\mathbb T\) write \(V=\bar\eta Q\) and \(A',B',C',D'\) for its blocks. Set
\[
 X=(I-A')^{-1}B',\qquad W=D'+C'X=\bar\eta\bigl(D+C(\eta-A)^{-1}B\bigr).
\]
All conclusions below are uniform in the carrier \(\eta\); the exterior matrix changes with the carrier. They compare the **entire** signed or positive trace, not a sector and not a noisy or phase-averaged replacement.

For \(T\ge2\) and fixed continuous real or complex weight \(w\) compactly supported in \((0,\infty)\), with \((tw(t))''\) a finite measure, one has
\[
 \frac{1}{NT}\left|\sum_{m\ge1}w(m/T)(\operatorname{Tr}V^m-\operatorname{Tr}W^m)\right|
 \le C_w\left(\frac1{\log N}+\frac{\log(2+T)}{T}\right). \tag{1}
\]
In particular the canonical signed transfer at \(T=N,\eta=1\) has an explicit \(O(1/\log N)\) error. Further, for fixed \(K\ge1\), \(h=1-|z|\in(0,1/2]\), and \(|1-z|\le Kh\), define the unitary Poisson operator \(K_Y(z)=(1-|z|^2)(I-\bar z Y^*)^{-1}(I-zY)^{-1}\). Then
\[
 \frac hN|\operatorname{Tr}K_V(z)-\operatorname{Tr}K_W(z)|
 \le C_K\left(\frac1{\log N}+h\log(2/h)\right). \tag{2}
\]
For every fixed compactly supported Lipschitz \(g\) and \(T\ge2\), put \(G_T(\theta)=\sum_{k\in\mathbb Z}g(T(\theta+2\pi k))\). The full smooth angle statistics satisfy
\[
 \frac1N\left|\sum_{\lambda=e^{i\theta}\in\operatorname{spec}V}G_T(\theta)-\sum_{\lambda=e^{i\theta}\in\operatorname{spec}W}G_T(\theta)\right|
 \le C_g\left(\frac1{\log N}+\frac1T\right). \tag{3}
\]
Multiplicities are included. In particular (3) at scale \(1/N\) needs no a priori bound on the number of near-angle eigenvalues. It does not assert a similar hard-count discrepancy for discontinuous tests.

The stationary multiplicities at each carrier coincide. With \(\det'(I-Y)=\prod_{\lambda\ne1}(1-\lambda)\) counted with multiplicity, the exact endpoint relation is
\[
 \frac{\det(I-A')\det'(I-W)}{\det'(I-V)}=\det_P(I-P E_1(V)P). \tag{4}
\]
Here \(E_1(V)\) is the orthogonal spectral projection, not an assumption of simplicity. Its logarithmic modulus implies \(N^{-1}|\log|\det'(I-W)|-\log|\det'(I-V)||=O(1/\log N)\). For \(\eta=1\) where the literal spectrum is simple (the registered FM-008 on this tower), write \(H_{ia}=|\langle \psi_i,\varphi_a\rangle|^2\) from the exact kick and Floquet eigenbases, and \(H_c\) for the restriction between centered coordinate spaces. Then
\[
 \det'(I-W)=|\operatorname{Disc}U_N|\frac{\det(I-H_c^*H_c)}{\det(I-A)}. \tag{5}
\]
This transfers the logarithmic discriminant deficit test of TRACE-795 to the static exterior to additive \(O(1/\log N)\) after division by \(N\). Neither the actual deficit, tightness, nor the sign or limit of the original Heisenberg band is determined.

## Determinant identity and uniform lower bound

The only quantitative model inputs needed before the final discriminant step are the centered contraction and the aggregate spectral-arc estimate in TRACE-1380. The stationary graph identity \(V(Xy,y)=(Xy,Wy)\) proves unitarity of \(W\), and identifies the two stationary spaces bijectively.

For \(|z|<1\) put \(f_z(\lambda)=(1-\lambda)/(1-z\lambda)\), \(L_z=P f_z(V)P|_P\). Schur elimination of the top block gives
\[
 \det[I-(P+zR)V]=\det(I-A')\det(I-zW).
\]
Dividing by \(\det(I-zV)\), the determinant of \(I-(1-z)PV(I-zV)^{-1}\) reduces to its \(P\)-block. Hence for complex \(z\) exactly
\[
 F(z):=\det L_z=\frac{\det(I-A')\det(I-zW)}{\det(I-zV)}. \tag{6}
\]
This identity is holomorphic and nonzero throughout the disk. Let \(\mu_\eta(J)=\operatorname{Tr}(P E_V(J)P)\) for circular angular arcs. Before scalar removal this diagonal measure is the sum of the convolutions \(\sigma_i*\widetilde\sigma_i\), rotated by \(\bar\eta\), where \(\sigma_i\) is the actual Floquet spectral probability of the kick basis vector \(\psi_i\) and \(\widetilde\sigma_i\) is reflection. Convolution mass is bounded by the supremum of the first factor on a translate of the arc, and scalar removal subtracts a positive measure. By TRACE-1380, Eq. quantitative-all-start-temporal-arc, and covering longer arcs by arcs of width comparable to \(1/\log N\),
\[
 \mu_\eta(J)\le C N(|J|+1/\log N). \tag{7}
\]
No dimension bound on the full spectral projection is required.

For \(|\lambda|=1\), direct expansion gives
\[
 2\operatorname{Re}((1-z)f_z(\lambda))=(1-|z|^2)|f_z(\lambda)|^2.
\]
Put \(\kappa=|1-z|/h\ge1\). Since \(P|I-V|^2P=2(I-\operatorname{Re} A')\ge 2(1-\rho)I\), the spectral theorem gives
\[
 s_{\min}(L_z)\ge (1-\rho)/[(1+|z|)\kappa],\qquad
 \|I-L_z\|_1\le |1-z|\int |1-ze^{i\phi}|^{-1}\,d\mu_\eta(\phi). \tag{8}
\]
Indeed, pair the real-part identity with a unit vector in \(P\), and bound the denominator \(|1-z\lambda|\le1+|z|\); the second bound follows by decomposing \(P E_V(d\phi)P\) into positive summands. Singular-value perturbation in trace norm gives \(\sum_j|s_j(L_z)-1|\le\|L_z-I\|_1\). One may prove this standard finite matrix inequality by applying the Hermitian eigenvalue trace-norm inequality to the self-adjoint dilations (whose eigenvalues are the positive and negative singular values). On \(s\ge (1-\rho)/[2\kappa]\), \(|\log s|\le C_\rho\log(2+\kappa)|s-1|\), by separating \(s<1/2\) and \(s\ge1/2\). Thus
\[
 |\log|F(z)||\le C_\rho\log(2+\kappa)\,|1-z|\int |1-ze^{i\phi}|^{-1}\,d\mu_\eta(\phi). \tag{9}
\]
For \(\kappa\le K\), partition into an angular arc of width \(h\) around \(-\arg z\) and dyadic shells of width \(2^j h\). Equation (7) bounds (9) by \(C_K N((\log N)^{-1}+h\log(2/h))\). The same estimate holds in a disk of fixed fractional radius \(h\) about \(z\), with a larger fixed aperture. Harmonic interior gradient estimates for \(\log|F|\) and the unitary identity \(\operatorname{Tr}K_Y(re^{it})=\dim Y-2r\partial_r\log|\det(I-re^{it}Y)|\) yield (2), including the dimensional term \(hd/N\le h\).

For the real radial ray there is a stronger estimate, needed below. Let \(r=1-h\ge1/2\) and \(J_h=\int h^2|1-r\lambda|^{-2}d\mu_\eta(\lambda)\). By (7) and dyadic shells with square decay, \(J_h\le CN(h+1/\log N)\). The identity above at real \(z=r\) gives \(\|L_r^{-1}\|\le C_\rho\). Compressing the scalar functional calculus and using \(\|P g(V)P\|_{\rm HS}^2\le\operatorname{Tr}(P|g(V)|^2P)\), \(\|I-L_r\|_{\rm HS}\le\sqrt{J_h}\) and \(\|h L'_r\|_{\rm HS}\le2\sqrt{J_h}\), since \(|1-\lambda|\le2|1-r\lambda|\). Furthermore
\[
 f'_r(\lambda)=r^{-1}\left[\frac{\lambda}{1-r\lambda}-\frac{h\lambda}{(1-r\lambda)^2}\right],\qquad
 |h\operatorname{Re} f'_r(\lambda)|\le C(h+h^2|1-r\lambda|^{-2}).
\]
The second inequality uses \(\operatorname{Re}(1-r\lambda)^{-1}=(1+p_r(\arg\lambda))/2\). Separate the logarithmic derivative into the linear part and the remainder:
\[
 h\partial_r\log|F(r)|=\operatorname{Re}\operatorname{Tr}(hL'_r)+\operatorname{Re}\operatorname{Tr}[(L_r^{-1}-I)hL'_r].
\]
The linear part is bounded by \(C(Nh+J_h)\), the second by \(C_\rho J_h\) by Hilbert--Schmidt Cauchy--Schwarz. This shows the improved radial bound \(h|\operatorname{Tr}K_V(r)-\operatorname{Tr}K_W(r)|/N\le C(h+1/\log N)\). It is uniform in the carrier.

## Exact boundary

At fixed \(N\) let \(z\uparrow1\) along the real axis. The stationary multiplicities agree by the graph map and \(f_z(V)\to I-E_1(V)\) in norm, so (6) gives (4). Since \(\operatorname{Re}V\ge2E_1(V)-I\), compressing gives \(PE_1(V)P\le(1+\rho)I/2\). Its trace is at most \(CN/\log N\) by (7). Thus the logarithm of the right side is between \(-C_\rho N/\log N\) and zero. By TRACE-1366 the one-step actual stochastic transition in the kick basis has maximum entry \(O(N^{-c})\) for some \(c>0\). Its centered matrix is \(A\): \(|\operatorname{Tr} A|+\|A\|_{\rm HS}^2=O(N^{1-c})\) (the Hilbert--Schmidt bound uses the stochastic row sums), and \(|\operatorname{Tr}(A')^k|\le\rho^{k-2}\|A\|_{\rm HS}^2\) for \(k\ge2\). The convergent determinant logarithm series bounds \(|\log|\det(I-A')||\) by \(O(N^{1-c})\), proving the endpoint rate. For \(\eta=1\), simplicity of the original spectrum identifies the centered stationary projector compression as \(H_c H_c^*\); the whole complementary product of adjoint eigenvalues gives \(\det'(I-Q)=\prod_{a<b}|\lambda_a-\lambda_b|^2=|\operatorname{Disc}U_N|\). Sylvester and (4) yield (5).

For the explicit TRACE-795 comparison put \(D_N=N\log N-\log|\operatorname{Disc}U_N|\) and \(D_N^{\rm ext}=N\log N-\log|\det'(I-W)|\) at \(\eta=1\). Their normalized difference tends to zero, so \(V_N\le1152 D_N/N\) transfers with additive \(O(1/\log N)\); \(D_N^{\rm ext}/N=o(1)\) would force a vanishing band and a strict limsup below \(1/432\) would force a strict deficit from \(8/3\). No such estimate of the actual exterior deficit is asserted. The scalar excluded in \(Q\) costs \(O(1/N)\) at canonical normalization.

## Exact sharp-count interlacing and quantitative local and signed transfer

Write \(E=\ker(I-V)\), \(E'=\ker(I-W)\) and let \(J:y\mapsto(0,y)\) on \((E')^\perp\). This is an isometry into \(E^\perp\), by the stationary graph correspondence; its codimension there is exactly \(d\). On these nonstationary spaces put
\[
 H_Y=-i\left[2((I-Y)|_{\ker(I-Y)^\perp})^{-1}-I\right].
\]
For \(v\in(E')^\perp\), let \(u=((I-W)|_{(E')^\perp})^{-1}v\). The exact block identity \((I-V)(Xu,u)=(0,v)\), followed by projection onto \(E^\perp\), proves \(H_W=J^*H_VJ\); testing against \(J y\) removes the stationary projection. The Hermitian spectral parameter is \(\cot(\theta/2)\) for eigenvalue \(e^{i\theta}\), \(0<\theta<2\pi\). By finite-dimensional min-max interlacing, for \(0<t<\pi\) the two sharp count deficits
\[
 D_+(t)=n_V((0,t])-n_W((0,t]),\qquad
 D_-(t)=n_V([-t,0))-n_W([-t,0))
\]
both lie between zero and \(d\) (including boundary eigenvalues via the closed half-line min-max rule). The central atom is identical. Choose a branch of angles with the antipodal point counted just once, and integrate the even scalar radial Poisson kernel \(p_r(t)=(1-r^2)/|1-re^{it}|^2\), decreasing on \([0,\pi]\). Stieltjes integration by parts gives exactly
\[
 h\bigl(\operatorname{Tr}K_V(r)-\operatorname{Tr}K_W(r)\bigr)
 =dh p_r(\pi)+\int_0^\pi h(-p_r'(t))(D_+(t)+D_-(t))\,dt\ge0. \tag{10}
\]
The central multiplicities cancel and the total remaining dimensional difference is \(d\), regardless of the antipodal endpoint convention. With \(r=1-1/T\), \(h=1/T\), the factor \(-h p_r'(u/T)/T\) has a positive lower bound depending on fixed \(b>0\) on \(b/2\le u\le b\) for sufficiently large \(T\); directly it converges uniformly there to \(4u/(1+u^2)^2\). Combine the improved radial estimate and (10) to obtain
\[
 \frac1N\int_{b/2}^b [D_+(u/T)+D_-(u/T)]\,du
 \le C_b\left(\frac1{\log N}+\frac1T\right).
\]
Rescaling \(u=2^{-j}v\), applying this to \(2^j T\), and summing the geometric factors yields the same bound on \([0,b]\). Hence (3) holds for every compactly supported Lipschitz \(g\), uniformly for bounded support and Lipschitz constant, by integration of its almost-everywhere derivative against the two deficits; the atom term cancels. Sharp central counts differ by \(o(N)\) on each fixed bounded interval of scaled radii off a set of vanishing Lebesgue measure (which may depend on the carrier) whenever \(T\to\infty\) with \(N\). For bounded \(T\) where the support wraps, the periodized test has total variation at most that of \(g\) over the line; interlacing and integration by parts give \(O_g(d/N)\), absorbed by the displayed estimate because \(T\) is then bounded in terms of the support. Nothing asserts pointwise \(o(N)\) at a prescribed discontinuous boundary or an actual \(O(N)\) count.

For the full signed band let \(\psi_T(x)=T^{-1}\sum_{m\ge1}w(m/T)e^{imx/T}\). Two discrete summations by parts give \(|\psi_T'(x)|\le C_w/(1+x^2)\) for \(|x|\le\pi T\): the sampled values of \(tw(t)\) have absolute second-difference sum \(O(1/T)\), because its distributional second derivative is a finite measure. The same estimate for \(\psi_T\) holds by applying the result to \(w\), whose second derivative is also a finite measure since its support is a positive distance from zero. The normalized signed difference in (1) is the Stieltjes integral of \(\psi_T(T\theta)\) against the spectral-count difference divided by \(N\), with equal central atoms. Integrate the positive and negative halves by parts. The outer endpoints contribute \(O(T^{-2})\) since both deficits are at most \(d\). On \(0\le u\le2\) the integrated deficit bound above applies directly. On \(2^j\le u\le2^{j+1}\) use \(T_j=T/2^j\) and the corresponding bound on \(1\le v\le2\). This gives normalized integral of the deficit at most \(C 2^j((\log N)^{-1}+1/T_j)\) as long as \(T_j\) is larger than a fixed constant. Multiply by \(C2^{-2j}\) from the derivative, sum over \(j\le O(\log T)\), and bound the remaining far tail by \(d\) and the integrable derivative. The sum is \(O(1/\log N+\log(2+T)/T)\), proving (1). This derivation uses the positivity of the exact count interlacing, not a local count cap, and not a bound for the actual unweighted spectral law.
