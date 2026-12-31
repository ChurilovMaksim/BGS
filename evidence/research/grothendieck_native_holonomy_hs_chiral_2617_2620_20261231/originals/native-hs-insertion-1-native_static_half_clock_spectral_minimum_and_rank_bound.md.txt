# Actual half-clock canonical spectral minimum and a strictly subquadratic near-peripheral count from genuine holonomy frame moments

**Scope.** Literal N=41^n, tau=10^-80, Q=Ad U, P the genuine full fixed sharp two-leg difference aperture TRACE1972. All estimates below concern the actual static mixed-sign two-tape compression, not a surrogate monitor or pinned spectral ensemble. We distinguish the stronger raw per-clock signed sum and the original canonical weighted deletion. We show a new near-peripheral eigenvalue count O(N^{2-c}) (some c>0, possibly very small) with algebraic multiplicity, relying on the frozen exact-log first-exit plus fixed-winding digit access and the actual uniform scalar holonomy moment ladder. This improves the trivial N^4 and near-Planck geometric rank bounds, but not to the required o(N); the remaining weighted radial-angular difference is explicit. No claim of full half-clock deletion or BGS.

## 1. Exact native signed spectral readout and minimum scale

TRACE1974 already proves, using the odd exact order 5*41^{n-1} of T mod N, that T^h+I is invertible for every h, so the center subgroup is {0}. At k=2 the two cyclic constraints of TRACE1972 coincide exactly since the adapted aperture is symmetric. Put K=P(Q tensor Q)P and S the actual adjoint-tape swap. Both commute with S. Remove the scalar line I tensor I and mixed scalar/traceless flags: K preserves all flags, S swaps the two mixed ones, so their signed trace contributions vanish exactly. Let K_+,K_- denote the two swap restrictions of K on the all-traceless pair sector, with spectra counted algebraically, including zeros. Then the unmarked original distinct-geometric primitive signed proper half-period subtotal D_{N,2h} obeys
\[
 D_{N,2h}=\operatorname{Tr} K_+^h-\operatorname{Tr}K_-^h+O(e^{-c_\tau N})
 =\sum_j \lambda_{+,j}^{h}-\sum_j\lambda_{-,j}^{h}+O(e^{-c_\tau N}),\tag{1}
\]
uniformly for h~N on the canonical band (and any fixed positive compact band). This is precisely TRACE1974 (7),(8), with the true primitive removal proved there: the possible improper h-period block is removed as an entire signed W17 square subtotal; j=h same-geometry coincidence inside G_h implies 2v=0; all other improper/same-geometric pieces have exponential absolute bounds. No diagonal or repeat approximation is inserted in (1). The total algebraic count in the two spectra is at most N^4.

The canonical weight is N^-2 sum_m w(m/N) |p_m|², hence the actual required half-clock deletion is
\[
 {1\over N^2}\sum_h w(2h/N)(\operatorname{Tr}K_+^h-\operatorname{Tr}K_-^h)=o(1).\tag{2}
\]
This permits a mean raw signed trace o(N), rather than o(1). More precisely let w be any fixed smooth compactly supported weight in a positive interval. Write F_N(z)=sum_{h>=1}w(2h/N) z^h. For any C large enough depending on the band's lower endpoint, the inner disk |z|<=exp(-C logN/N) contributes o(1) to (2) by the crude dimension N^4 and |F_N(z)|<=C_w N |z|^{cN}. Repeated discrete summation by parts also gives for |z|<=1
\[
 |F_N(z)|\le C_{w,k} N(1+N|1-z|)^{-k}\quad(k\in\mathbb N).\tag{3}
\]
Indeed (1-z)^k F_N(z) is the generating series with kth backward finite differences of the compact sequence coefficients, whose l1 norm is O_{w,k}(N^{1-k}); also F_N<=C_w N without differencing. There are no boundary terms because w is extended smoothly by zero and its support is strictly positive. Thus at any fixed delta>0 the spectrum outside |1-z|<=N^{-1+delta} contributes o(1) to (2) if k>4/delta (even without radial restriction). Combining the two cuts, a sufficient absolute rank target is o(N) eigenvalues in the intersection of the radial and angular windows; weaker still cancellation of the signed parity spectral measure against F_N/N on this intersection is the exact remaining condition. For the canonical tent-square, smoothness is limited and (3) cannot simply be asserted for arbitrary k; the radial cut and absolute o(N) near-peripheral count criterion remain valid for all bounded compact weights. A smooth-angle argument for the literal tent needs separate approximation or stronger estimates, not silent smooth substitution.

## 2. Simultaneous Schur near-modes: no pseudospectral conditioning

Let P_K denote the range of P on the all-traceless sector, U_2=Q tensor Q. By finite Schur triangularization of K restricted to this range, each eigenvalue lambda (with algebraic multiplicity) corresponds to an orthonormal Schur vector v in P_K with inner product <U_2v,v>=lambda (the choice of conjugation convention only changes that scalar consistently). Consequently
\[
 \|(U_2-\lambda)v\|^2=1-|\lambda|^2 .\tag{4}
\]
This elementary identity uses just compression and unitarity, not normality or conditioning of true eigenspaces. For |lambda|>=exp(-C logN/N), take zeta=lambda/|lambda|; by triangle or direct expansion, ||(U_2-zeta)v||<=C' sqrt(logN/N)=:d_N. Also v is in the actual hard range P, hence its bad spectral tails for each original fixed mixed-sign axis M_{e_i}=R_{e_i}^{-1} tensor R_{e_i} are O(N^-b) by the exact-log separator (native_breakthrough_31 `native_exact_noncommutative_log_hyperbolic_survival.md`, based on actual uniform fixed holonomy spectral separation). On all signed j clocks, U_2^j v differs from zeta^j v by at most |j| d_N by unitary telescoping, so the two bad-spectral norms after conjugation by U_2^j are O(N^-b+|j|d_N).

Apply the exact-log recurrence and its deterministic hyperbolic Green bound to this one physical v, over J=C_0 log N in both directions. The original source proof's Green kernel decays geometrically in |j|; inserting the just derived tail bounds costs O(d_N) since sum |j| lambda_cat^{-|j|}<infty. The endpoint term is O(lambda_cat^{-J}) and per-step approximate-multiplication term O(epsilon_N), epsilon_N=log²N N^-b_* with b_*>.99 from fast fixed-winding multiplication. Thus all fixed M_{e_i} phases at zero center are one and
\[
 \|(M_{e_i}-I)v\|\le C(d_N+\epsilon_N+N^{-b}).\tag{5}
\]
No long true projected trajectory from the Schur vector is assumed. The actual scalar-free dual dictionary relabels the tensor convention or exchanges the two tapes; using exact fixed negative-inverse comparison O(epsilon_N), the finite digit products apply to E_l=Ad H_l tensor Ad H_-l as in 74d30afc. Specifically, each fixed-digit defect follows from (5) and fixed-word approximation; its signed clock boosts follow from the common U_2 near-eigenvalue. For every fixed polynomial box of labels, the one-sided signed digit theorem therefore gives uniformly over these Schur vectors
\[
 \max_{|l|_\infty\le R}\|(E_l-I)v\|\le C_R(1+\log N)^2(d_N+\epsilon_N+N^{-b})=o(1) ,\tag{6}
\]
where C_R depends only on the fixed polynomial exponent and fixed inflation (not on N or on individual Schur vectors). The result holds if S restricts the Schur decomposition: S commutes with K and U_2, and the same estimates are in the full pair Hilbert space. In contrast E_l need not commute with S, and this is not assumed. Since all eigenvalues of interest admit mutually orthogonal Schur vectors, bounds (4)–(6) can be summed without any spectral-projection norm estimate.

## 3. Genuine fixed-pair mean rank bound via scalar high moments

Choose the full ordinary winding box Q_R with R=floor(C_* N^{1+10^-62}), where C_*>0 is fixed sufficiently large as in the actual nearcritical frame. Let A=E_{l in Q_R} E_l be its mixed adjoint pair mean on the full two-tape Hilbert space, and use ordinary operator Frobenius norm (not normalized by the dimension of that space). By (6), if r_N is the total algebraic count of all near-peripheral eigenvalues on the all-traceless pair sector, each of its orthonormal Schur vectors v has ||A v||>=1-o(1), uniformly. Therefore
\[
 (1-o(1))r_N\le\|A\|_F^2
 =\mathbb E_{l,k}|\operatorname{Tr}(H_l^* H_k)|^2\,|\operatorname{Tr}(H_{-l}^* H_{-k})|^2.\tag{7}
\]
The exact equality uses the ordinary trace identity for adjoint unitaries, Tr(Ad V)=|Tr V|², factorized over the two tapes. The pair signs correlate l and -l; we impose no independence between their trace products. Apply Cauchy over the same l,k draws. For a fixed l, the actual all-base uniform scalar moment ladder `native_sharp_winding_rectangle_scalar_moment_ladder_and_superquadratic_packing.md` equation (3), r=2, with true unitary terminal mark H_l*, gives
\[
 \mathbb E_{k\in Q_R}|\operatorname{Tr}(H_l^*H_k)|^4\le C N^{2-c_*},\quad c_*:=\min(c_1,2\sigma)>0.\tag{8}
\]
The same for the negative labels follows by the symmetric box and the arbitrary-mark uniform theorem (all dual-to-deck coordinate changes only rotate/relabel the fixed box with harmless inflation; use the actual dual winding square directly if needed). The unitary chart scalars are irrelevant to these moduli. Thus (7)–(8) yield the actual algebraic count
\[
 \boxed{\ r_N\le C N^{2-c_*}\quad\text{for}\quad |\lambda|\ge\exp(-C_0\log N/N).\ }\tag{9}
\]
Here C_0 is any fixed positive radial constant. No rate of higher-design mixing was inferred from the ordinary one-design; the improvement uses the genuine nonlinear high scalar moment theorem. In particular the naive one-design bound from the second moment and |Tr|<=N would only give O(N²). The Schur method protects against an incorrect substitution of the number of large singular values for the algebraic count of near-unit eigenvalues of this nonnormal monitor.

**Remaining exact obstacle.** The positive count in (9) is below quadratic, whereas (2) needs o(N) absolute count or cancellation in the signed parity trace. The moment ladder's proved exponent c_* is a tiny fixed number and cannot be presumed >1. Applying (8) repeatedly to a product of fresh labels does not multiply this gain: the terminal contraction changes, while the two signs are correlated, and conditioning only reestablishes the same absolute moment bound. The high-rank no-current theorem and bounded-rank crossed-purity exclusion do not themselves bound the number of orthogonal near modes. Both parity classes and all eigenphases remain possible in (9). For smooth tests (3) isolates the narrower spectral neighborhood near +1, but the joint angle-radius count or signed cancellation there is not proved. This is a genuine partial rank estimate and a precise signed spectral target, not a closure.
