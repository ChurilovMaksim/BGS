# Literal late-Pell obstruction to removing the matched covariance

**Claim:** `BGS-TRACE-1094`.

The following argument uses the [undressed two-hop bound](native_undressed_twohop_signed_bound.md) and its fixed-offset row statement (Section 3).


One can falsify the **uniform-over-all-Pell-multipliers** claim \(q_h\to0\Rightarrow P_h\to0\) on the literal native map, without substituting any comparison spectrum. It deliberately does not falsify that claim at a prescribed \(j=O(1)\).

The short classical echo \(c_1=\int g(x)g(Fx)\,d\lambda(x)\) is nonzero and negative for the actual pin. In angular variables the support of \(g\) is \(|k|\le9,\ |l|\le1\). Under \(S^T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), the only nonzero modes whose transformed second coordinate remains in \([-1,1]\) are \((-1,1)\) and \((1,-1)\): for \(l=0\) one needs \(k=0\), for \(l=1\) one needs \(k=-1\), and for \(l=-1\) one needs \(k=1\). Their images are respectively \((-1,-1)\), \((1,1)\), both in the actual support. The coefficients with \(|k|=|l|=1\), from \((1+\cos7u)(1-\cos u)(-.6\cos p+.8\sin p)/100\), are \(0.0015+0.002i\) at \(l=1\) and its conjugate at \(l=-1\). Hence for the bare map the echo is
\[
  2\Re(0.0015+0.002i)^2=-7/2000000.
\]
The inverse bare orientation gives the same real autocorrelation by invariance of area. At the literal pin the one-step \(C^0\) perturbation estimate and bounded gradient of \(g\) change this by less than \(10^{-70}\), so \(c_1<0\).

For each fixed native dimension use exact projective nonresonance (the established TRACE-1005 input): the projective phase vector of powers \(U_N^{kT}\) is dense on its projective torus, since a nonzero integer multiple of an independent ratio vector is again independent. It follows that one can choose arbitrarily large integers \(k=k_N\), in particular \(k_N>N\), and common phases \(\zeta_N\) such that
\(\|U_N^{h_N}-\zeta_N U_N\|\le N^{-1}\) for \(h_N=k_NT\). The choice has no controlled onset and \(h_N/N\to\infty\).

The scalar traces satisfy \(|q_{h_N}|\le |q_1|+N^{-1}\to0\), using the native short trace bound. For the actual signed echo, two unitary substitutions give \(|C_{h_N}-C_1|\le2c_0 N^{-1}\) and \(C_1\to c_1\) by fixed Egorov. For the undressed two-hop, the actual diagonal phase vectors satisfy \(\|e_{h_N}-\zeta_N e_1\|_{2,N}\le N^{-1}\); since \(\|W\|\le D\), \(|P_{h_N}-P_1|\le2D^2 N^{-1}\). The fixed row statement in Section 3 of the linked two-hop note gives \(P_1\to c_1^2\). Thus along this exact literal Pell subsequence
\[
                  q_{h_N}\to0,\qquad
                  C_{h_N}\to c_1<0,\qquad
                  P_{h_N}\longrightarrow c_1^2>0 .
\]
In contrast, the full-deck dressed two-hop from the matched-defect theorem is \(c_0^2 |q_{h_N}|^2+o(1)\to0\). This exhibits a nonzero **undressed** connected effect on the original map with all fixed-time, deck, classical transport, and projective-independence inputs intact. A proof of canonical Pell decay or of removal of the dressed covariance must use the early/Heisenberg bound on the multiplier, not just exact arithmetic \(T\mid h\). This does not claim that early multipliers share the late return.
