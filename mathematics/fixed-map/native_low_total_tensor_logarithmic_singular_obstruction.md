# Native low-total tensor aperture has logarithmically long non-invariant survival

**Registry:** BGS-TRACE-1259.

**Rigorous obstruction to a uniform single-step or fixed-block singular gap**, not to spectral-radius or longer-block contraction. For the literal U_N and two-copy adjoint \(Q_N=\operatorname{Ad}(U_N)^{\otimes2}\), let \(P_R\) project in the physical Weyl tensor basis onto total residue labels \(|\operatorname{center}(u+v)|_*\le R_N\), where \(R_N\asymp \tau N\) with any fixed positive constants, \(\tau=10^{-80}\), \(|w|_*=\max(|w_q|,|w_p|/\sqrt2)\) on centered residues. Let \(\Pi\) be the orthogonal projection onto the two exact permutation invariants \(I\otimes I\) and Swap, which lie inside this total-zero space. There is a fixed \(L>1\), independent of N and arbitrarily close to the bare expansion \(\lambda=3+2\sqrt2\) at the actual tiny coupling, such that for every \(0<\epsilon<1\),
\[
 \inf_{1\le h\le(1-\epsilon)\log_L N}
       \|(P_RQ_NP_R)^h(P_R-\Pi)\|_{2\to2}
       \ \ge\ 1-O_\epsilon(N^{-\epsilon}/\tau).               \tag{1}
\]
The same obstruction holds for unwrapped total-label paths with the physical low-total residue aperture. In particular the desired low-total aperture cannot have an N-uniform singular contraction in any fixed number of physical steps, even off its two invariants. A growing block of at least logarithmic length remains possible. The proof is an exact finite Weyl weighted-moment estimate, without growing-time Egorov.

## 1. Exact one-copy radial label moment

Take the complete normalized HS Weyl basis on the physical finite End space. Write \(T_N=\operatorname{Ad}U_N\), \(A=S^T\), and \(D_A\) its exact cat permutation of Weyl residues, including unit phases. On centered residues let \(r(w)=(1+|w|_*^2)^{1/2}\), and denote multiplication by r as R. Reduction modulo N cannot increase the centered coordinate sup norm. Therefore \(r(\operatorname{center}(Aw))\le\lambda r(w)\) by the adapted eigenframe norm identity, and
\[
                   \|R D_A f\|_2\le\lambda\|R f\|_2 .        \tag{2}
\]
The finite adjoint kick is exactly \(e^{\tau G_N}\) with elementary Weyl shifts v in the fixed symbol support, coefficients of modulus \(2N|\widehat g_v|\,|\sin(\pi\omega(v,w)/N)|\), and harmless Weyl reduction signs. These are bounded by \(C_v r(w)\) uniformly, since \(|\sin t|\le |t|\) with the centered w and \(|\omega(v,w)|\le C|v|_* |w|_*\). The radial function is Lipschitz on the finite torus with its shortest-coordinate sup metric: in particular
\[
 |r(\operatorname{center}(w+v))-r(w)|\le |v|_* .
\]
One way to see this is that the two centered coordinate magnitudes are exactly the circle distances to 0 in the corresponding scaled coordinates; each distance varies by at most the displacement magnitude. Their maximum does as well, and \(x\mapsto\sqrt{1+x^2}\) is 1-Lipschitz. Thus the commutator with each elementary weighted shift has operator bound relative to the radial moment, and summing the fixed finite support gives
\[
                       \|[R,G_N]f\|_2\le C_g\|Rf\|_2,       \tag{3}
\]
where \(C_g<\infty\) depends only on the literal fixed symbol. For example the exact support bound \(|v|_*\le9,\sum|\widehat g_v|<2\) and \(|\omega(v,w)|\le14|w|_*\) allow \(C_g=2000\). The finite generator is skew-adjoint; differentiating the exact finite evolution,
\[
 \frac{d}{dt}\|R e^{tG_N} f\|_2^2
   =2\operatorname{Re}\langle R e^{tG_N}f,[R,G_N]e^{tG_N}f\rangle
   \le2C_g\|R e^{tG_N}f\|_2^2 .
\]
The analogous backward bound follows by time reversal. Gronwall and (2) prove for all h≥0
\[
                 \|R T_N^h f\|_2\le L^h\|Rf\|_2,\qquad
                   L=\lambda e^{C_g|\tau|}.                \tag{4}
\]
This uses only the exact finite midpoint Weyl sine, no approximation to the operator. Its radial tail implication for any fixed nonzero e, with \(f=W_e\) unit HS norm, is
\[
       \|1_{|w|_*>R_N/2}T_N^h W_e\|_2
                     \le 2 L^h r(e)/R_N .                  \tag{5}
\]

## 2. Non-invariant initial tensor inside total zero

Take \(e=e_1\), \(f_0=W_e\otimes W_{-e}\), with the phases chosen so \(W_{-e}=W_e^*\). This is a unit vector in the normalized tensor HS space, lies in total zero, and is orthogonal to \(I\otimes I\). The normalized inner product of Swap with \(I\otimes I\) is \(1/N\), and the normalized inner product with \(f_0\) has magnitude \(1/N\), by \(\operatorname{Tr}((X\otimes Y){\rm Swap})=\operatorname{Tr}(XY)\). Orthogonalize against the permutation space, setting \(f=(I-\Pi)f_0/\|(I-\Pi)f_0\|_2\); the denominator is \(\sqrt{1-1/(N^2-1)}\), bounded below uniformly for N≥3. Both permutation tensors lie in P_R (the exact Weyl expansion of Swap is total zero), and are fixed by Q_N. Hence f is a unit vector in the claimed non-invariant aperture, actually already total zero.

At every time h the uncompressed evolved \(Q_N^h f_0\) is a simple tensor \(T_N^h W_e\otimes T_N^h W_{-e}\). If its total centered residue lies outside R_N, at least one factor label lies outside R_N/2, by the triangle inequality and reduction. Both factor coefficient vectors have norm one. The union bound for their squared coefficient mass, followed by (5), gives
\[
               \|(I-P_R)Q_N^h f\|_2\le C L^h/R_N.           \tag{6}
\]
The fixed invariant correction gives no contribution outside P_R at any clock.

## 3. Survival under repeated physical apertures

Set \(A_R=P_R Q_N P_R\), a contraction. Since f lies in P_R, a direct telescoping/induction gives
\[
 \|A_R^h f-Q_N^h f\|_2
 \le\sum_{t=1}^h\|(I-P_R)Q_N^t f\|_2
 \le C L^h/R_N .
\]
Indeed \(A_R\) on its range equals \(P_R Q_N\); at each step compare \(A_R^t f\) to \(Q_N^t f\), use contractivity of \(P_R Q_N\), and add the single removed tail. The geometric series is bounded by a fixed multiple of its last term. Since \(Q_N^h\) is unitary and f has norm one, for \(h\le(1-\epsilon)\log_L N\) the lower bound is \(1-O(N^{1-\epsilon}/R_N)=1-O_\epsilon(N^{-\epsilon}/\tau)\). This proves (1), uniformly over the entire logarithmic interval. The same reasoning for \(W_e\otimes I\) would give a simpler obstruction, but the present f starts in the genuinely relative total-zero sector off both invariants.

This obstruction is consistent with the existing exact one-step singular gap TRACE659 of the much smaller *exact* total-zero stochastic compression. In fact TRACE659 and unitary orthogonality say that for its non-permutation relative subspace, the leakage from exact total-zero has squared norm bounded below by a fixed positive number \(1-(1-c)^2\). The present result shows that those nonzero-total excursions can remain **inside the low-total aperture** with almost unit norm throughout many clocks; they are not negligible merely because the exact-zero compression mixes. No conclusion about the full chronological return of all excursions, spectral radius of the compressed operator, or contraction of blocks longer than the stated logarithmic range is drawn. This is a precise obstruction to transferring the exact-zero gap into a fixed-block low-total aperture contraction; it does not rule out a different anisotropic weighted norm or a logarithmically growing block strategy.


## 4. A genuine non-permutation classical trapped continuum in the full low-total Green aperture

There is an independent geometric obstruction to proving total-label escape solely by a no-trapped-orbit claim. In the native kernel orientation the literal classical map is \(F=\Phi_\tau L\), where \(L=S^{-1}\) and \(\Phi_\tau\) is the Hamilton flow of \(-g/(2\pi)\) for time \(\tau\), by the admitted four_branch_parametrix.md. The physical stationary conjugacy \(\chi\) of physical_homoclinic_weights.md W4 is the same for the inverse orientation, so \(F\chi=\chi L\). Use the physical adapted norm
\[
 |(q,p)|_{\mathrm{ph},*}=\max(|q|/\sqrt2,|p|)
\]
(the sum of absolute coordinates in the two eigenvectors \((\sqrt2,\pm1)\)). Rotation by the fixed symplectic J maps this to the Weyl-label norm \(|\cdot|_*\) up to the harmless sign convention. For the actual symbol the Fourier support \(|v_q|\le9, |v_p|\le1,\sum_v|\widehat g_v|<2\) was recorded in TRACE659, so the Hamiltonian velocity has \(|\dot q|\le2,|\dot p|\le18\) in those time units. Consequently the real lifted map difference \(f=F-L\) has \(\|f\|_{\mathrm{ph},*}\le18\tau\) uniformly. This uses the physical orientation with kick after the cat; the resulting trapped set is invariant under both F and its inverse.

Write the periodic near-identity lifted conjugacy as \(\chi(z)=z+u(z)\). Its exact conjugacy equation \(u(Lz)-Lu(z)=f(\chi(z))\) has the bounded two-sided Green solution on stable and unstable eigencomponents. Each component of the right side is bounded by \(18\tau\). Thus
\[
 \|u\|_{\mathrm{ph},*}
   \le18\tau\left[(\lambda-1)^{-1}+(1-\lambda^{-1})^{-1}\right]
   <26\tau .                                                \tag{7}
\]
The lift is the actual near-identity stationary lift (if necessary the integer lift convention is fixed by the bounded correction); bounded solutions of the homogeneous toral eigen-coordinate recursion are unique. The Green bound is independent of any differentiability or Hölder estimate for \(\chi\).

Choose arbitrary four conjugacy labels \(z_1,z_2,z_3,z_4\in\mathbb T^2\) satisfying the signed parallelogram equation \(z_1+z_2-z_3-z_4=0\pmod{\mathbb Z^2}\), and let \(x_i=\chi(z_i)\). At every integer clock j their physical signed total difference, reduced modulo \(\mathbb Z^2\), has
\[
 \left|\operatorname{center}\left(F^j x_1+F^j x_2-F^j x_3-F^j x_4\right)\right|_{\mathrm{ph},*}
 \le \sum_{i=1}^4 |u(L^jz_i)|_{\mathrm{ph},*}
 <104\tau.                                                  \tag{8}
\]
Here the bare labels retain their exact signed sum in the integer lattice, and coordinate reduction can only decrease the adapted norm. In the fourfold classical physical chord variables for the tensor of two adjoint maps, the scaled total Weyl covector is precisely the fixed J rotation of this signed physical difference (with the respective plus/minus assignment, and consistent overall sign). Thus (8) lies strictly within the classical low-total aperture of radius \(R_N/N\ge240\tau\) used by the total-label Green cutoff (typical \(R_N=2(J_0+O(1))\) with \(J_0\ge240\tau N\)); this holds at every clock, not just a logarithmic interval.

Varying \(z_1,z_2,z_3\) freely and setting \(z_4=z_1+z_2-z_3\) gives an embedded topological six-torus of such trapped quadruples under the homeomorphism \(\chi^{\times4}\). The two permutation diagonals are only proper four-dimensional subsets of it. Thus the classical low-total trapped set contains a genuine non-permutation continuum. This does not identify its symplectic regularity, total invariant measure in the ambient eight-dimensional phase space, or the long-time quantum singular values. In particular a quantum FUP on a sufficiently thin transverse neighborhood, or signed oscillatory transfer, may still work; one cannot justify it merely by excluding all non-permutation classical trajectories from the low-total aperture. This is an explicit geometric boundary alongside the rigorous growing-block quantum survival (1), not an obstruction to every possible tensor contraction mechanism.


### Positive half-pressure on this trapped set

This trapped six-torus is conjugate to the triple toral map \(L\times L\times L\) by the parameterization \((z_1,z_2,z_3)\mapsto(\chi z_1,\chi z_2,\chi z_3,\chi(z_1+z_2-z_3))\); its topological entropy is therefore \(3\log\lambda\). The full four-factor physical hyperbolic unstable Jacobian has log equal to the sum of four physical unstable log multipliers, up to fixed metric coboundaries. By the explicit adapted cone/slope bounds in physical_homoclinic_weights.md W5, each one-step multiplier in an unstable eigen-coordinate metric is at most \(\lambda+10^{-40}\) (a deliberately broad margin over the stated tiny derivative perturbation). The opposite signed endpoint convention is conjugate by a fixed coordinate reflection and makes no change to the integrated log multiplier. Consequently on the invariant trapped six-torus the variational pressure of minus one half the full unstable log Jacobian satisfies
\[
        P_{\rm trap}(-\tfrac12\log J^u_{\rm fourfold})
          \ \ge\ 3\log\lambda-2\log(\lambda+10^{-40})>0 .
\]
For this lower bound use the pushforward of Haar on the three independent bare labels, an invariant maximizing entropy measure on the trapped subset. In particular enlarging to the entire low-total trapped set cannot give a negative pressure. Thus a usual sufficient open-hyperbolic escape criterion based only on negative half-unstable pressure is unavailable for this tensor aperture. This is not a theorem excluding quantum fractal uncertainty or signed cancellation at positive pressure.


## 5. Exact leakage makes direct zero-total compression insufficient

At the literal zero twist the already proved [uniform relative chord gap](physical_native_raw_uniform_chord_gap.md), TRACE-659, applies to the actual total-zero block: if \(P_0\) is the exact total-residue-zero projection and Π the two permutation invariants, then \(P_0Q_NP_0\) is the actual bistochastic squared Weyl transition in the relative basis. For every \(f\in\operatorname{Ran}(P_0-\Pi)\), \(\|P_0Q_NP_0 f\|\le(1-c)\|f\|\). By exact unitarity, \(\|(I-P_0)Q_NP_0 f\|^2\ge[1-(1-c)^2]\|f\|^2\). Equivalently the positive forward-then-backward leakage compression \(P_0Q_N^*(I-P_0)Q_NP_0\) dominates \([1-(1-c)^2]I\) on this relative complement. Its trace there is at least \([1-(1-c)^2](N^2-2)\). Thus the off-block excursions cannot be discarded by treating their norm as perturbatively small. This is a norm statement at the original zero twist, not a bound for the signed chronological return through the off-block sectors or for an arbitrary translated coupling.
