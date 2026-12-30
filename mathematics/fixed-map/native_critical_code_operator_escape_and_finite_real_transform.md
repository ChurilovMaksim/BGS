# The true unequal-level critical code has an effective center unitary and simultaneous escape of every channel

**Physical result.** For the original odd levels \(N>M\) put \(K=N-M,\ D=NM,\ \eta=\sqrt{K/D}\), \(Q=U_N\otimes\bar U_M\).
Let \(P\) be the spectral range of the original (untwirled) positive relative Gaussian aperture at \(\gamma=\pi K/(2D)\) [TRACE2494, source 51685946]. Its rank is exactly \(K\) for all sufficiently large \(M\), uniformly in \(N\). There is an explicit unitary identification \(J:\mathbb C^K\to P\mathcal H\) and a single explicit unitary \(C_K\) on this whole even-dimensional logical space, independent of \(N,M\) apart from their difference. Put \(\Lambda=3+2\sqrt2\); \(\chi_{N,M}\) below is the exact relative bare scalar, not a phase redefinition. There are dimension-independent complex numbers \(b_j\), computed from the actual bare word, with
\[
 |b_j|^2={2\over\sqrt{2+\|S^j\|_F^2}},\qquad S=\begin{pmatrix}3&2\\4&3\end{pmatrix}.
\]
For every fixed integer \(j\ge1\) and fixed real kick \(\tau\), as \(M\to\infty\), uniformly over all positive even differences \(K\) and with no coprimality assumption,
\[
 \big\|J^*Q^jJ-\chi_{N,M}^{\,j}b_j C_K^j\big\|_{\rm op}
 \ \le\ {\lvert\tau\rvert\over2}\sum_{i=1}^j\sum_d |g_d|\sqrt3\pi |S^{-i}d|^2+o_j(1)
 \ \le\ 5000\lvert\tau\rvert\Lambda^{2j}+o_j(1). \tag{1}
\]
Here the coefficient sum is over the literal, corrected physical symbol and the little-oh may depend on fixed \(\tau,j\). The asymptotic is in the smaller level; no usable finite onset at an astronomical fixed clock is claimed.

At the literal \(\tau=10^{-80}\), **every singular value** of \(PQP\) on its entire \(K\)-dimensional range is within \(2\cdot10^{-75}+o(1)\) of \(10^{-1/4}\). In particular \(\|(PQP)^m|_{P\mathcal H}\|_{\rm op}\le0.57^m\) for every \(m\ge1\) when \(M\) is sufficiently large, and every unit \(\psi\in P\mathcal H\) has \(\|(Q-z)\psi\|\ge\sqrt{2(1-0.57)}\) for every \(|z|=1\). These last iteration bounds are **monitored**. Independently, the raw, *unmeasured* clock \(j=39\) satisfies
\[
 \limsup_{M\to\infty}\ \sup_{N>M,\ N,M\ {\rm odd}}\|P Q^{39}P\|_{\rm op}
 \ < 2\cdot10^{-15}. \tag{2}
\]
Thus every individual code vector, even one selected after inspecting the physical matrices, has return probability at most \(4\cdot10^{-30}+o(1)\) at this one clock. In contrast, the whole-mark long-clock theorem [TRACE2498, ed030a9a] controls the normalized HS trace in long windows, not the largest singular value. Neither result imposes a global gap on the full unitary, gives arbitrary long-clock operator decay, or evaluates the unmarked same-level pair limit. The approximation in (1) is not an exact spectral matching of individual physical eigenangles.

## 1. Exact signed finite-real sampling

We put \(e(x)=\exp(2\pi i x)\), \(\beta=N/M,\ \sigma=\sqrt{\beta/K}\), \(t_1=1/\sqrt{\beta K},\ t_2=\sigma\). On \(K\)-tuples \(\Phi=(\Phi_r)\) of Schwartz functions on the real line define
\[
 ({\cal S}\Phi)(j,k)=\sqrt\eta\sum_{d\equiv j-k\ (M)}
        \Phi_{d\bmod K}\big(\sigma(d-Kj/N)\big),\quad (j,k)\in\mathbb Z/N\times\mathbb Z/M. \tag{3}
\]
The twisted lift at \(j+N\) subtracts \(K\) from \(d\), so the output is periodic. We write \(S_\phi a={\cal S}(a\otimes\phi)\). There is **no claim of bounded sampling on all of** \(\mathbb C^K\otimes L^2(\mathbb R)\); all exact identities are on Schwartz space. With \(h(y)=2^{1/4}e^{-\pi y^2}\) (ordinary exponential), the all-level critical kernel of 51685946 §§1,4 is an exact positive multiple of \(S_hS_h^*\) for every gcd. For clarity write \(N=hb', M=ha'\) in the next two sentences only, where \(h=\gcd(N,M)\), \(\kappa=b'-a', L=ha'b'\). On simultaneous-shift orbit \((j,k)=(s+t,t)\), \(0\le s<h,\ t\bmod L\), the lifts \(d=s+Mv\) give the sampled argument \((a's-\kappa t+Lv)/\sqrt{\kappa L}\). The column \(r\) is supported on \(s=r\bmod h\), and \(v\equiv (a')^{-1}(r-s)/h\bmod\kappa\); this inverse exists since \((a',\kappa)=1\), without assuming \((h,\kappa)=1\). The resulting reflected periodized Hermite ground columns reproduce the exact critical kernel, reflection fixing the ground Gaussian.

For fixed Schwartz profiles \(\phi,\psi\), including uniformly in compact Schwartz families and any fixed power \(A\), one has
\[
 S_\phi^* S_\psi=\langle\phi,\psi\rangle I_K+O_{\phi,\psi,A}(\eta^A)_{\rm op} . \tag{4}
\]
Indeed in each orbit the lifted centers in the rescaled argument differ by \(n/\eta\) for integer \(n=\rho-\rho'+\kappa z\), with one occurrence of each \(n\) across a matrix row (and similarly down a column). At the same lift the mesh-\(\eta\) sum of \(\bar\phi\psi\) differs from its integral by \(O_A(\eta^A)\) uniformly in the mesh origin, by Poisson summation. The remaining cross terms per lifted separation are \(O_A((1+|n|/\eta)^{-A-2})\): use rapid decay in both factors, assign half their decay to the separation by \(1+|n|/\eta\le(1+|y|)(1+|y+n/\eta|)\), and sum the remaining decay on the mesh with its factor \(\eta\). The Schur row/column bound proves (4) with **no dimension factor**. Compact Schwartz families give the same seminorm bounds uniformly. Since \(\eta^2\le 1/M\), \(J=S_h(S_h^*S_h)^{-1/2}\) identifies the full range \(P\) as stated.

Define \(W_K(u,l)a(r)=e(u(r+l/2)/K)a(r+l)\) with integral labels and ordinary half phases. This is well-defined also on even \(K\), and \(W_d^*=W_{-d}\). On the line put
\[
 V_d(t)\phi(y)=e(-ut(y+tl/2))\phi(y+tl),\qquad L_d=l\partial_y-2\pi i u y .
\]
This is a one-parameter unitary group with derivative \(V_d(t)L_d\) on Schwartz. Write the actual signed Hamiltonian \(H=N A_N\otimes I-M I\otimes\bar A_M\) as \(\sum g_d[N(W_N(d)\otimes I)-M(I\otimes W_{-M}(d))]\), where the negative signed Weyl has modulation \(e(u(k-l/2)/M)\), shift \(-l\), per TRACE2476. The coefficient conjugation on the second physical factor was absorbed by relabeling using reality of the corrected symbol. Direct substitution in (3) gives the **exact** identity
\[
 H{\cal S}={\cal S}\sum_d g_d W_K(d)\otimes\{N V_d(t_1)-M V_d(t_2)\}. \tag{5}
\]
In each term the input residue is \(d_{\rm pos}+l\bmod K\). Setting \(q=j/N,\ y=\sigma(d_{\rm pos}-Kq)\), the left physical test has \(q\mapsto q+l/N,\ y\mapsto y+t_1 l\), scalar \(e(u(q+l/(2N)))\); the right one has unchanged \(q,\ y\mapsto y+t_2l\), scalar \(e(u(q+(Kq-d_{\rm pos}-l/2)/M))\). In both, removing \(e(u(d_{\rm pos}+l/2)/K)\) leaves exactly the stated line phase. In particular swapping in an entrywise conjugate of the same shift label instead of the negative signed operator would be incorrect.

## 2. Exact metaplectic word and the bounded curvature remainder

For a level \(n\) let \(F_n v(j)=n^{-1/2}\sum_x e(jx/n)v(x)\) and \(D_n\) the word
\(F_n^2[F_n C_n(2)F_n^{-1}]C_n(2)[F_n C_n(2)F_n^{-1}]\), where \(C_n(c)v(j)=e(cj^2/(2n))v(j)\), \(c\) even. The *entire actual bare unitary*, including its scalar in \(U_n\), is \(\xi_nD_n\) by TRACE2481 §3 (equivalently ordinary Weyl covariance and finite irreducibility); put \(\chi_{N,M}=\xi_N\bar\xi_M\). The same word on the line using \(F^-\phi(y)=\int e(-yv)\phi(v)dv,\ C^-(c)\phi(y)=e(-c y^2/2)\phi(y)\) is denoted by \(\mu\). Exactly
\[
 (D_N\otimes\bar D_M){\cal S}={\cal S}(D_K\otimes\mu). \tag{6}
\]
The paired chirp follows from \(j^2/N-(j-d)^2/M=d^2/K-y^2\); for \(d=r\bmod K\) the center chirp equals that at \(r\), including even \(K\). For the paired Fourier kernel use the polarized equality \(jj'/N-(j-d)(j'-d')/M=dd'/K-yy'\). Fix one output lift \(d\), and an input residue \(r'\bmod K\). Summing all input positions with all their lifts means summing over \(j'=0,\ldots,N-1,\ d'=r'+Kz\); the \(k'\)-residue is then determined. Thus \(y'\) visits \(\sigma r'+\eta\mathbb Z\) each exactly once, since \(\sigma K/N=\eta\). Poisson summation sends the phased mesh sum to
\(\eta^{-1}\sum_{p\in\mathbb Z} e(p\sigma r'/\eta)(F^-\Phi_{r'})(y+p/\eta)\).
These are precisely all output lifts \(d+pM\) with centers \(r+pM\): \(\sigma M=1/\eta,\ \sigma/\eta=N/K\equiv M/K\bmod1,\ D^{-1/2}/\eta=K^{-1/2}\). Multiplying by the original center phase \(e(d r'/K)\) and summing proves the exact Fourier identity. For inverse factors compose with the Schwartz inverses and use finite unitarity, without ever inverting \({\cal S}\).

Let \(A_K=\sum g_d W_K(d)\) (Hermitian by reality) and put \(C_K=e^{i\tau K A_K}D_K\), distinguished from the elementary chirp with argument \(c\) above. This even-dimensional center model is defined by this formula, not assumed to be another native odd-level unitary. From
\(Nt_1=Mt_2,\ Nt_1(t_2-t_1)=1\), two fundamental-theorem integrations on Schwartz give, without any Taylor loss in \(N/K\),
\[
 N V_d(t_1)-M V_d(t_2)-K I
 =-\int_0^1\int_0^1 s\, V_d(s[t_1+v(t_2-t_1)])\,L_d^2\,dv\,ds . \tag{7}
\]
Indeed \(V_d(t)-I=t\int_0^1 V_d(st)L_d ds\); apply this also to the difference after cancellation of the first derivative. For \(M\ge3,\ K\ge2,\ t_2^2=1/K+1/M<1\). For each fixed \(\phi\), the profiles in (7) for all these \(t\) are in a compact Schwartz family and their line norms are exactly \(\|L_d^2\phi\|_2\). Equations (4),(5),(7) therefore imply
\[
 \|H S_\phi-S_\phi K A_K\|_{\rm op}
 \le\tfrac12\sum_d |g_d|\|L_d^2\phi\|_2+o_\phi(1).
\]
The unitary \(W_K(d)\) contributes no dimension factor. Ordinary rectangular Duhamel followed by the two unitarities yields the same bound times \(|\tau|\) for \(e^{i\tau H}S_\phi-S_\phi e^{i\tau K A_K}\). The large constant \(K\) in the scalar center kick has been kept to *all* orders.

## 3. Simultaneous raw return and numerical constant

By (6) the physical bare word takes \(S_\phi a\) exactly to \(\chi_{N,M} S_{\mu\phi}D_K a\). Iterating the preceding Duhamel comparison by telescoping in the original physical Hilbert norm (not after projecting) gives
\[
 \|Q^j S_h-\chi_{N,M}^{\,j} S_{\mu^j h} C_K^j\|_{\rm op}
 \le \tfrac{|\tau|}2\sum_{i=1}^j\sum_d |g_d|\,\|L_d^2\mu^i h\|_2+o_j(1).
\]
Apply \(J^*\) and (4) and replace \(S_h\) by \(J=S_h+o(1)\), yielding (1) with \(b_j=\langle h,\mu^j h\rangle\).

For full normalization: the line Fourier and chirp give by direct conjugation \(\mu V_d(t)\mu^{-1}=V_{S d}(t)\), since the individual label transformations are \((u,l)\mapsto(-l,u),(u,l)\mapsto(u-cl,l)\), respectively. The ground characteristic function computed by a real Gaussian integral is \(\langle h,V_d(t)h\rangle=\exp(-\pi |d|^2 t^2/2)\); its fourth derivative at zero gives \(\|L_d^2 h\|_2=\sqrt3\pi|d|^2\). Thus the displayed curvature sum is exact in its per-label factors. To evaluate \(|b_j|\) use the elementary line identity
\(\int_{\mathbb R^2}\overline{\langle f,V_d(1)f\rangle}\langle g,V_d(1)g\rangle\,dd=|\langle f,g\rangle|^2\): Plancherel in \(u\) at each shift \(l\) gives the integral of \(\overline{f(y+l)}f(y)g(y+l)\overline{g(y)}\) over \(y,l\), which factors. With \(f=h,g=\mu^jh\) the Gaussian integral is \(2/\sqrt{\det(I+S^{-j\,T}S^{-j})}\); determinant one in dimension two gives the expression in the theorem. In particular \(b_1\) has modulus \(10^{-1/4}\).

For quantitative transparency, \(\sum_d |g_d|<4,\ |d|^2\le82\) directly from the actual finite coefficient list in TRACE2476 (one may bound absolute values by the sum of absolute real and imaginary parts there). The symmetric similarity \({\rm diag}(1,\sqrt2)^{-1} S\,{\rm diag}(1,\sqrt2)=\left(\begin{smallmatrix}3&2\sqrt2\\2\sqrt2&3\end{smallmatrix}\right)\) gives \(\|S^{\pm i}\|\le\sqrt2\,\Lambda^i\), certainly \(\le2\Lambda^i\). Summing the resulting geometric series, \((1/2)\cdot4\sqrt3\pi\cdot82\cdot4/(1-\Lambda^{-2})<5000\), as claimed. Also \(|b_j|\le\sqrt{2}\Lambda^{-j/2}\), since the larger singular value of \(S^j\) dominates its spectral radius. For \(j=39\), \(\sqrt2\Lambda^{-39/2}<1.67\cdot10^{-15}\), \(5000\cdot10^{-80}\Lambda^{78}<2.59\cdot10^{-17}\), proving (2). Whole-code singular perturbation by an operator of norm \(\epsilon\) moves every singular value by at most \(\epsilon\) (min-max). One-step monitored powers and the residual estimate then follow by contraction submultiplicativity and \(|\langle \psi,Q\psi\rangle|\le\|PQP\|\). They must not be used to replace \(PQ^jP\) by \((PQP)^j\).

**Dependencies and boundary.** TRACE2476 (exact signed symbols, bare physical scalar), TRACE2481 §1–3, fcd09f39... (odd-level sampled shifts and bare finite word), and TRACE2494, 51685946... (all-gcd exact critical spectral factorization). TRACE2498 is a comparison, not an input. The exact finite-real factorization, dimension-free quadratic-remainder comparison, *largest* singular return and entire simultaneous band are the present statements. The finite source-space sampler need not extend boundedly to the completed oscillator space; there is no decoded center for arbitrary states of the whole signed tensor product. The output is not the fixed-\(\tau\) BGS/Sine2 universality law.
