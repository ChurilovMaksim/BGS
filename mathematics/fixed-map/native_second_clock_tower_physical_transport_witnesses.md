# The native two-return crossover and large fixed-parameter 41-tower transport witnesses

All operators below are the literal odd zero-characteristic matrices. Write $U_N(t)=e^{iNtA_N}M_N$, $s=Nt$, and use the ordinary checkerboard Weyl symbol $g$ of the actual $A_N$. If $d_{\rm rot}$ denotes mean unfolded geodesic transport minimized over one rigid rotation and all couplings, then at $t=10^{-80}$ the actual individual level $N=41^{51}$ satisfies
$$
 2.361<|\operatorname{Tr}U_N(t)^2|<2.363,\qquad
 d_{\rm rot}(U_N(t),M_N)>.108.                                             \tag{1}
$$
This holds without diagonalizing an 83-digit matrix. More generally the following is an individual-dimension complex-amplitude theorem at growing $s$, not a dimension average. Put $X=1+4|s|$, $D=2\cdot10^{13} X^5/N^2$. If $D\le1$, then
$$
 \left|\frac{\operatorname{Tr}U_N(t)^2}{\operatorname{Tr}M_N^2}
                   -Z_{\nu}(s)\right|\le 10^{14}X^6/N,\qquad
 \nu=-N^{-1}\pmod {16}.                                                   \tag{2}
$$
Thus the crossover function is exact in the limit even at varying $s=o(N^{1/6})$ and arbitrary odd $N$. The exponentially large physical examples below are *finite*, and (2) is not uniform as $N\to\infty$ at fixed nonzero $t$. TRACE487 already gives the native 32-sector stationary expansion and the first and second dimension-averaged dephasing scales. In particular its action and amplitude expansions yield, without a numerical global error constant, the same flat linear-action approximation when $s=o(\sqrt N)$, a wider qualitative regime than the simple bound (2). TRACE508--509 refine the fixed-coupling dimension-Cesàro law at bounded resolution. Here the new content is the elementary signed modular multiplier with a fully explicit error and its certified, individual physical tower and band decisions; no priority is claimed for the qualitative crossover. No claim concerns the value of the uncensored full Heisenberg-time statistic or microscopic Sine convergence.

**The finite sum.** Set $P(a,b)=3(2b^2-a^2)$ and define the 16-periodic multiplier and its inverse evaluation weights
$$
 \phi_\nu(a,b)=(-1)^{ab}e^{2\pi i\nu P(a,b)/16},\qquad
 c_{xy}=\frac1{256}\sum_{a,b\bmod16}\phi_\nu(a,b)e^{-2\pi i(bx+ay)/16}.
$$
With $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$, $z=(x,y)/16$, the crossover in (2) is
$$
 Z_\nu(s)=\sum_{x,y\bmod16}c_{xy}\exp\big(i s[g(z)+g(Sz)]\big).        \tag{3}
$$
For absolute precision the checkerboard, rather than raw-midpoint, input here is
$$
 g(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100
       +r(q+1/2)(-3\cos(2\pi p)+4\sin(2\pi p))/500-1/10,
 \qquad r(q)=(1-\cos(14\pi q))(1+\cos(2\pi q)).
$$
The Fourier Wiener norm of $g$ is $<2$: the three terms involving $r$ have upper bounds $4/10,4/100,4/100$ (the last sinusoid has Wiener norm $5$ before division by $500$). The constant contributes $1/10$. Each of $g,g_1=g\circ S$ is real with Wiener norm $<2$, supported in $|k|_\infty\le40$ since $g$ is supported in $|k_q|\le9,|k_p|\le1$.

**An exact phase with no unproved finite-field estimate.** In shift--frequency order $v=(a,b)$ the actual raw modular labels obey $T_vT_w=e_N(\omega(v,w)/2)T_{v+w}$, $M_NT_vM_N^*=T_{Sv}$, $\omega(v,w)=v_1w_2-v_2w_1$, $e_N(j)=e^{2\pi i j/N}$. The determinant of $I-S^2$ is $-32$, invertible at every odd $N$. Hence $|\operatorname{Tr}M_N^2|^2=\operatorname{Tr}_{\mathrm{End}}\mathrm{Ad}(M_N^2)=1$ by the permutation of the raw basis. Conjugate $M_N^2$ by $T_w$ with $w=(I-S^2)^{-1}v$, where the two rows of the inverse are $(1/2,-3/4)$ and $(-3/8,1/2)$. Invariance of trace gives the normalized trace against $T_v$ as $e_N(\omega(w,S^2w)/2)=e_N(P(v)/16)$, using modular inverses. Writing $16\bar{16}=1+qN$, $q\equiv\nu\pmod {16}$, proves the following *integer-label* identity including all seams:
$$
 \frac{\operatorname{Tr}(W_{a,b}M_N^2)}{\operatorname{Tr}M_N^2}
 =\phi_\nu(a,b)\exp(2\pi i P(a,b)/(16N)),\qquad W_{a,b}=(-1)^{ab}T_{a,b}.\tag{4}
$$
In particular all these readouts have absolute value exactly one. A position--momentum Fourier character $e^{2\pi i(bq+ap)}$ maps to $W_{a,b}$ and $M_N A_NM_N^*=\mathrm{Op}_N(g_1)$, with no affine error because $S=I\pmod 2$.

**Polynomial, not exponential, error at growing $s$.** For Fourier indices put $m_d(f)=\sum_{k\ne0}|k|_\infty^d|\widehat f_k|$. If $h$ is real with Fourier norm at most $4$ and support radius $40$, then, for $d=1,2$ and $H=e^{iuh}$,
$$
 m_d(H)\le5(d+2)!40^{d+2}(1+4|u|)^{d+2}.                             \tag{5}
$$
Indeed $\sum_{k\ne0}|k|_\infty^{-4}=8\sum_{j\ge1}j^{-3}<12$. Apply Cauchy--Schwarz and Parseval to each of the two pure coordinate derivatives of order $l=d+2$, in units $(2\pi i)^{-1}$. Each derivative has sup norm at most $l!40^l(1+4|u|)^l$ by the derivative partition formula, the Fourier support, and $|H|=1$. The square root of the sum of their squared $L^2$ norms bounds the weighted Fourier norm required by Cauchy--Schwarz.

For $h=g$ or $g_1$ compare the actual unitary $Q_h=e^{is\mathrm{Op}_N(h)}$ to $B_h=\mathrm{Op}_N(e^{ish})$. Ordinary Weyl multiplication has phase $\exp(\pm i\pi\omega/N)$, where the orientation sign depends only on the chosen coordinate order; use the same sign in its linear term. In $h\#e^{iuh}-h e^{iuh}$ that entire linear term vanishes because $\{h,e^{iuh}\}=0$. The elementary real exponential Taylor estimate and $|\omega(k,l)|\le2|k|_\infty |l|_\infty$ bound the remaining operator-norm residual by
$$
 (2\pi^2/N^2)m_2(h)m_2(e^{iuh}).
$$
All bounds are on absolutely summable *integer* labels before aliasing, so remain valid afterward. Since $m_2(h)\le3200$, integrate the true unitary Duhamel equation, using (5) and $|s|\le X/4$, to get $\|Q_h-B_h\|_{\rm op}\le D$. In $U_N(t)^2=Q_gQ_{g_1}M_N^2$, replacement by $B_gB_{g_1}$ changes its normalized-by-$\operatorname{Tr}M_N^2$ ordinary trace by at most $N(2D+D^2)\le3ND$.

Now use (4), not the crude operator trace factor $N$, on the product defect. Replacing $B_gB_{g_1}$ by $\mathrm{Op}_N(e^{is(g+g_1)})$ costs at most $(2\pi/N)m_1(e^{isg})m_1(e^{isg_1})$. Replacing the varying factor in (4) by one then costs at most $(3\pi/4N)m_2(e^{is(g+g_1)})$, because $|P(k)|\le6|k|_\infty^2$. The remaining Fourier multiplier is exactly the finite evaluation (3) by character orthogonality. Since $2\pi(30\cdot40^3)^2<2.4\cdot10^{13}$ and $(3\pi/4)120\cdot40^4<10^9$, the three costs are bounded by the right side of (2).

**Exact physical decisions.** In order $n=49,50,\ldots,57$, $N=41^n$, $t=10^{-80}$, the exact integer interval certificate encloses $1000|\operatorname{Tr}U_N(t)^2|$ between the following respective pairs:
$$
 (1154,1156),\ (1196,1198),\ (2361,2363),\ (1729,1732),\ (638,641),
 \ (1451,1454),\ (2186,2189),\ (1471,1474),\ (758,763).                        \tag{6}
$$
For a reproducible certificate use $10^{-64}$ outward integer interval operations, $\pi=16\arctan(1/5)-4\arctan(1/239)$ and its alternating-series bounds. Reduce each phase modulo the resulting $2\pi$ interval to absolute value $<4$, approximate its real and imaginary exponential by the Taylor polynomial of degree 120, and add $4^{121}/121!<10^{-64}$ in both directions. The exact modulo-16 counts evaluate the finite Fourier weights without approximating any large matrix. For each row add the exact rational $10^{14}X^6/N$ to the amplitude enclosure; the largest such error among the nine is $<.00181$ (last row).

For any unitary pair, by the circle chord Lipschitz bound and phase invariance, the absolute difference of their $m$-th unnormalized trace moduli is at most $2\pi m d_{\rm rot}$. Apply at $m=2$, using $|\operatorname{Tr}M_N^2|=1$, to deduce (1). There is also a whole fixed-parameter band: for every $N\equiv9\pmod {16}$ with $|N-41^{51}|\le10^{77}$ one has $d_{\rm rot}(U_N(10^{-80}),M_N)>.103$. Indeed $\sum|c_{xy}|\le16$ by finite Parseval and Cauchy--Schwarz, so $|Z_\nu'|\le64$. Here the change in $s$ is at most $.001$, the error of (2) at both endpoints is less than $10^{-49}$, and $(2.361-.064-1-2\cdot10^{-49})/(4\pi)>.103$. This preasymptotic obstruction concerns a transport coupling to the *arithmetic bare spectrum*; it is not a disproof of the physical BGS conjecture.
