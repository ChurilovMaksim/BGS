# Actual two-sided free logarithmic uncertainty gate at a growing-rank nonpair quadruple

**Registry:** BGS-TRACE-1269.

**Theorem.** Keep the exact literal tensor map \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) and actual Green aperture \(P_G\) (centered total physical chord radius \(C_G\tau\), smaller than 1/1000). At the four distinct actual fixed points in native_high_rank_fixed_quadruple_logarithmic_moser_escape, write \(\mu=\mu_1>\mu_i>1\) for i=2,3,4. There are orthogonal projectors \(E_N\le P_G\), microlocalized uniformly at this nonpair quadruple, of rank at least \(c N^\epsilon\) for some fixed \(\epsilon>0\). There are integer \(L_N=\log(1/h)/(2\log\mu)+O(1)\), two fixed nonnegative integers J,J_0 independent of N, and a fixed \(c_0>0\) such that the exact two directional blocks
\[
 B_\nu=P_G Q_N^\nu P_G\cdots Q_N^\nu P_G Q_N^{\nu(L_N+J)}E_N,
       \qquad \nu=+1,-1
\]
(with precisely J_0 further one-step projections after the first endpoint) satisfy
\[
           \|B_+\psi\|^2+\|B_-\psi\|^2\le 2-c_0
           \quad(\psi\in E_N\mathcal H,\ \|\psi\|=1),
       \qquad
           \|B_+B_-^*\|\le(1-c_0/4)^{1/2}.              \tag{1}
\]
There are **no local or Green projections across either long logarithmic interior**; only the middle E_N and a fixed number of endpoint observations. The proof gives a constant loss independent of N, as opposed to the fully monitored, moving-localizer logarithmic loss. The gate is selected and does not assert capture of all tensor states or the full fourth moment.

## 1. Actual expansivity and finite endpoint escape on both leaf rays

The native hyperbolic map G in the physical state orientation is a fixed C^1-small perturbation of the bare cat (or its inverse), with derivative error \(O(\tau)\) in fixed adapted coordinates, and with the actual fixed points \(p_i\) and local multipliers as in the cited normal-form note. It admits the following explicit small expansivity radius about each fixed p. In centered torus lifts, assume all iterates of z remain within distance 1/100 of p (choose sup norm in physical turns, both positive and negative dates). Write their short real displacement vectors d_j. Their recurrence is \(d_{j+1}=L d_j+e_j\), where L is the bare integer cat/inverse and \(|e_j|\le C\tau|d_j|\). There is no extra lattice vector: \(\|L\|_\infty\le 7\), so the candidate lift and the centered output differ by an integer vector of norm <1. In the adapted stable/unstable decomposition of L, the unique bounded two-sided recurrence solves by geometric convolution:
\[
 d_{j,s}=\sum_{k\ge0}\lambda^{-k}P_s e_{j-1-k},\qquad
 d_{j,u}=-\sum_{k\ge0}\lambda^{-k-1}P_u e_{j+k},
\]
with \(5<\lambda<6\). This follows by iterating into the past or the future and letting the bounded boundary term tend to zero. Hence \(\sup|d_j|\le C'\tau\sup|d_j|\); the actual literal perturbation has \(C'\tau<1\) by the known finite Fourier generator derivative bound. Thus z=p. The same argument holds if G is the inverse orientation. Only this small fixed expansivity radius, not any quantitative Moser chart radius, is used below.

Use the exact analytic local symplectic charts \(\kappa_i(x,\xi)\) of the audited actual Moser theorem. Denote the global unstable axis parameterization of p_1 by \(\gamma_+(t)\) and its global stable parameterization by \(\gamma_-(t)\); locally these are \(\kappa_1(t,0)\), \(\kappa_1(0,t)\). They extend by the exact normal form, respectively satisfying \(G^j\gamma_+(t)=\gamma_+(\mu^j t)\) and \(G^{-j}\gamma_-(t)=\gamma_-(\mu^j t)\) for all integers j. In a conjugate leg reflect the ordinary canonical momentum so this statement is unchanged up to the stable parameter sign.

Fix arbitrary small \(d>0\) and large \(M>1\), to be specified from the first profile space below. Choose s>0 sufficiently small that for \(|t|\le sM\), both local axis points and all their opposite-time ray iterates are at distance <1/100 of p_1. This follows simply from continuity of the two local charts at zero and the contraction \(\mu^{-j}t\). For each of the two signs, every nonzero \(t\) with \(sd/\mu\le |t|\le sM\) must then have a j≥0 in its expanding time direction for which the physical distance of \(\gamma_\nu(\mu^j t)\) from p_1 exceeds 1/100. Otherwise every positive and negative iterate would stay within the expansivity radius just proved; the original point is not p_1 by local chart injectivity. The parameter shell is compact and the successful condition is strict and open, so some **finite** J_0 suffices for each sign; take the maximum.

Choose a fixed smooth scalar loss symbol b of the total physical chord on the torus, with \(0\le b\le1\), equal to one for distance at least 1/100 of the zero chord, and supported outside the actual Green aperture. Its exact finite diagonal total-label realization \(b_N\) obeys \(0\le b_N\le I-P_G\). Since the other three corners stay fixed and the original signed sum of all four corners is zero mod 1, a ray displacement of only p_1 is exactly (up to a sign) the total physical chord. For both directional leaves, the finite sum of losses along dates j=0,...,J_0 is therefore ≥1 on the compact parameter shell. We will use these actual finite snapshots, not a simultaneous continuum observation.

## 2. Uniformly controlled normal profile spaces in both time directions

Choose a nonzero fixed finite-dimensional Schwartz space \(\mathcal E_1\subset L^2(\mathbb R)\), for example finitely many Hermite functions. All of its coordinate and derivative moments of each fixed order are bounded uniformly over unit vectors. For i=2,3,4 choose exponents
\[
     \frac{\log\mu_i}{2\log\mu}<\alpha_i<\frac12,
       \qquad \alpha_i>1/4,
       \qquad K_i=\lfloor h^{-(1-2\alpha_i)}\rfloor .
\]
These intervals are nonempty. Let \(\mathcal E_{i,h}\) be spans of K_i disjoint smooth normalized bumps in a fixed compact interval, as in the audited Moser theorem. Their j-th derivative norms are \(O_j(K_i^j)\) times the vector norm. Use the tensor profile space \(\mathcal F_h=\mathcal E_1\otimes\bigotimes_{i=2}^4\mathcal E_{i,h}\), initial physical normal-coordinate scalings \(r_{1,0}=\sqrt h,\ r_{i,0}=h^{\alpha_i}\). Denote scaled inputs by f_0, unit after scaling. Acting on arbitrary entangled unit vectors, the exact model linear dilations \(D_i^j\) at signed dates have moment bounds
\[
 \begin{array}{ll}
  \|x_1 f_{\nu j}\|\le C\sqrt h\,\mu^{\nu j},&
  \|hD_{x_1} f_{\nu j}\|\le C\sqrt h\,\mu^{-\nu j},\\
  \|x_i f_{\nu j}\|\le C h^{\alpha_i}\mu_i^{\nu j},&
  \|hD_{x_i} f_{\nu j}\|\le C h^{\alpha_i}\mu_i^{-\nu j},\quad i>1 .
 \end{array}
\]
The latter derivative estimate uses \(hK_i/h^{\alpha_i}\le h^{\alpha_i}\). Uniform bounds on \(I_{h,i}^2\) are \(O(h^2)\) for i=1 and \(O(h^2K_i^2)=O(h^{4\alpha_i})\) for i>1 by the bounded-support derivative construction and exact dilation invariance of I_h. These statements apply to entangled vectors by one-factor operator norm bounds.

Use the independently verified finite chart insertion and one-step estimate (6) of the parent Moser theorem, for both forward and backward orientations. The same estimate for the inverse also follows by algebra from the forward estimate: multiply the difference by the actual inverse, substitute \(D_i^{-1}u\), and absorb fixed factors \(\mu_i^{\pm1}\) into the moment constants. The same is true for the conjugate copies. Thus exact unitary telescoping works in either signed direction with no intermediate cutoff on actual evolution. Fix a tiny \(r_*>0\) (chosen below), put
\[
     L_N=\left\lfloor\frac{\log(r_*/\sqrt h)}{\log\mu}\right\rfloor,
          \qquad r_{1,L_N}\in[r_*/\mu,r_*].
\]
For \(J_h=\bigotimes_iJ_{i,h}\) the audited one-step estimate, the displayed moments, and geometric summation give
\[
  \|Q_N^{\nu L_N} J_h f_0-\omega_{\nu,h}^{L_N}J_h f_{\nu L_N}\|
        \le C r_*+o(1),\qquad \nu=\pm .                \tag{2}
\]
Indeed the growing first-leg moment sum is \(O(r_*)\), the contracting sum \(O(\sqrt h)\); the other growing sums are \(O(h^{\alpha_i}\mu_i^{L_N})=o(1)\); and the action-square sum is \(O(L_N(h+\sum_{i>1}h^{4\alpha_i-1}))=o(1)\). Constants in the \(Cr_*\) term do not depend on the choice of r_* (the four fixed charts and normalized profile families are already chosen). This holds over the entire chosen growing-rank tensor space, not merely product inputs.

The initial chart images have all moments tending to zero. The exact initial Gram and Green projection argument of the Moser theorem applies again: \(P_GJ_hf_0\) has Gram I+o(1) uniformly in norm on the profile space, and its polar isometric embedding \(T_h\) differs from \(J_hf_0\) by o(1). Let E_N be its orthogonal range projection. It has rank \(\dim(\mathcal E_1)\prod_{i>1}K_i\ge c N^\epsilon\) for \(\epsilon=\sum_{i>1}(1-2\alpha_i)>0\), and is uniformly microlocalized at the nonpair fixed quadruple. The right side of (2) is unchanged on replacing \(J_hf_0\) by \(T_h f\); write \(f\in\mathcal F_h\) for the unscaled profile.

## 3. Two endpoint free escape via exact position-momentum uncertainty

Let \(X_d\) be the ordinary plane projection onto \(|x_1|\le d\) in the *unscaled* first profile coordinate and \(Y_d\) the projection onto \(|D_{x_1}|\le d\) there. On that coordinate the Fourier transform is ordinary with phase \(e^{-ix\zeta}\), not an h-dependent transform. Their product has Hilbert-Schmidt norm \((4d^2/(2\pi))^{1/2}\), by the exact integral kernel Parseval formula. The elementary two-projection bound \(\|X_d+Y_d\|\le1+\|X_dY_d\|\) follows, for example, by viewing \((X_d,Y_d)\) as an operator into the direct sum and bounding its product with its adjoint (off-diagonal blocks norm ≤\(\|X_dY_d\|\)). Tensoring with the identity on the other profiles leaves this norm bound unchanged. Choose fixed d=1/8; then for every unit entangled profile f the sum of masses outside these two central intervals is ≥0.9. Choose M large enough by the uniform first profile x and D moments that the sum of masses outside the two upper intervals \(|x|\le M,|D|\le M\) is <0.1. Thus
\[
    \|\mathbf1_{d\le|x_1|\le M}f\|^2+
       \|\mathbf1_{d\le|D_{x_1}|\le M}f\|^2\ge .8.     \tag{3}
\]
All boundary inequalities may be taken inclusive; their spectral measures have no atoms.

Choose s,J_0 from §1 for these d,M. Set the small constant \(r_*=s\mu^{-J}\) with J an arbitrarily large fixed integer, so at time L_N we have \(\mu^Jr_{1,L_N}\in[s/\mu,s]\). On the forward model profile at +L_N all other phase coordinates converge to zero in first moments. On the first factor x_1=r_{1,L_N}X and momentum moment tends to zero. On the backward model at -L_N all other coordinates also converge to zero, while the first momentum distribution is exactly \(r_{1,L_N}D\) in the original profile (because the backward position scale is h/r_{1,L_N}); the first x_1 moment tends to zero. Thus in the forward direction the actual fixed extra J+j time loss can be evaluated by its local symbol on the unstable first axis, and in the backward direction on the stable first axis.

Precisely, fixed-time actual Egorov and the audited local chart insertion give for every fixed \(\nu(J+j)\), 0≤j≤J_0, the symbol of \(J_h^*Q_N^{-\nu(J+j)} b_N Q_N^{\nu(J+j)}J_h\) equal on the inner charts to the actual pulled-back loss, with operator error O_J(h). The leading compact symbol can be taken nonnegative, since it is the pulled-back positive b multiplied by the nonnegative squared principal chart cutoff. Comparing it to its restriction to the first expanding axis has error o(1) in expectation, uniformly on the profiles, by factoring the smooth difference into first-order vanishing coordinate factors and using the moment bounds, exactly as in the extra-time Moser theorem. Fourier transform in the first plane coordinate gives this same argument for the backward momentum axis. In the direction ν, the input first-axis coordinate is \(r_{1,L_N}y\), where y is unscaled x or D as appropriate. On the shell d≤|y|≤M all points lie in the inner chart for J sufficiently large. The actual axis evolution after J+j is exactly \(\gamma_\nu(\mu^{J+j}r_{1,L_N}y)\); the parameter \(t=\mu^Jr_{1,L_N}y\) belongs to the compact shell of §1. The sum of these nonnegative losses is therefore ≥1 on this entire shell, uniformly also in the (possibly nonconvergent) scaling ratio. Outside that shell the axis values are nonnegative; no estimate on those tails is required.

Consequently summing all the free endpoint model b expectations in both directions gives at least .8-o(1) by (3). By unitarity, (2) compares each to the true vector \(Q_N^{\nu(L_N+J+j)}T_hf\), at an expectation error at most \((2+Cr_*+o(1))(Cr_*+o(1))\) each. Since J_0 and s were fixed *before* J and independent of it, increasing J makes this finite total error arbitrarily small. The fixed-J Egorov constants may grow but contribute o(1) as N→∞. Choose J so the total constant error is less than .2. We obtain, eventually and uniformly for unit \(\psi\in E_N\mathcal H\),
\[
       \sum_{\nu=\pm}\sum_{j=0}^{J_0}
         \|(I-P_G)Q_N^{\nu(L_N+J+j)}\psi\|^2
            \ge 1/2.                                    \tag{4}
\]
Here b_N≤I−P_G, and every state in (4) is the **actual freely evolved state** from the common middle input. This is already a constant two-sided escape inequality using only finitely many snapshots and does not insert any projections in the true dynamics.

## 4. Exact chronological block estimate

For the monitored endpoints B_ν in the theorem, after the unrestricted \(\nu(L_N+J)\) evolution define its sequential discarded vectors d_j from the projection P_G at the j-th fixed extra date. Their squared norms telescope exactly to \(\Delta_\nu=1-\|B_\nu\psi\|^2\). The freely evolved vector at each such date differs from the corresponding monitored pre-projection vector by a sum of previously discarded vectors evolved by unitary steps; norm ≤\(\sum_{k<j}\|d_k\|\le\sqrt{J_0+1}\sqrt{\Delta_\nu}\). Thus each free loss in (4) is at most \((1+\sqrt{J_0+1})^2\Delta_\nu\). Sum and conclude \(\Delta_++\Delta_-\ge c_0=1/[2(J_0+1)(1+\sqrt{J_0+1})^2]>0\). This proves the first inequality in (1).

Finally for unit input g put a=\(\|B_-^*g\|\); if a²≤1−c_0/4 contractivity proves the second inequality in (1). Otherwise \(\psi=B_-^*g/a\) is a unit vector in E_N, \(\|B_-\psi\|\ge|\langle g,B_-\psi\rangle|=a\), so \(\|B_+\psi\|^2\le 1-3c_0/4\) by the first inequality. This proves the other case since a≤1. The operator product is the exact time-forward chronology from the negative endpoint block through the chosen middle E_N into the positive endpoint block, with unrestricted steps at all dates except the middle and the fixed number of endpoint masks. No assertion about inserting extra masks into its long free intervals is needed.

The constant rank exponent can approach \(\sum_{i>1}(1-\log\mu_i/\log\mu)>0\) from below, but may be extremely small at literal τ. The crucial improvement is the strict constant norm loss for a true two-ended logarithmic free interval with only bounded endpoint monitoring; no growing-time Egorov was required. This remains a selected sector; an unconditional capture inequality toward the full tensor Green transfer is open.
