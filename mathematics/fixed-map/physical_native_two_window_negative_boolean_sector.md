# A negative Boolean sector outside the known Weyl contributions

**BGS-TRACE-836.**
For the [original fixed map](fixed_map_path_model.md) at \(\tau=10^{-80}\), zero character and odd \(N\), let \(q_b=N^{-1}\operatorname{Tr}U_N^b\) and \(w(t)=16(1-4|t-3/2|)_+^2\). This result identifies a negative sector in the **exact** signed expansion of the unmarked canonical form factor. It is disjoint from the previously established near-dihedral ramp and from the three complete compensated fold families. It does not evaluate the remaining sector.

## Two windows and the signed indicator

For \(m/N\in[5/4,7/4]\), fix a canonical clock \(m\) and set \(L=\lceil m/88\rceil\), \(M=m-2L\). Choose two protected upper Weyl-grade windows of length \(L\), beginning at original dates \(0\) and \(L+a\) for \(0\le a\le M\). Let \(E_m(a)\) be the actual Boolean event that at least one of these two ordered windows occurs somewhere in the lower cyclic word. The upper and lower words are expanded with the literal coefficients of the complete kick. Let \(F_m\) be the [original full near-dihedral ramp](physical_weyl_dihedral_ramp_20261208.md), and let \(K_{2,m},K_{3,m},K_{r,m}\) be the three entire [compensated folds](physical_native_signed_weyl_fold_compensation.md), with common admissible logarithmic defect cutoffs when needed.

The signed unnormalized subtotal of \(E_m(a)\setminus F_m\), uniformly for the integer \(a\) and all canonical \(m\), is
\[
 -m\left(\sum_{b=0}^{M}|q_{a-b}|^2-1\right)+o_\tau(m).
\]
The indicator is counted once, not as the signed multiplicity of a preferred match. Since the window predicate need not be symmetric in the two words, its finite score can be complex. The formula is an estimate on that exact complex score with real leading term. All limiting order inequalities and the remainder below concern real parts. After excluding all three compensated folds as well, the normalized canonical subtotal changes by \(o(1)\). This last statement uses cancellation of each *whole* intersection \(E_m(a)\cap K_{s,m}\) in the signed sum, not an absolute intersection estimate on its individual positive and negative parts.

## A deterministic negative contribution

Choose the first \(a\) maximizing the real sum in the previous formula. This defines a deterministic class in terms of actual traces; it does not require that those traces have been numerically evaluated. The maximizer dominates the average, and positivity of the Fejér kernel on pairs of eigenangles gives
\[
 \frac{1}{M+1}\sum_{a,b=0}^M |q_{a-b}|^2\ge\frac{M+1}{N}.
\]
Indeed the \(N\) coincident eigenangle pairs in the positive kernel give the displayed lower bound. Define \(A_N=N^{-2}\sum_m m w(m/N)(\sum_{b=0}^{M}|q_{a-b}|^2-1)\) with the selected gap at each clock. The resulting signed canonical subtotal is \(-A_N+o(1)\). The preceding formulas give
\[
 \liminf A_N\ge \left(1-\frac2{88}\right)
                 \int_{5/4}^{7/4} t^2w(t)\,dt
                 -\int_{5/4}^{7/4}t w(t)\,dt
               =\frac{4963}{2640}.
\]
Thus \(V_N=4-A_N+R_N+o(1)\), with \(R_N\) the real part of the as-yet uncontrolled signed subtotal of the resulting disjoint remainder. **If** \(V_N\to8/3\), then \(\liminf R_N\ge481/880\). Neither that limit nor a positive sign for the *actual* remainder is proved.

The [Boolean window certificate](physical_native_two_window_boolean_certificate.md) proves the signed block sewing, full inclusion–exclusion, near-dihedral removal and uniform gap optimization. The [fold-intersection certificate](physical_native_two_window_compensated_intersection_certificate.md) proves that the overlaps with the existing compensated unions are harmless in the signed sum. The [replay guide](../../evidence/research/native_two_window_negative_sector/README.md) records independent finite algebra and rational checks, not a native evaluation.
