# Exact finite-log pair-clock window commutator cost for actual two-copy near-common resonances

**Registry:** BGS-TRACE-1810. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Necessary inequality, not a higher-copy gap.** At literal fixed physical \(\tau\), \(N=41^n\), work on the true four-leg balanced degree-two tensor Hilbert space, with the two primitive collective holonomies \(R_l\), \(l=e_1,e_2\), and the actual total clock \(Q_{\rm all}\). Fix an ordered opposite-sign pair A (one outgoing and one incoming); \(Q_A,R_l^A\) act on precisely that pair. Let \(P_A\) be its normalized identity-line projection tensored with spectator identity. This uses the new independent-subset-clock pair estimate in native-dyadic-sublattice-spectator-clock-intersection.md with \(s=1\). We neither assume that an arbitrary common-phase cluster has an independent pair clock nor infer small projected collective defects from the common phase.

For \(J\ge1\) set the exact sine taper
\[
 a_j=\sqrt{2/(J+1)}\sin(\pi(j+1)/(J+1)),\quad
 0\le j<J,\quad a_{-1}=a_J=0,\quad\sum_j a_j^2=1 .
\]
Define \(\mu_J=4\sin^2(\pi/(2(J+1)))\). For any unit vector X and the actual primitive collective defects \(e_l(X)=\|(R_l-I)X\|\), write
\[
 \mathcal C_{A,J}(X)
 :=\sum_{l=e_1,e_2}\sum_{j=0}^{J-1}a_j^2
       \big\|((R^A_{B^{-j}l})^* R^A_l-I)X\big\|^2 .
\]
The product here is the true pair action of two actual holonomies, not a growing-winding scalar-symbol substitution. We prove
\[
 \boxed{\quad
 \|(I-P_A)X\|^2
 \le C\log^2N\left(\sum_l e_l(X)^2
                  +\mathcal C_{A,J}(X)+\mu_J+N^{-2\beta}\right)
 \quad}                                                     \tag{1}
\]
for a fixed \(\beta>0\), uniformly in J, A, and the vector X. J appears solely in the exact spectral window, not in an additional holonomy approximation; the fixed inverse-power error is from the actual two-winding intersection estimate at \(s=1\).

## 1. Exact continuous family of pair phase windows

For \(\theta\) on the unit circle with uniform angular probability, define the polynomial of the actual pair clock
\[
 F_\theta(Q_A)=\sum_{j=0}^{J-1}a_j e^{-ij\theta}Q_A^j,\qquad
 Y_\theta=F_\theta(Q_A)X .
\]
It need not be a positive operator or an orthogonal projector. Exact Fourier orthogonality nevertheless gives, for any vector Z,
\[
 \int\|F_\theta(Q_A)Z\|^2\,d\theta/(2\pi)=\|Z\|^2,
 \quad
 \int\|(Q_A-e^{i\theta})Y_\theta\|^2\,d\theta/(2\pi)=\mu_J .
\]
For the second identity reindex the two sums. The coefficient at time j is \((a_j-a_{j+1})Q_A^{j+1}X\), with endpoints \(j=-1,J-1\); Parseval gives \(\sum_{j=-1}^{J-1}|a_j-a_{j+1}|^2\). The sine vector and its exact path Dirichlet second-difference eigenvalue give precisely \(\mu_J\). Thus pair phase localization is controlled in an integrated squared sense without imposing an independent pair eigencondition on X.

Since P_A commutes with Q_A, the same integrated norm equality gives
\[
 \int\|(I-P_A)Y_\theta\|^2\,d\theta/(2\pi)=\|(I-P_A)X\|^2 .
\]
Apply the homogeneous new one-subset-clock opposite-sign pair estimate (dyadic companion, \(M=2\), formula (7)) to each \(Y_\theta\) at pair clock phase \(e^{i\theta}\). Its fixed residual error is proportional to \(\|Y_\theta\|\). Square using Cauchy--Schwarz and integrate. The collective defect on \(Y_\theta\) is exactly
\[
 (R_l-I)Y_\theta
 =F_\theta(Q_A)(R_l-I)X+[R_l,F_\theta(Q_A)]X .
\]
The first term's integrated square is exactly \(e_l(X)^2\); the second term is **not** known small. Parseval yields the precise cost
\[
 \int\|[R_l,F_\theta(Q_A)]X\|^2\,d\theta/(2\pi)
              =\sum_{j=0}^{J-1}a_j^2\|[Q_A^j,R_l]X\|^2 .
\]
By true covariance on the selected pair, \(Q_A^{-j}R_lQ_A^j=R_l^{A^c}R_{B^{-j}l}^A\), while \(R_l=R_l^{A^c}R_l^A\), with the spectator factor unitary and commuting with the pair. Multiplying the commutator by \(Q_A^{-j}\) and then removing the spectator and pair unitary factors therefore gives
\[
          \|[Q_A^j,R_l]X\|
               =\|((R_{B^{-j}l}^A)^*R_l^A-I)X\|.
\]
This holds at every integer j; no multiplicativity approximation involving the growing winding \(B^{-j}l\) is used. Combining the exact integrated relations with the squared subset-clock estimate proves (1).

## 2. On the true complementary common-clock near-modes

Suppose \(X\perp\mathcal P_{N,2}\), the two place-permutation vectors, and that \(r_{\rm all}=\|(Q_{\rm all}-z)X\|\) and \(e_{e_i}(X)\) are \(o(1/\log N)\) along a sequence. Then \(\|P_A X\|=o(1)\). Indeed the normalized pair identity is fixed by all actual conjugations. We may write \(P_A X=\mathbf1_A\otimes B\) with B traceless on the remaining adjoint pair: its scalar component vanishes by orthogonality of X to the corresponding permutation vector. The total-clock and collective primitive defects project to the one-copy defects of B. The actual phase-uniform one-copy anchor gap TRACE1551 applies, using the fixed generation of \((7,0),(0,1)\) from \(e_1,e_2\) by true subcritical multiplicativity. Its finite-word inverse-power error is homogeneous in \(\|B\|\) and is absorbed. Hence
\[
 \|P_A X\|\le C\log N\,(r_{\rm all}+e_{e_1}(X)+e_{e_2}(X)).
\]
Choose \(J=\lceil C_0\log N\rceil\) with a sufficiently large fixed \(C_0\) in (1). Then \(\mu_J\log^2N\) is as small as desired. Formula (1) now implies
\[
       \boxed{\quad \mathcal C_{A,J}(X)\ \ge\
                         c/(\log N)^2 \quad}               \tag{2}
\]
eventually, for each chosen opposite-sign pairing A. Its constants do not depend on the common phase z or any individual spectral spacing. The same conclusion holds quantitatively at sufficiently small \(O(1/\log N)\) common and primitive defect thresholds. Thus any proposed strengthening that partitions a common near-charge vector into short independent pair-phase windows must control this exact total **coherence cost**, rather than assuming projected anchor defects small. To obtain a contradiction for the high sector it would suffice to prove an actual upper \(o((\log N)^{-2})\) for the cost on such common near-modes (or a sufficiently smaller constant/shape-dependent upper); (1) by itself supplies no such upper.

## 3. Leading classical constraints do not force vanishing pair cost

There is a useful exact classical check of the nature of the missing estimate. Use the genuine nonpaired invariant joining of TRACE1293, pushed into conjugacy coordinates of the literal F. Its four marginals are the actual invariant measure \(\mu=h_*m_{\rm area}\), the signed conjugacy totals agree, and all four endpoints are distinct almost surely. It is not a family of claimed quantum modes. For the chosen opposite-sign pair A let \(v\) be its h-coordinate difference, and let \(\sigma\) be the resulting law. Invariance of the joining gives \(L_*\sigma=\sigma\).

We claim \(\sigma(\operatorname{Fix}L)=0\), where \(\operatorname{Fix}L=\{0,1/2\}^2\) exactly. The atom v=0 is absent by distinctness. If a nonzero fixed half-torsion s had positive mass, restrict and normalize the joining to that event; it is invariant. Both selected endpoint marginals of this component are invariant under L and absolutely continuous with respect to the original \(\mu\), since the event has positive original mass. The actual physical area law is mixing and h is a conjugacy, hence \(\mu\) is ergodic; each restricted marginal must therefore equal \(\mu\). The condition \(v=s\) now forces \(\mu\) invariant under translation by s. The actual nonzero Fourier means at both primitive e1,e2 (TRACE1613 §2, source TRACE1426) exclude every nonzero half-torsion s. This proves the claim.

The classical analogues of the true pair product-defect energies, for a fixed j, are
\[
 I_{j,l}=\int |e((l-B^{-j}l)\cdot v)-1|^2\,d\sigma(v)
       =2-2\Re\int e(l\cdot v)\overline{e(l\cdot L^j v)}\,d\sigma(v).
\]
The relation \(B^{-j}=(L^T)^j\) fixes this Fourier orientation. Write \(f_l(v)=e(l\cdot v)\) and let \(P_{\rm inv}\) be the orthogonal projection in \(L^2(\sigma)\) onto L-invariant functions. By the elementary unitary mean ergodic theorem the Cesàro mean of the correlation tends to \(\|P_{\rm inv}f_l\|^2\). The same holds for the weighted mean with the sine-square weights \(a_j^2\): their sum is one, maximum \(O(1/J)\), and successive differences \(O(1/J^2)\); finite Abel summation applied to the correlation partial sums after subtracting their Cesàro limit gives the claim (the contribution of finitely many first terms tends to zero and the remaining partial sums are o(j)). Consequently
\[
 \lim_{J\to\infty}\sum_{l=e_1,e_2}\sum_{j=0}^{J-1}a_j^2 I_{j,l}
         =\sum_l 2(1-\|P_{\rm inv}f_l\|^2)>0 .
\]
If both nonnegative terms vanished then both primitive characters would belong to the invariant subspace (they have norm one). Their invariance forces \(Lv=v\bmod\mathbb Z^2\) \(\sigma\)-almost surely, contradicting the absence of fixed torsion just proved. This shows that the leading *actual* classical common-clock/holonomy/flat-marginal constraints are compatible with positive, not small, pair phase-window commutator cost. It is not a statement that these classical measures are attained by quantum near-modes, nor does the fixed-j scalar-symbol calculus justify taking the quantum growing-log J limit through this formula. It isolates why an upper on (2), if true for quantum candidates, must exploit structure beyond those leading classical constraints.

No uniform direct higher-copy broad monitored gap, Heisenberg-time Haar or pinned BGS is obtained here.
