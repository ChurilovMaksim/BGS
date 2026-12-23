# Actual microscopic angular square and the bulk survival resolvent

**BGS-TRACE-1073.**

Reduction for the literal fixed-\(\tau\) map, its controlled weak-rail cut \(W=K M\), and native rank-one/logarithmic Krylov apertures. This bounds the *boundary* term of the full coherent return at scale \(1/N\); the remaining positive bulk term is still uncontrolled. It does not derive an actual native high-band upper bound.

For an arbitrary unitary \(W\) written on \(P\oplus Q\) as \(\left(\begin{smallmatrix}D&C\\B&A\end{smallmatrix}\right)\), fix \(z=\rho e^{i\theta}\), \(0<\rho<1\), and let
\[
 R=(I_Q-zA)^{-1},\qquad \mathscr F(z)=zD+z^2 C R B .
\]
The resonance density of \(A\), in the closed normalized denominator \(N\), is
\(\nu_{A,\rho}=N^{-1}\Re\operatorname{Tr}(I_Q+zA)(I_Q-zA)^{-1}\). Each eigenvalue contributes the positive Poisson density of its radius \(\rho|\lambda|\), including zero modes. Operator multiplication gives the exact Ward identity
\[
 R+R^*-I_Q=R^*(I_Q-\rho^2 A^*A)R,\quad I_Q-A^*A=C^*C .
\]
In particular
\[
 \nu_{A,\rho}(\theta)=\underbrace{\frac{1-\rho^2}{N}\|R\|_{\rm HS}^2}_{b_A(\rho,\theta)}
       +\underbrace{\frac{\rho^2}{N}\|C R\|_{\rm HS}^2}_{j_A(\rho,\theta)}.
\]
These are nonnegative pointwise. \(\|\cdot\|_{\rm HS}\) is unnormalized.

The entire boundary flux \(j_A\), not a fixed return order, is uniformly bounded according to defect rank. For \(x\in P\), let \(y=\bar z R^* C^*x\). The identity \(\bar z W^*(x,y)=(\mathscr F(z)^*x,y)\) gives by unitarity
\[
 \rho^2(1-\rho^2) C R R^* C^*=\rho^2 I_P-\mathscr F(z)\mathscr F(z)^* .
\]
The RHS is nonnegative, bounded by \(\rho^2 I_P\), and has rank exactly \(\operatorname{rank}C\). Hence for the microscopic \(\rho=e^{-a/N}\)
\[
 \|j_A\|_\infty\le\frac{\rho^2\operatorname{rank} C}{N(1-\rho^2)}
             \le C_a\operatorname{rank}C.
\]
This stays \(O_a(1)\) for any position aperture of rank one and for the previously proved logarithmic native Krylov aperture (where rank \(C\)=rank \(B\)\(\le1\), by unitarity and \(W E_{k-1}\subset E_k\)). It is uniform over all coordinate aperture choices on the actual map.

For rank one, the full closed Poisson density differs from \(\nu_{A,\rho}\) by \(O_a(1)\) in \(L^\infty\) by the earlier accretive scalar logarithm. The earlier rank-independent Krylov determinant reduction gives the same comparison for the log-native opening since its short interior poles have radius bounded below one. Thus \(\nu_{W,\rho}-b_A=O_a(1)\) pointwise in those cases. The native weak-rail cut was already an \(L^2=o(1)\) perturbation of the original closed density, so actual square UI/A2 boundedness is equivalent to that of \(b_A\), also for its average over *all* position apertures (and can conclude nothing stronger by varying the position alone). The bulk has nonnegative density and total mass at most one. For a fixed smooth physical band \(w\), the absolute band energy difference of closed density and bulk density is \(O_{a,w}(1)\) without assuming a native \(L^2\) bound: the two-sided signed multiplier compensating the radial factor has uniform convolution \(L^1\) norm by discrete second differences; pair the bounded difference with the sum of the two nonnegative densities of bounded mass. This is not an \(o(1)\) comparison for the sharp form factor.

For \(d\ge0\), the explicit Fourier coefficient of this positive bulk density is
\[
 \widehat b_A(d)=\frac{(1-\rho^2)\rho^d}{N}
       \sum_{n\ge0}\rho^{2n}\operatorname{Tr}(A^{*n}A^{n+d})
      =\frac{\rho^d}{N}\operatorname{Tr}(K_\rho A^d),
 \qquad K_\rho=(1-\rho^2)\sum_{n\ge0}\rho^{2n} A^{*n}A^n .
\]
The sign of \(d\) can be reflected by Fourier convention. Telescoping the contraction gives \(0\le K_\rho\le I_Q\) and
\[
 I_Q-K_\rho=\rho^2\sum_{n\ge0}\rho^{2n} A^{*n}C^*CA^n .
\]
This is a formulation in actual long-time survival correlations and not formal outer root-depth data. For example, an \(O(1)\) square-sum of \(\operatorname{Tr}(K_\rho A^d)/N\) weighted by \(\rho^{2d}\) would give actual A2, while a positive tail bound for \(b_A\) would give square UI. The survival trace with \(d=0\) controls only the mean, already bounded by one; it does not yield either. For all coordinate apertures the **unpropagated** actual outgoing defect family is exactly a near-tight frame:
\[
 \sum_x C_x^*C_x=(W-D_0)^*(W-D_0),\qquad
 D_0=\operatorname{diag}(W_{xx}).
\]
On the native map this equals \(I+O(N^{-1/2})\) in op norm by its one-step native diagonal bound. This algebra does not sum the long defect time series, since the separate \(A_x\) in \(A_x^{*n}C_x^*C_xA_x^n\) depend on the aperture. Likewise the flux bound is not an upper bound on the bulk.

A tempting alternative based only on the exact geometry of bare rotating apertures cannot control long survival. For the weak cut \([K,P]=0\), the ordered open word is exactly alternating \(Q_j=M^j Q M^{-j}\) with \(K_j=M^j K M^{-j}\) commuting with their own \(Q_j\). The outgoing defect \(C^*C=Q M^* P M Q\) is bare, independent of \(K\). Even keeping *all* that exact rotating-aperture and outgoing-defect information, arbitrary block-unitary intercalations include an explicit trapped example: fix the same \(M\), let \(E=(\operatorname{ran}P+M^*\operatorname{ran}P)^\perp\), so \(\dim E\ge N-2r\) and both \(E,ME\subset Q\). Extend the isometry \(ME\to E,\ M\psi\mapsto\psi\), to a unitary \(K_Q\) on \(Q\); use any prescribed unitary \(K_P\) on \(P\). Then \(K=K_P\oplus K_Q\) commutes with the aperture and \(KM\) is identity on \(E\). This has huge exact open survival and a huge angular atom although the bare rotating apertures and bare outgoing defect are unchanged. This obstruction compares only that particular candidate’s inputs; it is not the literal Jacobi kick or a counterexample to its spectral conjecture. Any upper bound by this method must use the literal deterministic \(K_j\) on their complements at long times, beyond commutation/one-step aperture geometry.
The absolute smooth-band comparison is with the same closed unitary W used to form A. Returning to the original U through a growing weak-rail cut must use the earlier smaller-radius bound or bounded-energy/UI premise; L²=o(1) alone need not control absolute energy.
