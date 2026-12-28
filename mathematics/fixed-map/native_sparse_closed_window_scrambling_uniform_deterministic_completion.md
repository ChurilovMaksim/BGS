# Power cancellation after randomizing one short closed window of a pinned physical word

**Registry:** BGS-TRACE-2017. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**Scope.** The word outside a single short window may be *fully prescribed*, even the original unmarked word. Inside the window the actual high phase marks in one finite subgroup are used. This is a quantitative trace estimate for an auxiliary sparse, genuinely closed translated-kick ensemble. It is not a trace estimate at its single zero history.

## Statement

Let \(U=U_N\) be the literal physical propagator, \(Z=W_{v_0}\) its native primitive modulation, \(N\) odd, and \(K\mid N\) with \(K\ge K_0\) as in the [native stable classical gap](native_finite_alphabet_stable_classical_pair_gap.md). Let \(h=N/K\). For independent uniform \(m_0,\dots,m_{t-1}\in\mathbb Z/K\) put
\[
  Y_t=(Z^{h m_{t-1}}U)\cdots (Z^{h m_0}U),\qquad \tau_N=N^{-1}\operatorname{Tr}.
\]
There are map-dependent \(b,c,C>0\) such that
\[
 \sup_{\|D\|_{\rm op}\le1}\ \mathbb E|\tau_N(Y_t D)|^2
       \le C\exp[-c\min(t,b\log N)]                               \tag{1}
\]
for every \(t\ge1\) and sufficiently large \(N\), simultaneously for the admissible alphabets. The deterministic completion \(D\) need not quantize any classical observable or map. In particular at any forward clock \(d\ge t\), fix every mark outside the window to zero; then \(D=U^{d-t}\) by cyclicity. For \(t=\lfloor b\log N\rfloor\), (1) gives a genuine unnormalized estimate \(\mathbb E|\operatorname{Tr}(Y_tU^{d-t})|^2\le C N^{2-\kappa}\), with \(\kappa=bc>0\). Other deterministic prefix and suffix words are allowed as well. If \(t\to\infty\) arbitrarily slowly one still gets \(o(N^2)\).

For \(t\ge2\) condition the gauge recursion \(s_0=0,\ s_{j+1}=Cs_j+m_j v_0\bmod K\) inside this window on \(s_t=0\), where \(C\) is the native bare cat on Weyl labels. The right side of (1) is then multiplied by at most \(K^2\). At every sufficiently large **fixed** \(K\) the trace power saving survives this conditioning. With zero exterior marks the exact physical trace intensity on the closed event equals that of a product of the original literal kicks, genuinely Weyl translated only inside this one contiguous window, and otherwise identical to the native pinned word; only a scalar phase is discarded. This follows by the exact gauge identity of [TRACE-1967 §1](native_closed_weyl_gauge_translated_kick_bridge.md), not a classical comparison of trajectories. No nontrivial bound at a fixed \(K<K_0\) is asserted.

## 1. Classical chronological contraction, with no randomized observation type

Let \(P\) denote the unweighted classical \(K\)-point phase projection and \(F\) the unitary pullback of the literal one-body classical map in the matching signed Weyl convention. The physical marked transfer for one fresh step is \(PF\) or its opposite-convention adjoint/reordered version. The three backward projections \(P_j=F^{-j}PF^j,\ 0\le j\le2\), are *exactly* the three actual zero-coset subgroups of [TRACE-1917 §1](native_collective_total_hop_classical_gap_quantum_delocalization.md) on the \(K\)-grid. The centered one-body norm of \((P_0+P_1+P_2)/3\) is \(\le q_*<1\) uniformly by the stable classical pair gap. On \(\operatorname{ran}P_0\), the elementary projection-loss comparison of [the quantum bulk law §4](native_fixed_alphabet_quantum_regular_bulk_law.md) gives \(\|P_2P_1x\|^2\le\langle x,(P_0+P_1+P_2)x/3\rangle\) for unit \(x\). It follows \(\|P_2P_1P_0|_{1^\perp}\|\le\sqrt{q_*}\). Now \((PF)^3=F^2(P_2P_1P_0)F\); unitary conjugacy handles \(FP\) and taking adjoints the opposite order. Thus for the physical transfer \(H\) and its adjoint,
\[
 \|H^t|_{1^\perp}\|=\|(H^*)^t|_{1^\perp}\|
      \le q_*^{\lfloor t/3\rfloor/2}.                              \tag{2}
\]
There are no independently chosen generator types in this classical or quantum chronology.

## 2. A localized quantum trace estimate uniform in an arbitrary completion

Use the positive cubic smooth partition of the physical two-torus in the [polynomial outlier count §2](native_fixed_alphabet_polynomial_quantum_outlier_count.md): mesh \(\delta=1/L\) with integer \(L\ge4\), real \(a_i\), \(b_i=a_i^2\), \(A_i=\operatorname{Op}_N(a_i)=A_i^*\), \(\sum_i a_i^3=1\). There are \(O(\delta^{-2})\) supports of fixed overlap and diameter \(O(\delta)\); fixed derivatives of order \(j\) are \(O_j(\delta^{-j})\). Set \(\beta_i=\int b_i\), so \(\sum_i\beta_i^2=O(\delta^2)\) and \(\sum_i\|b_i\|_2^2=O(1)\). Write \(\|\cdot\|_{2,N}\) for normalized HS. All constants, including a finite power \(A\) and a factor \(B>1\), are independent of \(N,K,t,D\); increase them as necessary.

Put \(C_w=Y_t\) for the actual random word. The cubic HS trace inequality of that same section, now with \(C_wD\) in place of \(C_w\), gives whenever \(N^{-1}\delta^{-A}\le1\),
\[
 |\tau_N(C_wD)|^2\le C N^{-1}\delta^{-A}
     +C\sum_i\tau_N\bigl((C_w^*A_i^2 C_w)(D A_i^2D^*)\bigr).
 \tag{3}
\]
Indeed use \(\|\sum_i A_i^3-I\|_{\rm op}\le C N^{-1}\delta^{-A}\), \(\sum_i\|A_i\|_{2,N}^2\le C\), and apply Cauchy–Schwarz to \(\sum_i\tau_N((A_i C_w D A_i)A_i)\). Squaring uses \(\|C_wD\|_{\rm op}\le1\). The trace in (3) is the squared HS norm of \(A_i C_w D A_i\), hence positive. Crucially it is the factor **not containing \(D\)** which is propagated by Egorov.

For the literal single step, the mark is exact torus translation and the cat is exact ordinary Weyl covariance with the native signed convention. Fixed-kick sine/Duhamel gives normalized-HS control for fixed finite Sobolev norms, as in [TRACE-1398, subcritical fixed-time sine transfer](native_classical_microlocal_subcritical_quantum_commutator_spectral_uncertainty.md#eq:subcritical-fixed-time-sine-transfer) and [TRACE-1932 §2, (8)–(10)](native_collective_all_fixed_order_logarithmic_gap_and_balanced_design.md). The possible representative aliases of the fixed linear bijection involve only frequencies \(\gtrsim N\), with the same smooth Sobolev tail. The physical marked maps and their inverses form a compact smooth family. Telescoping exactly as in the polynomial outlier count §1, and averaging over the independent marks, gives
\[
 \left\|\mathbb E_w(C_w^*A_i^2 C_w)-\beta_i I\right\|_{2,N}
   \le q_*^{\lfloor t/3\rfloor/2}\|b_i-\beta_i\|_2
           +C N^{-1}B^t\delta^{-A_1}.                               \tag{4}
\]
For clarity, first replace \(A_i^2\) by \(\operatorname{Op}_N(b_i)\), with \(O(N^{-1}\delta^{-A_1})\) error by the ordinary Weyl product phase. Propagate this symbol by the word's matching physical map with \(O(N^{-2}B^t\delta^{-A_1})\) error. Averaging the pullbacks gives \(H^t b_i\) or \((H^*)^t b_i\) in the consistent convention, bounded on the centered part by (2). The native normalized-HS alias estimate \(\|\operatorname{Op}_N f\|_{2,N}\le\|f\|_2+C N^{-s}\|f\|_{H^s}\), \(s>1\), contributes at most \(C N^{-s}B^t\delta^{-A_1}\) for these smooth symbols, since each step grows the needed Sobolev norms by at most a fixed factor. This proves (4) without using any approximation of \(D\).

Also \(\|DA_i^2D^*\|_{2,N}\le\|A_i^2\|_{2,N}\le\|b_i\|_2+CN^{-1}\delta^{-A_1}\), by the same product and alias estimates. Since \(D\) is a contraction, \(\tau_N(DA_i^2D^*)\le\tau_N(A_i^2)=\beta_i+O(N^{-1}\delta^{-A_1})\). Insert (4) into the expectation of (3) and apply HS Cauchy–Schwarz to each centered remainder. The constants contribute \(C\sum_i\beta_i^2=O(\delta^2)\), and \(\sum_i\|b_i-\beta_i\|_2\|b_i\|_2=O(1)\). Absorb the \(O(\delta^{-2})\) errors into one enlarged finite exponent. This gives
\[
  \sup_{\|D\|_{\rm op}\le1}\mathbb E|\tau_N(Y_tD)|^2
    \le C\left(\delta^2+q_*^{\lfloor t/3\rfloor/2}
                         +N^{-1}B^t\delta^{-A}\right).               \tag{5}
\]
Take \(r=q_*^{1/6}<1\), \(L=\max(4,\lceil e^{ut}\rceil)\) where \(2u>|\log r|\), and choose \(b>0\) sufficiently small that \(b(\log B+Au+|\log r|)<1\). Then for \(t\le b\log N\) the right-hand side is \(O(r^t)\). For longer \(t\) retain only the last \(\lfloor b\log N\rfloor\) independent fresh steps, conditioning on all earlier marks so their product with \(D\) is another contraction. This proves (1).

## 3. Closed physical window and sharp obstruction to a uniform pin extraction

For odd \(K\), \(v_0,Cv_0\) are a basis modulo \(K\): their integer determinant is a unit at every odd modulus as in TRACE-1967. Thus for prescribed first \(t-2\) marks the two final marks prescribe the endpoint bijectively and \(\mathbb P(s_t=0)=K^{-2}\). Positivity in (1) gives the conditional bound. On closure the exact gauge vanishes identically outside the window when all exterior marks are zero; hence the literal translated-kick assertion. For fixed \(K\), at least a \(1-O_K(N^{-\kappa/2})\) fraction of closed histories have \(|\operatorname{Tr}|\le N^{1-\kappa/4}\) when \(t=\lfloor b\log N\rfloor\), by Markov's inequality.

There is an exact limitation on using such an estimate *uniform over completions* to remove the final window. Take the legitimate deterministic unitary completion \(D=(U^t)^*\). At the all-zero internal history \(Y_tD=I\) exactly, so the left side in (1) is at least \(K^{-t}\), and its closed conditional analogue at least \(K^{-(t-2)}\). This sharpens the logical distinction between a sparse randomized window and a fixed one: no uniform-in-completion moment bound can make division by the probability of the single zero history yield a nontrivial upper bound. This adversarial completion uses an inverse and is not asserted to be \(U^{d-t}\) for a positive Heisenberg clock. Neither that example nor (1) settles the actual all-zero pinned trace. The unnormalized exponent \(2-\kappa\) is strictly better than the trivial \(2\) but not the target form factor.
