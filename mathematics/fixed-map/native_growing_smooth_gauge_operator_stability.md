# Growing actual smooth-gauge corridor: trace-norm stability of whole microscopic spectral effects

Companion to `native_microscopic_operator_resolvent_stability.md` (SHA256 45f75a7109e4428842b6732cc9b836e30c89815b03ae80b660f419b93a9adb10). Retain its unchanged literal native U_N, real centered fixed smooth H_N=Op_N(h), one common Haar origin X, and notation R_s,E_s for V_N(s)=exp(is H_N/N)U_N. Let B_N>=1, B_N=o(sqrt(log N)). Then with ordinary unnormalized HS and trace norms, for all odd N large,
\[
\begin{split}
 \int\sup_{|s|\le B_N}\Vert R_s-R_0\Vert_{HS}^2\,dX
        &\le C B_N^2/\log N,\\
 \int\sup_{|s|\le B_N}\Vert E_s(f)-E_0(f)\Vert_{HS}^2\,dX
        &\le C_f B_N^2/\log N,\\
 \int\sup_{|s|\le B_N}\Vert E_s(f)-E_0(f)\Vert_1\,dX
        &\le C_f B_N/\sqrt{\log N}.
\end{split}                                                    \tag{1}
\]
Here f is any compactly supported Lipschitz function. In particular no penalty from the growing parameter interval enters the rank factor. For a fixed finite union I of bounded intervals,
\[
 \sup_{|s|\le B_N}\int\Vert E_s(1_I)-E_0(1_I)\Vert_1\,dX
       \le C_I (B_N/\sqrt{\log N})^{1/2}.                        \tag{2}
\]
Neither estimate claims an a.e. common-origin conclusion in the growing corridor. The known eigenangle-only smooth-family corridor is not asserted as new (TRACE416/420 and the registered multiparameter ordered rigidity). The new point is actual physical spectral effect trace-norm convergence inside the parameter supremum, using no occupancy hypothesis.

**Proof.** Uniformly |s|<=B_N, the logarithmic average of H_N under Ad V_N(s) has normalized HS norm O((log N)^-1/2). Indeed the established native bound for Ad U_N is O((log N)^-1/2), while at any t<=T=floor(c log N) unitarity telescoping gives normalized HS difference of two conjugates of H_N at most C_h t |s|/N, since ||V_N(s)-U_N||op<=C_h|s|/N. This is o((log N)^-1/2) uniformly. The same Cesaro multiplier lower bound on turn gap <=c'/log N now applies in the actual instantaneous V_N(s) eigenbasis, giving its H_N normalized HS stripe square O(1/log N), uniformly in s.

The differentiable resolvent path satisfies exactly
\[
 R_s'=-i R_s H_N(e^{-2\pi iX} V_N(s))R_s.
\]
The unitary factor commutes with R_s. The pair-weight integral estimate (7) of the companion, applied directly in the eigenbasis of V_N(s), uses only normality plus the preceding instantaneous stripe bound, so
\[
 \int\Vert R_s'\Vert_{HS}^2\,dX
  =\int\Vert R_sH_NR_s\Vert_{HS}^2\,dX\le C/\log N
\]
uniformly |s|<=B_N. No inverse resolvent comparison factor growing with s is introduced. Cauchy--Schwarz along the parameter interval gives sup_s ||R_s-R0||HS² <=2B_N integral_{-B_N}^{B_N} ||R_t'||HS² dt and then the first bound of (1). The companion's uniform scalar Lipschitz coordinate and mixed-basis HS inequality give the second. They also show that E_s(f) is a Lipschitz matrix path for each X at fixed N and thus differentiable for almost every real s in the elementary finite-dimensional sense, with ||E_s'(f)||HS <=C_f||R_s'||HS. The norm statement is obtained by taking a difference quotient.

To control trace norm of this derivative without a growing rank factor, suppose supp f lies in [-K,K]. For every fixed X,s, the actual ordered eigenangles of V_N(s+delta) stay within unfolded C_h|delta| of those of V_N(s) on a sufficiently small parameter interval (eigenangle derivatives bounded by ||H_N||/N, including collisions, as in TRACE2256). For small enough delta the number of labels in the support at s+delta is thus bounded by the local count of V_N(s) in [-K-1,K+1]. The rank of the difference quotient (E_{s+delta}-E_s)/delta is at most twice that count. At a differentiability point its limit has rank at most that same bound, since the rank<=r condition is closed in finite matrix space (vanishing minors). This argument works for Lipschitz f too and does not require derivatives at individual eigenvalue collisions. Exact intensity gives Haar expectation of the rank bound <=4(K+1) for every fixed s, independently of s,N. Joint measurability of the derivative may be obtained by a difference quotient along a single vanishing sequence, putting zero at its failure set, and Fubini shows the exceptional derivatives are jointly null. Applying Schatten Cauchy--Schwarz then Cauchy in X gives
\[
 \int\Vert E_s'(f)\Vert_1\,dX\le C_f/\sqrt{\log N}
\]
for almost every s. Integrate the absolute-continuity bound of this Lipschitz matrix path over [-B_N,B_N] to obtain the third estimate in (1), with C_f linear in sup and Lipschitz norms for fixed support. This replaces any bound by the larger support of the full growing s-family. Finally smooth the sharp indicator on boundary collars of width eta. At any fixed s the integrated trace norm error of the smoothing is O_I(eta) by exact intensity; combine with (1) to obtain C_I(eta+B_N/(eta sqrt(log N))). Put eta=(B_N/sqrt(log N))^{1/2} to prove (2). The supremum for the discontinuous projection remains outside the expectation.

These actual microscopic spectral subspace comparisons do not give a new bound on a single native local rank or its second moment, and no canonical unmarked limit follows.
