# Actual protected two-clock parity projection and dimension-tower oscillation at fixed physical strength

**Registry:** BGS-TRACE-1799. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scoped fixed-clock analytic theorem (originally recorded 27 December 2026).** A true signed, coherently marked fixed-clock channel on N=41^n with physical tau=10^-80. It is not a new unmarked raw trace estimate, and not a Heisenberg-clock or local pinned BGS conclusion. Unlike the new first-clock gap of order tau, the oscillation margin below is independent of that tiny numerical scale; it concerns a coherent boundary-gauged projection, not the difference of two individual squared energies.

Use the exact original odd-comb fibre representatives $U_\xi$ of TRACE610(1), including their prescribed common global phase; each of the four characters is a physical compatible pin (up to the explicit scalar equivalence to shifted-symbol pins there). Write $\beta_X$ for the actual two-step rooted sector on $F_2=\operatorname{Fix}L^2$. For $c\in(\mathbb Z/2)^2$ define
\[
 S_c(N)=\sum_{X:\,(L^2-I)\widetilde X\equiv c\bmod2}\beta_X
       =\tfrac14\sum_{\xi\in(\mathbb Z/2)^2}(-1)^{\xi\cdot c}\operatorname{Tr}U_\xi^2 . \tag{1}
\]
This is the exact coherent Walsh projection of true complex traces (not their absolute values). The common phase cancels in $|S_c|^2$; arbitrary independent scalar rephasings of the four fibre representatives are not permitted in (1). Along $N=41^n$ as $n\to\infty$, at fixed physical coupling,
\[
 \begin{split}
 \left||S_{00}(N)|^2-\tfrac12[1-\cos(4\tau N)]\right|&<10^{-69}+O(N^{-1}),\\
 |S_{10}(N)|^2&<10^{-138}+O(N^{-1}).                    \tag{2}
 \end{split}
\]
In particular the literal tower admits the deterministic lower bound
\[
 \limsup_n |S_{00}(41^n)|^2-\liminf_n |S_{00}(41^n)|^2>9\cdot10^{-6}. \tag{3}
\]
The two other colors generally involve unprotected primitive actions and are not discarded or bounded by (2). No conclusion follows about the individual raw $|\operatorname{Tr}U_{00}^2|^2=|\sum_c S_c|^2$, joint local sine law, fourth moment, or actual canonical signed cancellation.

## Exact arithmetic selection of physical protected roots

Use the maintained exact two-step stationary expansion of TRACE487 (`physical_native_second_clock_dimension_dephasing.md`, equation (4), the action table and positive-amplitude bounds), in the same original integer plane convention as TRACE610. $L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}$; $L^2-I=\begin{pmatrix}16&-24\\-12&16\end{pmatrix}$. The 32 actual fixed sectors are labeled by the bare representatives $z=(i/4,j/8)$, $0\le i<4$, $0\le j<8$ and their continued stationary points. Winding integer $(L^2-I)z=(4i-3j,-3i+2j)$, thus **exact color $(j\bmod2,i\bmod2)$**. Continuation changes the points, not the integer sector label. Color (0,0) has i even, j even: exactly 8 protected roots on q=0 or 1/2, including four fixed repeats and four time starts of the two pure-line period-two cycles. Color (1,0) likewise has i even, j odd: all eight starts of the four mixed-line protected period-two cycles. Their kicks are fixed equilibria along both images, hence these actions are exactly affine in physical time; no moved unprotected point enters either projected trace. The other 16 roots are the eight unprotected period-two cycles. This is a true arithmetic parity selector at the fixed return, not a phase-selected threshold.

Each ordinary sector contributes $\zeta_N^2 b_z(t_*)\exp(2\pi i N B_z(t_*))+O(N^{-1})$, $t_*=\tau/(2\pi)$; TRACE487 gives the sectorwise positive amplitudes $|b_z(t_*)-1/\sqrt{32}|\le10^8|t_*|$ (fixed 32 sectors); the finite sum of errors is still $O(N^{-1})$. For protected q=0,j even, bare B is 0 for j=0,4 (the fixed repeats), and 1/4 for j=2,6 (pure-line primitive cycle). Their common kick sum is 9/5. For protected q=1/2,j even, bare B is 1/2 for repeats and 3/4 for the pure-line cycle, common kick sum -11/5. These residues and affine actions hold with the exact odd-comb signs. Let F_0,F_1 be the sums of the two amplitudes of the respective fixed-repeat roots, P_0,P_1 the sums of the two respective pure-line cycle roots. Then (1) gives
\[
 S_{00}=\zeta_N^2\left[(F_0+i^N P_0)e^{9i\tau N/5}
                  -(F_1+i^N P_1)e^{-11i\tau N/5}\right]+O(N^{-1}).\tag{4}
\]
There is no unknown unprotected primitive phase in this identity. All four positive coefficient sums differ from $2/\sqrt{32}=1/\sqrt8$ by at most $2\cdot10^8|t_*|$. Replacing them by that common comparison number therefore gives a trace error at most $8\cdot10^8|t_*|+O(N^{-1})$. For any odd N, $|(1+i^N)/\sqrt8|=1/2$, and the comparison squared energy is precisely $\frac12(1-\cos(4\tau N))$. All trace amplitudes here are bounded by 2 for large N; the squared comparison error is less than $10^{-69}+O(N^{-1})$ at the literal fixed $\tau$.

For color (1,0), all eight roots have the same kick sum -1/5, four bare B=13/16 and four B=5/16. Their relative bare phase is $e^{\pi iN}=-1$ for odd N. Thus their flat principal coefficients cancel exactly and their actual signed sum has modulus at most $8\cdot10^8|t_*|+O(N^{-1})$. Squaring gives $|S_{10}|^2<10^{-138}+O(N^{-1})$, proving (2). This cancellation does not select every zero-wrap run and does not imply cancellation in an arbitrary unprotected pool.

## Deterministic oscillation on the actual sparse tower

The sequence $y_n=\cos(4\tau41^n)$ obeys $y_{n+1}=T_{41}(y_n)$ exactly. The elementary Chebyshev omega-limit width proof in the independently audited first-clock companion applies identically to cosine: every fixed point of $T_{41}$ has $|T'_{41}|\ge41$, $\|T''_{41}\|_\infty\le41^2(41^2-1)/3=941360$. If the closed nonempty omega-limit K has diameter less than 1/50000, its spanning interval contains a fixed point by the endpoint sign test; derivative magnitude there and Lipschitz bound imply $|T'_{41}|>20$ throughout the interval, so $\operatorname{diam} T_{41}(K)>20\operatorname{diam}K$ unless K singleton. Invariance rules out positive smaller diameter. Singleton forces convergence to a repelling fixed point, which implies eventual equality to it. But $\cos(41\theta)=\cos\theta$ forces $\theta/(2\pi)$ rational, impossible for $\theta=4\tau41^n$ (nonzero rational tau and irrational pi). Therefore the cosine oscillation width is at least 1/50000. By (2), its affine transform $\frac12(1-y_n)$ has width at least 1/100000 and the actual squared projection loses at most $2\cdot10^{-69}$ in this bound. This proves (3). No normality/equidistribution of the actual action digits invoked.

**Dependencies and boundaries:** TRACE610 exact four-character identity; TRACE487 actual two-step principal sector table and uniform fixed-clock stationary error; independently audited first-clock companion's elementary Chebyshev width (same proof for cosine). The bound is about exact coherent four-fibre data and not a raw scalar pin recovery mechanism. It does not duplicate the dimension-Cesàro laws (which average all odd dimensions/progressions rather than the fixed 41 tower), first-clock gap, or algebraic exact half-character nonidentities. Finite tests should verify 32 bare sites and all projected color/action counts with rational arithmetic, the affine protected slopes, and the same exact Chebyshev derivative margin. Narrow Lean finite color/Hessian/coset identities can be checked separately; analytical stationary phase and omega-limit proof are not thereby formalized.
