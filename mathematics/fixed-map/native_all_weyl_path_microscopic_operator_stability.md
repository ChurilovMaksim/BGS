# Actual all-Weyl ordered gauge paths preserve microscopic physical spectral effects

On the original literal tower N=41^n, use TRACE1506 (final all-nonzero-row bound) for the actual unitary U_N. The assertion below concerns the original U_N compared to specified ordered gauge paths; no Haar ensemble, actual trajectory phase replacement, or variation of the literal physical coupling is used. It extends the fixed smooth gauge corridor of `native_growing_smooth_gauge_operator_stability.md` to arbitrary moving Weyl labels, including macroscopic ones, with a bound on total Wiener length instead of smooth-symbol assumptions.

Choose centered ordinary residue Weyl representatives W_a, a in (Z/N)^2, with W_0=I and normalized HS orthonormality; no new phase convention. On a (possibly dimension-dependent) finite real parameter interval 0<=s<=T_N let H_N(s) be any selfadjoint matrix, measurable with integrable coefficient norm, whose trace is zero. Write its actual Weyl expansion H_N(s)=sum_{a≠0} h_a(s) W_a and set
\[
 a_N(s)=\sum_{a\ne0}|h_a(s)|,\qquad A_N=\int_0^{T_N} a_N(s)\,ds.
\]
Let V_N(s) be the unique absolutely continuous unitary path solving
\[
 V_N'(s)=i H_N(s)V_N(s)/N,\qquad V_N(0)=U_N.
\]
Arbitrary piecewise constant noncommuting Weyl-pulse products are included. Suppose A_N=o(sqrt(log N)). With one Haar turn origin X for the entire path, define R_s(X,z) and E_s(X;f) as in the actual operator-resolvent companion (fixed z>0; f on the unfolded real line, principal cut [-N/2,N/2)). Then for fixed compactly supported Lipschitz f,
\[
\begin{split}
 \int\sup_s\Vert R_s-R_0\Vert_{HS}^2\,dX
       &\le C_z A_N^2/\log N,\\
 \int\sup_s\Vert E_s(f)-E_0(f)\Vert_{HS}^2\,dX
       &\le C_f A_N^2/\log N,\\
 \int\sup_s\Vert E_s(f)-E_0(f)\Vert_1\,dX
       &\le C_f A_N/\sqrt{\log N}.                          
\end{split}                                                     \tag{1}
\]
For a fixed finite union I of bounded intervals, for all large N,
\[
 \sup_s\int\Vert E_s(1_I)-E_0(1_I)\Vert_1\,dX
      \le C_I (A_N/\sqrt{\log N})^{1/2}.                         \tag{2}
\]
If A_N=0 the equalities hold identically. Norms are ordinary unnormalized Schatten norms. Constants are independent of the moving labels, number of pulses, time ordering, parameter length T_N, and coefficients subject to the given integrated constraint. If H_N(s) has a nonzero normalized trace h_0(s), first remove the calculated scalar exp(i/N integral_0^s h_0(u) du) from V_N(s) and measure the remaining centered length. The statement concerns averaged origins and does not claim an a.e. tower comparison for these nonsmooth gauges.

## Proof: actual instantaneous stripe estimate

The prior TRACE1506 all-nonzero-row conclusion on this native tower is
\[
 \sup_{a\ne0}\|E_{\rm gap,\,c/\log N}(\operatorname{Ad} U_N) W_a\|_{2,N}^2
       \le C/\log N.                                            \tag{3}
\]
More directly its proof gives the uniform bound O(1/sqrt(log N)) for normalized HS norms of the T-term consecutive native Cesaro averages of W_a, T=floor(c_1 log N), by its full diagonal row autocorrelation bounds. This includes every nonzero centered label, not a slowly growing Fourier band. Both imply the centered H_N(s) native-time-average bound C a_N(s)/sqrt(log N); the direct Cesaro statement is convenient here.

Ordinary unitary Duhamel gives ||V_N(s)-U_N||op<=A_N/N throughout the path; also ||H_N(s)||op, ||H_N(s)||_{2,N}<=a_N(s). For each fixed instantaneous s with finite a_N(s), the difference between the t-th adjoint iterate of H_N(s) under the *fixed* V_N(s) and the true U_N is at most 2t a_N(s) A_N/N in normalized HS, by telescoping the two unitary powers. This does not differentiate the instantaneous symbol in s and does not follow an unrelated chronological classical orbit. Averaging over T dates then gives
\[
 \left\| T^{-1}\sum_{t<T}\operatorname{Ad}(V_N(s))^t H_N(s)\right\|_{2,N}
   \le C a_N(s)/\sqrt{\log N}
        + C a_N(s) A_N\log N/N
   \le C' a_N(s)/\sqrt{\log N}.
\]
The scalar Cesaro multiplier is bounded below by 1/2 on all unitary adjoint eigenphase gaps <=c_2/log N for c_2 small. Hence the instantaneous V_N(s) normalized HS stripe square of H_N(s) is <=C a_N(s)^2/log N. The use of TRACE1506 in this argument is exactly why arbitrary high labels are allowed; no Egorov estimate for a growing nonsmooth symbol is assumed.

## Proof: path-length and microscopic spectral effects

On the finite-dimensional actual instantaneous eigenbasis V_N(s), the centered operator-resolvent pair-weight calculation of `native_microscopic_operator_resolvent_stability.md` applies directly. For fixed real z>0 both normal resolvents are op-bounded by 1/z, and the absolutely continuous resolvent has derivative
\[
 R_s'=-i R_s H_N(s)e^{-2\pi iX}V_N(s)R_s
\]
for almost every s. Its HS norm equals that of R_s H_N(s) R_s, because the unitary factor commutes with R_s. For any pair of instantaneous turn phases t_i,t_j, the origin integral of the product of their two squared resolvent eigenvalue moduli is bounded by
\[
 C_z/[N(1+N|t_i-t_j|_{\mathbb T})^2].
\]
Expand the exact HS square in their eigenbasis and split turn gaps <=c_2/log N from larger gaps. The near normalized HS square is bounded by the instantaneous stripe estimate, and for far gaps the weight is O((log N/N)^2) times the total normalized HS square <=a_N(s)^2. Thus
\[
 \int\Vert R_s'\Vert_{HS}^2\,dX\le C_z a_N(s)^2/\log N.
\]
The path variation inequality gives sup_s ||R_s-R0||HS <= integral ||R_u'||HS du, and Minkowski in X bounds the L² norm of the latter by integral of its L² norm at each parameter. This proves first (1), with length A_N rather than a bound on pointwise generator or parameter interval.

The shared resolvent coordinate r_N and the exact two-normal-basis mixed HS identity from the companion show that E_s(f) is absolutely continuous for each X, with ||E_s'(f)||HS<=C_f||R_s'||HS a.e. s, and also the second bound of (1). For the third, choose a fixed support [-K,K] of f. At a differentiability point, rank E_s'(f) is bounded by twice the instantaneous V_N(s) count in [-K-1,K+1]. Indeed for any sufficiently small parameter increment delta, continuity of the finite unitary path and its full eigenangle list, with multiplicities, implies the rank of E_{s+delta}(f) is at most that enlarged count at s. Rank of each difference quotient is at most the sum, and the rank bound survives taking its limit (all appropriate minors vanish). No uniform in N count cap is used and no derivative at a degenerate eigenangle is presumed. Joint measurability and Fubini follow with difference quotients over a fixed countable vanishing sequence, putting zero on their failure set. By exact Haar-origin intensity the expected rank bound is <=4(K+1) for every fixed s, independently of labels or path length. Schatten Cauchy and then Cauchy in X therefore give
\[
 \int\Vert E_s'(f)\Vert_1\,dX\le C_f a_N(s)/\sqrt{\log N}
\]
a.e. s, where C_f depends at most linearly on sup and Lipschitz norms for fixed support. Integrating the path variation inequality proves the third (1) without rank enlargement by A_N. Finally approximate a sharp interval indicator by a Lipschitz function with boundary collars eta. Exact intensity costs C_I eta for each fixed matrix and origin-averaged error. Applying (1) gives C_I(eta+A_N/(eta sqrt(log N))); optimize with eta=(A_N/sqrt(log N))^{1/2}. This proves (2); the sharp-indicator supremum is outside the expectation.

## Boundary: small deterministic path, not a random universality theorem

The proof controls full physical microscopic effects under any deterministic ordered path of the stated length and, by conditioning, also randomized paths drawn independently of X and obeying the same length budget. This is a stability/transfer result: it does not create spectral randomization at the required scale. In particular a full-matrix Brownian perturbation at the usual local relaxation scale has much larger matrix displacement than the O(A_N/N) operator-norm corridor above, and no theorem comparing that ensemble to the literal distinguished pin is invoked. Sparse high-frequency pulses within the proven length budget cannot alter bounded local spectral laws in the limit, but the result does not determine the unweighted pair moment or the missing signed complement. No actual local count bound, BGS conclusion or Haar spectral comparator is asserted.
