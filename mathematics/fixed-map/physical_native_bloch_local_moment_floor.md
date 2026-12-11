# A positive higher-moment floor in each shrinking compatible-twist rectangle

**BGS-TRACE-523 (scoped).**

Use the [actual equivariant moments and cover](physical_native_bloch_higher_moment_floor.md). Fix \(r\ge1\), \(\epsilon>0\), and \(0<\gamma<\epsilon/2\). At \(M=\lceil N^{2r+\epsilon}\rceil\) set \(q_m=\tfrac2M(1-m/(M+1))\). Uniformly over axis-parallel twist rectangles \(I\subset\mathbb T^2\) whose two side lengths are at least \(N^{-\gamma}\),
\[
 \liminf_{N\to\infty\text{ odd}}\ \inf_I\
 \frac{1}{|I|}\sum_{m=N}^{M}\frac{q_m}{|\Theta_m|}
       \sum_{\theta\in I\cap\Theta_m}|\operatorname{Tr} V_{\theta,m}|^{2r}\ \ge r!.              \tag{1}
\]
Here \(|I|\) is Haar area. In the case \(r=2\) one also has a genuine local time-averaged fluctuation bound:
\[
 \liminf_{N\to\infty\text{ odd}}\ \inf_I\
 \frac{1}{|I|}\sum_{m=N}^{M}\frac{q_m}{|\Theta_m|}
       \sum_{\theta\in I\cap\Theta_m} (|\operatorname{Tr} V_{\theta,m}|^2-1)^2\ \ge1.         \tag{2}
\]
The same conclusions hold with \(|I|\) replaced by \(\sum_{m=N}^M q_m |I\cap\Theta_m|/|\Theta_m|\), asymptotically equivalent uniformly. These are positive conditional statistics over *many* twists and a long clock range, including for rectangles centered at zero. They are not lower bounds at a point or on the Heisenberg band alone, and do not assert equality with the Haar moments.

## A prescribed nonnegative test at the orbit's starting point

For real nonnegative trigonometric-polynomial \(h(\theta)\) with frequencies \(\|n\|_\infty\le b\), write \(Hf(x)=h(Nx)f(x)\), \(a_{r,h}(m)=|\Theta_m|^{-1}\sum h(\theta)|\operatorname{Tr} V_{\theta,m}|^{2r}\). The multiplication \(H\) respects equivariance. Use the Fourier projector \(P_K\) from the parent proof. On its range the positive matrix \(P_K H P_K\) has trace \(D_K\int h\), since each equivariant Fourier basis vector has constant pointwise squared norm. The positive time kernel \(\mathcal F_M(L)\) dominates \((M+1)P_{\rm perm}\) on the entire Hilbert space, with \(P_{\rm perm}\) projecting onto the \(r!\)-dimensional constant permutation span (\(N\ge r\)). Consequently
\[
 \operatorname{Tr}(P_K H P_K\mathcal F_M(L))\ge (M+1)r!\int h .                       \tag{3}
\]
This does not require \(H\) or \(P_K\) to commute with \(L\). It follows by tracing against a positive finite-rank matrix and using \(P_K p=p\), \(\langle p,Hp\rangle=\int h\) for each orthonormal constant invariant \(p\).

The positive-clock term becomes the correctly weighted periodic trace by a slightly enlarged aperture. For a degree-\(J\) Taylor step, a diagonal Fourier path returning through multiplication by one Fourier mode of \(h(Nx)\) has
\(v_{j+1}=Tv_j+n_j\), \(\|n_j\|_\infty\le9J\), and \(v_m=v_0-Nn\), \(\|n\|_\infty\le b\). Add \(Nn\) to the last forcing to make the positions \(v_0,\ldots,v_{m-1}\) an ordinary periodic path. The stable/unstable Dirichlet bound of the parent proof bounds all these positions, and the unrepaired \(v_m\), by \(K=20(J+Nb+1)\). Therefore inserting both end projections around \(H\) loses no term in the polynomial flat trace (4)–(5) there. No cost from the frequency at the base is silently dropped. Direct telescoping as before yields
\[
 |\operatorname{Tr}_{\mathcal H}(P_K H P_K L^m)-a_{r,h}(m)|
 \le \|h\|_\infty (D_K+N^{2r})m\delta(1+\delta)^{m-1}.
\]
For any fixed \(A\ge1\), let \(Y=(M+1)(N+1)(b+1)+2\). Take an even \(J=O_{r,A}(1+|\tau|N+\log Y)\) large enough for \(\delta\le2^{-J}\) and the displayed error to be \(\le\|h\|_\infty Y^{-A}\) uniformly to \(m=M\). This follows from \(D_K\le C N^{2r-2}(J+Nb+1)^2\), \(J^2\le2^{J/2}\), and arbitrarily increasing the coefficient of \(\log Y\). Thus (3) implies
\[
 \sum_{m=1}^M q_m a_{r,h}(m)
 \ge \left(\frac{M+1}M r!-\frac{D_K}{M}\right)\int h-\|h\|_\infty Y^{-A}.          \tag{4}
\]
The rank loss here is multiplied by the area of the test; an additive loss independent of that area would give an unnecessarily weaker scale.

## True sharp rectangles, including the late-clock restriction

For (1) use bandwidth \(b=\lceil N^\gamma(\log N)^3\rceil\), and the [positive powered-Fejér kernel](physical_native_bloch_near_grid_energy.md) at power \(s=\lceil c\log N\rceil\), \(\ell=\lfloor b/s\rfloor\), \(\Delta=5/\ell=o(N^{-\gamma})\) in each coordinate. With \(c\) as large as required, its normalized two-dimensional tail beyond the centered \(\Delta\)-square is \(t=O(e^{-4s})\). Trim each nonfull side of \(I\) by \(\Delta\) at both ends, and convolve its indicator with this kernel, obtaining a nonnegative real polynomial \(0\le h\le1\). Its mean is the trimmed area \((1-o(1))|I|\) uniformly, and \(h\le\mathbf1_I+t\). From the [true first-moment bound](physical_native_bloch_near_grid_energy.md) and \(|\operatorname{Tr}V|\le N\) one has \(a_r(m)\le C N^{2r-2}\) uniformly at every positive clock. Consequently the tail allowance \(ta_r(m)\) is \(o(|I|)\), shrinking the smoothed test does not erase its mass, and excluding \(m<N\) costs \(O(N^{2r-1}/M)=o(|I|)\). Choose \(A\) so \(Y^{-A}=o(N^{-2\gamma})\). Finally \(D_K/M=O_{r,A}(N^{2\gamma-\epsilon}(\log N)^6+o(1))=o(1)\), proving (1).

For every individual \(m\ge N\), the near-grid theorem for the counting and first-energy measures gives \(|I\cap\Theta_m|/|\Theta_m|=(1+o(1))|I|\) and \(a_{1,\mathbf1_I}(m)=(1+o(1))|I|\), uniformly for the present rectangles and for all \(m\ge N\): their minimum width divided by \(mNe^{-4m/5}\) tends to infinity uniformly. The sum of \(q_m\) over \(m\ge N\) tends to one. Expanding \((|\operatorname{Tr}V|^2-1)^2\) and inserting (1) with \(r=2\) proves (2) and the alternative normalization. Finite tests guard the [weighted aperture and boundary trace](../../computations/verification/replay_native_weighted_adaptive_cutoff.py); the uniform shrinking-window result is analytical.
