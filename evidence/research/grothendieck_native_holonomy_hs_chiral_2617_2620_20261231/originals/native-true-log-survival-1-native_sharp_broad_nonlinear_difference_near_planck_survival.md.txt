# Exact broad two-tape spectral separation and near-Planck nonlinear difference localization throughout actual survivors

**Native scope and result.** Retain the genuine literal map on the $41$-power tower, Q=Ad U, the mixed-sign two-leg ordinary hard Weyl projector $P_t$ of TRACE1972 with full fixed broad radius $4096\tau N$ and any genuine moving center track $y_{t+j}=L^j y_t$ in physical torus coordinates. Additional orthogonal Weyl-submasks preserving flags are harmless. On a truly surviving trajectory $X_{t+1}=P_{t+1}(Q\otimes Q)X_t$, $X_0\in\operatorname{ran}P_0$, $\|X_0\|=1$, put $D=1-\|X_h\|^2$. No recurrence, third leg, or reduced-width hypothesis is imposed. Let $u_{H,a}=H(z_a)-H(z_a')$ be the true nonlinear chord on leg a in the consistent reflected coordinates and $v_t=u_{H,2}-u_{H,1}-y_t$. Let $b=(1+10^{-70})^{-1}$ and $J=\lfloor\tfrac12\log_\lambda N\rfloor$, $\lambda=3+2\sqrt2$. Then
\[
 \boxed{\sum_{J\le t\le h-J}\langle\mathcal A(\operatorname{dist}_\infty(v_t,0)^2)X_t,X_t\rangle
      \le C\{D+h\log(2N)N^{1-2b}\}.}\tag{1}
\]
Here $\mathcal A$ is the product **positive** coherent quantization and distances cyclic in physical coordinates. For $h\asymp N$ with terminal survival bounded below, the averaged RMS nonlinear difference is $O(N^{1/2-b}\sqrt{\log N})$, almost Planck scale, although the actual ordinary aperture remains of fixed physical width. This is not a hard statement about the ordinary raw differences: $H$ is nonlinear and need not be differentiable. Moreover for the actual mixed holonomy $M_k=R_k^{-1}\otimes R_k$, $R_k=\operatorname{Ad}W_k$, each integer winding k obeys
\[
 \sum_{t=J}^{h-J}\|(M_k-e(k\cdot y_t))X_t\|^2
 \le C\big[(1+|k|)^2(D+h\log(2N)N^{1-2b})+h|k|^4/N^2\big]. \tag{2}
\]
If desired an additional signed time shift $q$ of the winding, $k'=B^{-q}k$, on the interior common to both time ranges incurs only $C q^2D$ in the summed squared bound (and the corresponding exact moving-center phases); here $B=L^{-T}$. In particular defects vanish in average through *all* subcritical polynomial k and any elongated shift $|q|\le N^{1/2-\epsilon}$ on proportional h, for any fixed $\epsilon>0$. No higher-degree gap, total signed half-clock trace vanishing, or native BGS convergence is asserted.

## 1. A direct spectral projection separation, independent of symbol comparison

For unitaries U,V on any finite Hilbert space, with $\|U-V\|\le\epsilon$, let P be any orthogonal projection whose range lies in $\{|V-1|\le r_0\}$, let $g(V)$ be a smooth circle function equal to one there and supported where $|V-1|\le r_1$, $r_1>r_0$, and $Q_R=1_{\{|U-1|\ge R\}}$ for $R>r_1+\epsilon$. Exactly
\[
 (R-r_1-\epsilon)\|Q_R g(V)\|\le\|[U,g(V)]\|. \tag{3}
\]
Indeed X=$Q_Rg(V)$ has $X=XE$ for E the spectral projection $|V-1|\le r_1$, and $Q_R$ reduces U. Thus
\[
 (U-I)X=X(V-I)+X(U-V)+Q_R[U,g(V)].
\]
On the left U-I has smallest modulus at least R on range $Q_R$, so its product norm is at least R||X||. The first term has norm $\le r_1||X||$ and the second $\le\epsilon||X||$. This proves (3), including $\|Q_R P\|\le\|Q_Rg(V)\|$. For $g$ smooth, $\|[U,g(V)]\|\le(\sum_n |n||\widehat g(n)|)\|[U,V]\|$ by the signed unitary-power telescopes. No comparison of noncommuting spectral projections by pointwise order is used.

Apply (3) at each date to $U=e(-e_i\cdot y_t)M_{e_i}$ and $V=e(-e_i\cdot y_t)(D_{e_i}^{-1}\otimes D_{e_i})$, where $D_l$ denotes the ordinary Weyl-character adjoint (fixed physical rotation/sign convention). In the actual ordinary hard aperture V is within chord distance $r_0=10^{-3}$ of one on the range: its displacement in normalized physical coordinates is $\le4096\sqrt2\tau$ as in f91f8c4. For fixed axis $e_i$, actual $W_{e_i}$ is within $C\tau$ of the closing ordinary Weyl up to scalar (the exact stable/unstable relative product bounds). The bound is small enough that $\epsilon<1/100$ here: each relative error before the geometric sum is bounded by $2\pi\tau |d|\sum_k |k|\,|g_k|$ with fixed Fourier support $|k|_\infty\le9$, ordinary finite coefficient absolute sum less than 10, fixed coordinate matrices and adapted projections of norm less than 100, and geometric sum less than 2. Thus even a conservative $10^9\tau$ bound after the four balanced legs is valid. TRACE1290 equation (21), as explicitly quoted in TRACE1551 §1 input 2, gives $\|[W_l,T]\|\le C |l| N^{-b}$ for each primitive fixed axis ordinary Weyl T. Consequently $\|[U,V]\|\le C N^{-b}$ by separate-leg unitary telescope; inversion and common scalar phases preserve this estimate. Choose $r_1=1/10,R=1/5$. Select a fixed smooth real circle function $0\le f\le1$, supported where $|z-1|\ge1/5$, equal to one where $|z-1|\ge1/4$. For each i and every actually retained X at a date,
\[
 \|f(e(-e_i\cdot y_t)M_{e_i})P_t\|\le C N^{-b}. \tag{4}
\]
This is the actual spectral tail of a unitary, not a symbol of an ordinary hard cutoff. The affine phase normalization leaves all constants uniform over tracks. Arbitrary unitary spectators do not change the estimates.

## 2. Strong coherent-analysis intertwining, including growing integer frequencies

Use the actual normalized coherent analysis isometry $J_1$, $J_1u=N^{-1/2}(\langle\psi_z,u\rangle)_z$, and $P_f=J_1J_1^*$ (this is a frame projection, distinct from the physical P_t). For $a_l=e(l\cdot H)$, with true global Hölder exponent b of H, the exact identity
\[
 J_1 W_l-M_{a_l}J_1
 =J_1(W_l-\mathcal A(a_l))+[P_f,M_{a_l}]J_1
\]
holds because $\mathcal A(a_l)=J_1^*M_{a_l}J_1$. The actual growing-winding operator comparison TRACE1293 (Mesoscopic holonomy characters theorem) bounds the first term by $C((1+|l|)N^{1/2-b}+|l|^2/N)$ for ALL integer l (the bound may exceed two). For the second term, the exact Gaussian frame bound is $|(P_f)_{zz'}|\le C N^{-1}e^{-cN\operatorname{dist}(z,z')^2}$; also $|a_l(z)-a_l(z')|\le C|l|\operatorname{dist}(z,z')^b$. Gaussian shell summation gives the same row and column bound $C|l|N^{-b/2}$ for the absolute commutator kernel. Thus its op norm obeys this bound by Schur. In total the strong analysis norm is bounded by
\[
 \varepsilon_l=C((1+|l|)N^{1/2-b}+|l|^2/N+|l|N^{-b/2}).\tag{5}
\]
This is different from averaging diagonal coherent errors: there is no dimension factor. The formula for inverse loop has the same error by multiplying on the left by $M_{\bar a_l}$ and on the right by $W_l^*$; conjugation gives the incoming factors. On the four physical endpoint product analysis J, a fixed tensor telescope shows $\|JM_l-M_{e(l\cdot (u_{H,2}-u_{H,1}))}J\|\le4\varepsilon_l$ in this convention. Multiplication by any scalar phase preserves it. A smooth circle spectral function f satisfies the corresponding strong norm bound $C_f\varepsilon_l$ for $J f(M_l)$ versus multiplication by $f(e(l\cdot(u_{H,2}-u_{H,1})))$: use its absolutely convergent Fourier series and signed unitary-power telescoping. This lifts the squared-error estimate to the actual product Husimi norm, rather than estimating a real-deficit expectation by a first-power Egorov error.

## 3. Weighted first exit with exact covariance all the way to half-Ehrenfest

A classical elementary inequality on the torus, for each J and v, is
\[
 \operatorname{dist}_\infty(v,0)^2\le C\left[\lambda^{-2J}+\sum_{|j|\le J}\lambda^{-2|j|}\sum_{i=1,2}|f(e(e_i\cdot L^j v))|^2\right]. \tag{6}
\]
For no exit from the sup $1/20$-ball in both directions, consecutive centered lifts track exactly because $(\|L\|_\infty+1)/20<1$, and decomposition into stable/unstable components bounds their central size by $C\lambda^{-J}$. At first absolute exit k≥1 use the same bound on the shorter block of radius k−1, while at its exit some coordinate has chord distance at least $2\sin(\pi/20)>1/4$, so f=1. The immediate exit case is trivial by bounded torus distance. This establishes (6) with fixed constants independent of J.

For actual X_t, apply (6) to its positive product coherent frame distribution. At lag j use $l=B^{-j}e_i$ so $l\cdot(u_{H,2}-u_{H,1}-y_t)=e_i\cdot L^j v_t$. By (5) and f spectral calculus, the $L^2$ norm of the f multiplier applied to $JX_t$ is at most
\[
 \|f(e(-e_i\cdot y_{t+j})M_{e_i})(Q\otimes Q)^j X_t\|+C_f\varepsilon_{B^{-j}e_i}.
\]
This is exact covariance, since $(Q\otimes Q)^{-j}M_{e_i}(Q\otimes Q)^j=M_{B^{-j}e_i}$ and $y_{t+j}=L^j y_t$. Use (4) at $X_{t+j}$ and the true signed-lag telescoping inequality
\[
 \|(Q\otimes Q)^j X_t-X_{t+j}\|^2\le |j|\sum_{s\text{ between the dates}}\|g_s\|^2,
 \quad g_s=(Q\otimes Q)X_s-X_{s+1},\quad \sum_s\|g_s\|^2=D.
\]
For j<0 use the inverse exact unitary and the same residuals. After squaring the preceding three-term estimate, summing (6) over interior t, and using that each residual appears in at most |j| intervals for fixed signed j, we obtain the upper bound
\[
 C\left[h\lambda^{-2J}+hN^{-2b}+D+h\sum_{|j|\le J}\lambda^{-2|j|}\varepsilon_{B^{-j}e_i}^2\right].
\]
The sum uses $|B^{-j}e_i|\le C\lambda^{|j|}$ and (5); it is at most $C((J+1)N^{1-2b}+\lambda^{2J}/N^2+(J+1)N^{-b})$. At $J=\lfloor\frac12\log_\lambda N\rfloor$, $\lambda^{-2J}=O(N^{-1})$, $\lambda^{2J}/N^2=O(N^{-1})$ and $N^{-b}\le N^{1-2b}$. This proves (1). For (2) compare using (5) directly with the multiplier $e(k\cdot v_t)-1$, whose absolute value is at most $C|k|\operatorname{dist}_\infty(v_t,0)$, and square in the frame. The stated signed-shift extension is the same exact covariance and temporal telescope, summed over t, costing $Cq^2D$ and restricting to common interior dates.

**Actual limitation.** This is a true stronger localization result for the full, uncolored/unrepeated k=2 broad monitor; it suppresses nonlinear-difference deviations of almost Planck size and gives simultaneous tests of all winding libraries in the stated corridor, with no union factor or independent narrow-calendar expansion. It still permits all-distinct nonpaired configurations satisfying the nonlinear chord equality; the actual structural conjugacy may be singular, so no classical Poisson-bracket nondegeneracy or local uncertainty lower bound has been silently inferred. The signed swap trace of the surviving dense nonpair sector has not been evaluated. Inputs are exact native homogeneous holonomy commutator (TRACE1290/1551), exact covariance, growing-holonomy character op comparison (TRACE1293), Gaussian coherent overlap, and direct hard monitor TRACE1972; the proof does not assume its unknown k=2 mixing rate or compare primitive sectors with any Gabor graph class.
