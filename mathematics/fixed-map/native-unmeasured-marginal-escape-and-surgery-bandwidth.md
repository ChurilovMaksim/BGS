# Actual native unmeasured marginal escape and the macroscopic Fourier bandwidth necessarily carried by a commuting pin surgery

**Registry:** BGS-TRACE-1762. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Dependent corollary of the independently audited arbitrary Weyl tube theorem** `arbitrary-weyl-tubes.md`, SHA256 9602931b2d780354c04621d90246b8512d499c15300b6f0d2838c369e57ea17a (the source theorem remains conditional on its cited native holonomy/structural inputs). Same unchanged literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero character, \(N=41^n\). This is an actual operator statement, not an inference from conditional channels. It complements the NONNATIVE nearby analytic surgery candidate; it is not a bound for the full pinned form factor.

Let \(Q=\operatorname{Ad} U_N\) on normalized HS, and consider arbitrary orthogonal mask projections \(P_0,\dots,P_m\) commuting with the scalar projector, each supported in any ordinary Weyl ball of physical displacement radius \(\rho=1/1000\) (subspaces and individually arbitrary centers allowed). The arbitrary-tube theorem gives
\[
           \|P_m Q \cdots P_1 Q P_0\|_{\mathrm{traceless}}
                         \le C e^{-c m/(\log N)^2}.                         \tag{1}
\]
Choose \(m=m_N=\lceil A(\log N)^2\rceil\) with \(A\) fixed large enough to make this bound at most \(1/2\).

## 1. Purely Hilbert-space lemma converts measured contraction to unmeasured marginal losses

For any normalized traceless \(F\), form \(\widetilde P_j=Q^{-j}P_j Q^j\), with \(v_{-1}=F\) and \(v_j=\widetilde P_j v_{j-1}\), \(e_j=v_{j-1}-v_j\). Then \(e_j\in\operatorname{ran}(I-\widetilde P_j)\), the orthogonal projection norm identity yields
\[
 \sum_{j=0}^m\|e_j\|^2=1-\|v_m\|^2,\qquad
 v_m=Q^{-m}P_m Q\cdots P_1 QP_0 F.
\]
Write \(p=\|v_m\|\). For \(p<1\), telescope and Cauchy–Schwarz give
\[
 \begin{split}
 1-p &\le 1-\Re\langle F,v_m\rangle
   = \sum_{j=0}^m\Re\langle (I-\widetilde P_j)F,e_j\rangle\\
 &\le \left(\sum_{j=0}^m\|(I-P_j)Q^jF\|^2\right)^{1/2}
                      (1-p^2)^{1/2}.
 \end{split}
\]
Consequently the genuine **unmeasured** marginal escape estimate is
\[
 \boxed{\quad \sum_{j=0}^m\|(I-P_j)Q^jF\|^2
             \ge {1-p\over1+p}\ge1/3.\quad}                              \tag{2}
\]
The last inequality uses (1) at \(m_N\). This is an elementary finite Hilbert-space inequality for any sequence of projections, not a probabilistic union bound or monotonicity of products. It holds for arbitrary choices of actual narrow masks at all intermediate dates, even chosen to suit the unmeasured evolved vectors. It controls marginal occupation, not the norm of the union of coherent alternative histories. In particular at least one of the \(m_N+1\) dates has outside-mask mass ≥\(1/(3(m_N+1))\).

## 2. Macroscopic Weyl tails for eigenoperators and very narrow spectral bands

Take one static ordinary Weyl-ball projection \(P\) (any center), and any normalized traceless eigenoperator \(QF=\zeta F\), \(|\zeta|=1\). Then all terms of (2) equal \(\|(I-P)F\|^2\), so
\[
               \boxed{\quad\|(I-P)F\|^2\ge {1\over3(m_N+1)}
                                     \ge {c_1\over(\log N)^2}.\quad}        \tag{3}
\]
In fact the inequality persists with a smaller absolute constant for an arbitrary normalized traceless \(F\) satisfying \(\|(Q-\zeta)F\|\le d_N\), as long as \(d_N\le c_2(m_N+1)^{-3/2}\). Indeed \(\|Q^jF-\zeta^jF\|\le j d_N\) by unitary telescope. The triangle inequality in the square sum then bounds the square root of the left side in (2) by
\[
 \sqrt{m_N+1}\|(I-P)F\|+
       d_N\sqrt{\sum_{j=0}^{m_N}j^2}
 \le\sqrt{m_N+1}\|(I-P)F\|+d_N(m_N+1)^{3/2}.
\]
Choosing \(c_2\le1/(2\sqrt3)\) proves \(\|(I-P)F\|^2\ge1/[12(m_N+1)]\). This includes any vector in the genuine arc spectral subspace \(E_Q\) of angular radius \(c_2(m_N+1)^{-3/2}\) about \(\zeta\), restricted to traceless. No simplicity or nondegeneracy of quasienergy pairs is needed. The arc width here is \(O((\log N)^{-3})\). The conclusion is only a lower bound on mass outside *one* ball; it is not a full phase-space equidistribution or pair-count upper bound.

## 3. Exact covariance implies a necessary large Weyl Fourier support of any nontrivial commuting surgery generator

The nearby fixed-strip nonnative comparison uses a commuting Hermitian pin generator \(H_N\) so it can round all quasienergies. The actual covariance constrains every globally covariant analytic Hermitian generator \(K_N(x)\) on the ordinary full \(x\)-cover: suppose
\[
 K_N(x+h/N)=W_{Jh}K_N(x)W_{Jh}^*.
\]
Expand \(K_N(x)=\sum_{k\in\mathbb Z^2}\widehat K_N(k)e(k\cdot x)\), with absolute HS convergence, e.g. by analyticity at fixed \(N\). Equating Fourier coefficients for every \(h\) shows that the simultaneous conjugation eigencharacter of \(\widehat K_N(k)\) is \(e(h\cdot k/N)\). The ordinary Weyls are a complete common eigenbasis with distinct characters indexed by \(d\bmod N\) in the source TRACE-522 gauge. Therefore \(\widehat K_N(k)\) lies in the one-dimensional space of the ordinary Weyl labelled \(k\bmod N\) (the same sign convention as TRACE-522). The conclusion about centered radii is independent of using the reciprocal consistent convention.

Let \(H_N=K_N(0)\) commute with the actual \(U_N\), and set \(H_N^0=H_N-\operatorname{tr}(H_N)I\) with normalized trace. The zero-centered displacement tube \(P\) retaining ordinary centered representatives \(\|d\|_\infty\le\rho N\) contains the scalar; \(J\) preserves the sup norm. By (3), if \(H_N^0\neq0\),
\[
 \|(I-P)H_N\|_{\rm HS}\ge {c_3\over\log N}\|H_N^0\|_{\rm HS}.
\]
Only Fourier labels \(k\) with \(\|k\|_\infty>\rho N\) can contribute to the left side, since centered reduction cannot increase the sup magnitude of a small integral vector. Thus
\[
 \boxed{\quad \sum_{\|k\|_\infty>\rho N}\|\widehat K_N(k)\|_{\rm HS}
       \ge {c_3\over\log N}\|H_N-\operatorname{tr}H_N I\|_{\rm HS}.\quad}       \tag{4}
\]
In particular a genuinely fixed Fourier-degree covariant pulse, or even one with \(o(N)\) support radius in the \(x\)-variable, cannot implement any nontrivial commuting pin rounding: for such a generator \(K_N(0)\) must be scalar at all sufficiently large \(N\). Formula (4) also excludes a uniformly fixed positive \(x\)-strip analytic bound with a subexponential Wiener prefactor for a nontrivial traceless commuting generator of order-one HS norm, because such analyticity forces an exponentially small \(x\)-Fourier tail. (A fixed physical \(\theta=Nx\) strip is only an \(O(1/N)\) strip in \(x\).)

This is the actual-native structural distinction of the comparison. The N-dependent cardinal interpolation of arbitrary matrices necessarily uses high \(x\)-Fourier frequencies for nontrivial commuting rounding, as allowed by its physical-\(\theta\) strip hypothesis. It cannot be mistaken for an admissible perturbation within the actual fixed finite Hamiltonian support. This statement does not exclude other noncommuting perturbations, actual-isospectral branches, or an accidental already-rounded original pin; if the desired commuting generator is scalar, its traceless norm is zero and (4) is vacuous. It provides no pinned local eigenphase law or bound on \(\mathcal V_N\); it explains one quantitative mechanism by which the literal finite-score structure goes beyond uniform analytic nearby comparators.

Source: exact native covariance and character basis in [TRACE-522](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md), plus the cited audited arbitrary-tube theorem. The Hilbert-space lemma itself is elementary and has no model-specific probabilistic assumptions.
