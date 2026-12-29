# Arbitrarily precise conditional first-moment designs on almost-full-entropy actual compatible codes

This is a distinct precision refinement of the geometric chronological winding theorem, exact source 1d143f1f149823af39a39b68b18d1be70621e918ec65875c641c0127bfd50ceb. Use its literal physical \(N=41^n,\tau=10^{-80}\), exact Bloch maps, notation \(B,\lambda,H,W_l,Q,\Pi\), and fixed macroscopic clock band \(aN\le m\le bN\), \(a>0\). As there, code tuples determine genuine distinct compatible twists, and matrices are the actual return matrices transported to the common zero fibre by their true small middle fractional-Weyl charts. There is no randomization of the unmarked original operator \(U_N\).

**Theorem.** For every \(D>0\) the almost-full-entropy distinct compatible code can be chosen so that, uniformly even after fixing *all its later index labels*, the conditional law over the first \(k=O_D(\log N)\) free pulse labels is an actual first-moment unitary design to \(O_D(N^{-D})\) both in full unnormalized Weyl trace-coordinate Gram operator norm and in diamond norm. The full actual code cardinality still satisfies
\[
  \log M=H m-O_{a,b,D}\left({m\log\log N\over\log N}+(\log N)^2\right).
\]
There are only subexponentially many twists per conditioned cylinder: the exact conditional size is \((2R+1)^{2k}\), where \(R\asymp N^{1+10^{-62}}\). In particular all these conditioned cylinders exhaust the actual full code once each, and every conditional moment of the form
\[
 \mathbb E_{\rm first\ k} \operatorname{Tr}(A V_{\rm chart})
                   \overline{\operatorname{Tr}(D' V_{\rm chart})}
\]
has the full first-moment covariance \(\operatorname{tr}_N(A D'^*)\) with absolute error \(O_D(N^{-D})\|A\|_{2,N}\|D'\|_{2,N}\), uniformly all matrices and fixed suffix choices. The word “first-moment” refers only to the balanced one-adjoint representation. Neither a unitary 2-design, a high scalar moment theorem, nor any estimate of the zero-twist trace follows.

## Nonconstant spacing, and exact conditional prefixes of the geometric loop

Let \(D_0=D+4\), \(R=\lfloor b_*N^{1+10^{-62}}\rfloor\) with fixed inflation \(b_*\) from d77a9a9c and its actual full-box traceless HS channel bound \(\rho\le1/8\). Set
\[
\begin{split}
 k&=\lceil(D_0+2)\log_8 N\rceil,\\
 g&=\lceil 2\log_\lambda R+10\log_\lambda\log(2N)+C_0\rceil,\\
 g_*&=\lceil2\log_\lambda R+(2D_0+10)\log_\lambda(2N)+C_0\rceil,\\
 G&=\lceil2\log_\lambda R+(2D_0+10)\log_\lambda(2N)+C_1\rceil .
\end{split}
\]
Take dates \(t_1=0\) and \(t_{i+1}-t_i=g_*\) for \(i\le k\), \(g\) for \(i>k\), taking \(s\) maximal with \(t_s-t_1\le m-G\). For all sufficiently large \(N\), \(s>k\). The exact balanced winding construction of 1d143 §3 applies to the whole tuple: all gaps meet its minimum injection bound, and the total span meets its finite compatible lattice separation and sharper finite/infinite seam bound. Thus the original physical returns in the true small middle charts are, up to \(O_{D_0}(N^{-D_0})\) operator error uniformly all tuples, fixed left/right unitary transforms of the single infinite loop \(W_L\) at \(L=\sum_i B^{t_i} k_i\). This holds for odd/even integer m alike. The same source gives the operator comparison using \(|L_b|^2\lambda^{-m}/N\) for the actual restored fractional translation scalar, not a phase-free truncation.

To see why only the first k gaps require widening, use the exact descending order of 1d143 §2, initially boosting all dates by one common integer if necessary so \(t_1\ge g_*\). Each exact intermediate normalized unstable unitary \(\widetilde U_i\) depends on \(k_i\) and the already chosen \(k_j,j>i\), never on any earlier label. Its target/reference base discrepancy before boost is \(x_i=B^{-t_i}\sum_{j>i}P_s^B B^{t_j}k_j\), a real stable displacement. For every \(i\le k\), the immediate next gap is \(g_*\), and the rest have at least \(g\); hence
\[
 |x_i|\le CR\lambda^{-g_*}\sum_{h\ge0}\lambda^{-hg}
             \le C R\lambda^{-g_*}.
\]
Applying the exact stable-line mixed Duhamel modulus (6) in 1d143 and its stable contraction comparison of the long fractional charts gives, without a term depending on \(s\),
\[
 \|\widetilde U_i-Q^{t_i}W_{k_i}\|
             \le CR^2(1+g_*)\lambda^{-g_*}\quad(i\le k).
\]
The complete product of the later *exact* factors
\(Y_{\rm later}=\widetilde U_{k+1}\cdots\widetilde U_s\)
is fixed when conditioning on the later labels. It does not depend on the first k. The final normalized total stable correction in the single actual loop is within \(C\tau R\lambda^{-t_1}\) of identity, uniformly even though it sees every index. Consequently
\[
 \left\|W_L-\left(\prod_{i=1}^{k}Q^{t_i}W_{k_i}\right)Y_{\rm later}\right\|
       \le C k R^2(1+g_*)\lambda^{-g_*}+C\tau R\lambda^{-t_1}
       =O_{D_0}(N^{-D_0}).
\]
Undoing the global boost conjugates the complete product by one fixed unitary, including \(Y_{\rm later}\). There is **no replacement of any later geometric factor by an independent pulse** and no accumulation of its critical-spacing error. This gives a stronger conditional result than the unconditional mean recursion of 1d143.

## Exact channel transfer and cardinality

The first k labels remain independent uniform full-box choices under the suffix conditioning. Their independent mean channels, with the displayed fixed physical conjugations \(Q^{t_i}\) and fixed exterior \(Y_{\rm later}\), have trace-free HS operator norm \(\le\rho^k\le N^{-(D_0+2)}\). For two physical unitaries at operator distance \(\delta\), their adjoint operators differ in induced HS norm by at most \(2\delta\). Thus the per-tuple exact approximation just proved, followed by the true finite middle-chart identification, transfers the complete conditional mean adjoint channel with total \(O_{D_0}(N^{-D_0})\) error. Identity and trace-free components are reducing in every factor and in the mean.

Apply the unnormalized Choi reshuffle estimate and the ancillary left/right Schmidt-rank estimate of d77a9a9c. They multiply induced HS \(2\to2\) error by at most \(N^2\) for the full unnormalized Weyl trace-coordinate Gram, and at most \(N\) for diamond norm, yielding the desired precision. By vectorization, the Gram statement gives the indicated bilinear trace covariance for every pair of matrices, uniformly over suffixes. No operator-norm restriction on the test matrices is needed after that amplification; their normalized HS norms appear. All comparisons are of finite-dimensional physical unitaries at the original compatible twists.

Finally \(s\log((2R+1)^2)\) is the exact logarithm of the full code size, as finite compatible injection was preserved. The extra total length of widened gaps is exactly \(k(g_*-g)=O_{D}((\log N)^2)\). The end guard is \(O_D(\log N)\), and \(gH=2\log R+O(\log\log N)\); integer rounding costs one further ordinary gap. This proves the claimed entropy count with no empty or duplicated tuple. Fixing a suffix then leaves exactly the stated number of distinct first-prefix choices.

The zero tuple is still one member of a conditioned cylinder of size \(\exp(O_D((\log N)^2))\). A first-moment design bound does not suppress rare scalar exceptions on this scale: for example multiplying the conditional second moment by the cylinder count gives no useful pointwise bound on a single member. A quantitative higher-moment contraction or a direct signed constraint in the original code remains necessary. The value of the literal canonical \(V_N\) is not inferred.
