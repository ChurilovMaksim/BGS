# Fractional clipping yields a uniform small-deviation CUE bound and a quantitative growing-aperture rate

Refine the fixed-deviation cold canonical concentration 7f212e56. For \(0<\epsilon\le1/2\), set
\[
 L_\epsilon=1+\frac{\log(2/\epsilon)}{\log(2+\log(2/\epsilon))}.
\]
For the actual canonical weight and any bounded compact continuous weight having derivative of bounded variation as in that proof, uniformly in the finite dimension,
\[
 \Pr_{\rm CUE}(|V_N-v_N|>\epsilon)
       \le C\exp[-c N\epsilon^2/L_\epsilon].
\tag{1}
\]
The constants are independent of \(N,\epsilon\). For growing missing rank \(r=r_N\) with \(a_N=(r^2+1)\log(2N)/N\to0\), the actual full-matrix block completion fibre, with or without determinant calibration, satisfies for the original nonnegative canonical band
\[
 \mathbb E_{\rm open\,CUE}\sup_{W\in U(r)}
           |V_N(h_W U)-v_N|^2
       \le C a_N L_{a_N}
\tag{2}
\]
for all sufficiently large \(N\). The supremum tends to zero almost surely under any coupling across distinct dimensions, and obeys the corresponding deterministic upper diagnostic for every prescribed closed unitary. This complements the independent fixed-rank sharper Sobolev reference rates; (2) is not asserted optimal for fixed rank or to remove the logarithmic gap to the square-root barrier.

The key is fractional rather than discontinuous deletion at the occupancy threshold; the independent review of 7f212e56 also derives this same fractional cap. We keep the original observable unchanged in the conclusion.

## Proof

Use the true finite projection unit-bin count bound \(\Pr(n_i\ge q)\le C e^{-c q^2\log(2q)}\), the negatively associated bin counts, and the original pair kernel bound \(|J_N(x)|\le C_w/(1+\operatorname{dist}_N(x,0)^2)\) proved in 7f212e56. Tail summation gives, for fixed \(t=1\) and large \(K\),
\[
 \sup_{N,i}\left\{\mathbb E e^{n_i^2{\bf1}_{n_i>K}}-1
                  +\mathbb E[n_i^2{\bf1}_{n_i>K}]\right\}
              \le C_1e^{-c_1 K^2\log(2K)} .
\]
Choose \(K=\lceil A\sqrt{L_\epsilon}\rceil\) with a large enough absolute constant \(A\) (depending on the fixed kernel bound). Then \(K^2\log(2K)\ge c A^2\log(2/\epsilon)\), uniformly after increasing \(A\) for the bounded range of \(\epsilon\); the displayed bound is at most \(\epsilon/C_2\) with any prescribed absolute \(C_2\). The exact negative association product bound and Chernoff imply
\[
 \Pr\big(N^{-1}\sum_i n_i^2{\bf1}_{n_i>K}>\epsilon/C_3\big)
           \le e^{-c'\epsilon N}.
\tag{3}
\]

Replace the raw counting measure temporarily by a weighted measure \(\mu_K\): in each bin multiply every atom by \(\min(1,K/n_i)\), with empty bins assigned zero mass. Its total mass in each bin is at most \(K\), and the difference from the original measure is positive and supported on high bins. Consequently the same high-low and high-high pair comparison as in (7) of the parent bounds the absolute difference of the original statistic and \(N^{-1}\iint J_N(x-y)d\mu_K(x)d\mu_K(y)\) by \(C_w'N^{-1}\sum_i n_i^2{\bf1}_{n_i>K}\). Its mean error and probability tail are controlled by the preceding estimates.

Unlike whole-bin deletion, the weighted statistic is Lipschitz \(C_w K/N\) under a one-point replacement. Indeed inserting one point into a bin of occupancy \(n<K\) changes weighted total variation by one; if \(n\ge K\), old weights drop from \(K/n\) to \(K/(n+1)\) and the new point weighs \(K/(n+1)\), so the total variation change including existing atoms is at most \(2K/(n+1)\le2\). The same holds for deletion. One replacement affects at most two bins and total weighted variation at most four. The absolute interaction with either the old or the new weighted measure is bounded by \(C_w K\) for every position by the summable kernel. The difference of their pair integrals is bounded by telescoping one measure at a time. This covers multiplicities and threshold cases, without imposing continuity through bin boundaries. Apply the genuine finite-rank determinantal bounded-difference concentration (Pemantle–Peres, Theorem 3.4/3.5, Proposition 6.2) with scale \(K/N\); the resulting fixed \(\epsilon\) deviation bound is \(C e^{-c\epsilon^2N/K^2}\), also for moving \(K,\epsilon\). Absorb the mean error and the \(e^{-c\epsilon N}\) tail (3), proving (1).

For the completion rate, cover \(U(r)\) in operator norm by mesh \(\delta=\epsilon/(C r\sqrt N)\), cardinality at most \((C r^2\sqrt N/\epsilon)^{2r^2}\). For each point of this net the reference completion is exactly CUE. The true band is nonnegative, and \(|\sqrt V(U)-\sqrt V(U')|\le C_w\sqrt N\|U-U'\|_1\) for its full trace row, as in the parent. Since \(v_N\) is uniformly bounded, if the band values at the net points differ from \(v_N\) by at most \(\epsilon/2\), the entire fibre differs by at most \(\epsilon\) (enlarge the absolute mesh denominator so that the square-root error is sufficiently small). This uses no prior upper bound on the values away from the net. Set
\(\epsilon_N=A_0\sqrt{a_N L_{a_N}}\), for \(A_0\) a sufficiently large fixed constant. When \(a_N\to0\), \(\epsilon_N\le1/2\) eventually, \(L_{\epsilon_N}\le C L_{a_N}\), and \(\log(1/\epsilon_N)=O(\log N)\) since \(a_N\ge\log(2N)/N\). The exponent in (1), with deviation \(\epsilon_N/2\), beats the net logarithm plus \(p\log N\) for any specified fixed \(p\) by choosing \(A_0\) sufficiently large once. Thus \(\Pr(\sup_W|V_N-v_N|>\epsilon_N)\le C_p N^{-p}\). The deterministic bound \(0\le V_N\le C_wN\) provides (2) upon choosing \(p\ge4\); summability also proves almost-sure convergence. There is no norm of an unknown singular native ensemble in this estimate, which is against the genuine finite CUE reference, and no implication that the native block achieves the bound.
