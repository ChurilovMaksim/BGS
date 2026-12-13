# A deterministic reverse interval forces raw signed cancellation

12 December 2026. Proof for independent audit. A = **raw_asynchronous_couplings**, R = **raw_synchronized_analytic**, J = **raw_angular_rank_frontier**, C = **raw_synchronized_critical**. Same physical map, fixed literal coupling, odd N, unaltered rooted coefficients, \(m\asymp N\). This test compares the **same physical coordinates** at oppositely directed times. It does not reflect momentum. No random choice of matching or averaging of clocks is used.

## 1. Statement

Use A's \(V_0(x,y)=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\),
\[
 S_B(x,y)=\sum_{j,k\bmod m} b_{jk} V_0(x_j,y_k),\qquad
 L_B(t;D)=\sum_{X,Y}\beta(x)\overline{\beta(y)} D(X,Y)e^{-tS_B(x,y)},
\]
for an arbitrary doubly stochastic B, \(x=HX,\ y=HY,\ x_j=F^j x,\ y_k=F^k y\). Take a sufficiently large fixed constant \(C_*\), \(b=\lceil C_*\log N\rceil\), and define
\[
 \mathcal R(B)=\max_{\ell,\mathcal P}
            \sum_{I\in\mathcal P}\min_{j\in I} b_{j,\ell-j},
\]
where \(\mathcal P\) ranges over disjoint cyclic intervals of b consecutive dates, with **one common** offset \(\ell\bmod m\). Zero is allowed. Uniformly in B and \(0\le t\le1\),
\[
 \boxed{\displaystyle |L_B(t;D)|
     \le C N^2 e^{-ct\mathcal R(B)}\|D\|_{\mathcal A_m}.}                  \tag{V1}
\]
The same bound holds for distinct primitive orbits in rooted convention. In particular:

* Exact reversal \(k=\ell-j\) gives \(C N^2 e^{-ct m/\log N}\). More generally it suffices that some fixed positive **fraction of the weight in each row** is on that reverse edge; the remainder may be coupled arbitrarily.
* For any fixed \(t>0\) a single stretch of \(C_A\log^2N\) reverse matches suffices for \(O_A(N^{-A})\) at a unit-Wiener mark, no matter how the rest of the permutation is chosen. This remains true with a fixed positive lower fraction on those edges instead of complete matches.
* For small fixed \(t>0\) and \(D=1\) the corresponding complete **absolute** sum is at least \(\exp((2P-2t)m+o(m))\) by A §1. Thus the bound is signed. It does not follow by removing a small family of near-reversals in absolute mass.

With \(L_0(D)=L_B(0;D)\) and \(\|D\|_{\mathcal A_m}\le1\), one also has
\[
 2\int_0^1 t L_B(t;D)\,dt
  =\frac{2L_0(D)}{m^2}
       +O\!\left(\frac1{\log N}
           +\min\left\{1,\frac{\log^2N}{(1+\mathcal R(B))^2}\right\}\right).       \tag{V2}
\]
The same holds on distinct primitive orbits, with either choice of \(L_0\). In particular for exact reversal and \(D=1\), the only leading term is \(2|\operatorname{Tr}U_N^m|^2/m^2\), with \(O(1/\log N)\) error. This does not evaluate that unmasked trace.

## 2. Reversing the conjugate carrier

Rotate the second root to set \(\ell=0\); this preserves the bare Fourier norm, the coefficients and the primitive restrictions. Put \(w_j=y_{-j}\), so the forward map of the synchronized pair \((x_j,w_j)\) is
\[
                    T(x,w)=(F x,F^{-1} w).
\]
Set \(a_j=b_{j,-j}\). Subtract these entries from B, and assign independent harmonic labels to the remaining edges exactly as in (A3), with Poisson means \(t b_{jk}\) there. If \(n_j\) is the total row label at j and \(p_j\) the total column label at \(-j\), the product for each realization is a synchronized product at \((x_j,w_j)\) with masks
\[
          f_j(x,w)=e(n_j\cdot x-p_j\cdot w)\, e^{-t a_j V_0(x,w)}.          \tag{V3}
\]
The row totals are independent with laws \(p^{(1)}_{t(1-a_j)}\) of Poisson sums of unit harmonics; the column totals have those same independent marginals. No independence **between** the two lists is required. Expectation in (V3) recovers exactly \(e^{-tS_B}\).

We specify the reversal in R5–R11. On the reversed pair use the ordinary (not conjugate) product of the two frame measures and write \(A_j=\int f_j\,dM\). The retained finite-dimensional word has steps
\[
                     \mathcal M_j=(V\otimes V^*) A_j                       \tag{V4}
\]
on the evolving character fibres; use the identity in place of \(A_j\) on omissions. Here V denotes the appropriate forward physical step on the first fibre and the adjoint is the inverse step on the second fibre, with the character chosen for the original conjugate trace. To verify this, first expand a finite set of Fourier monomials \(e(k\cdot x+l\cdot w)\). The first factor inserts \(V W_k\); the original conjugated factor inserts \(\overline{V W_{-l}}\) at date \(-j\). Transpose the entire second trace, reversing its order. The latter step becomes \(W_l V^*\), including its original real Gaussian coefficient from R5. Thus the paired step is initially \((V\otimes I)A_j(I\otimes V^*)\). Grouping the adjacent free factors cyclically gives (V4), at which the input w really is \(y_{-j}\). This is an exact identity of traces, including the evolving fibres; transposition is not complex conjugation of the whole expression. The two label characters in R6 are still arbitrary. Absolute Fourier convergence and the R5 cutoff justify summing all monomials.

The same argument in the transverse product pairs the edge at j with the **transpose of the conjugate** edge at \(-j\). On the latter edge the carrier value for the mark is at the original input \(y_{-j}\), now the output. R8 is an estimate on this edge kernel and is unchanged by the transpose, with the same evaluation point. In R10 the left and right sections of that copy swap; consecutive complement products are transposes of the original products in their original order, so their \(C(.22)^n\) estimate is unchanged. The order-\(\sqrt h\) correction remains odd. Thus R10–R11 apply to this reversed ordering with all the same uniform bounds when the masks have a common strip bound. The unmasked scalar is still \(\beta(x)\overline{\beta(y)}\). The treatment of unbounded label sizes in (V3) is given in §5.

## 3. Two tests force localization, but not at a single center

For a retained word let \(v_{j+1}=\mathcal M_jv_j\) with initial norm one. Write \(d_j=\|v_j\|^2-\|v_{j+1}\|^2\ge0\) and \(d\mu_j(x,w)=\langle v_j,dM(x,w)v_j\rangle\), a positive measure of mass \(\|v_j\|^2\). On a pair of consecutive retained dates with \(t a_j,t a_{j+1}\ge u>0\) and \(|n_j|+|p_j|\le N^{1/20}\),
\[
    \int \{V_0(x,w)+V_0(Fx,F^{-1}w)\}\,d\mu_j
        \le C\big[(d_j+d_{j+1})/u+N^{-1/2}\big].                         \tag{V5}
\]
Indeed frame compression gives \(d_j\ge\int(1-|f_j|^2)d\mu_j\ge c u\int V_0\,d\mu_j\), and likewise at \(j+1\). For the second term use
\[
 \int V_0\,d\mu_{j+1}
    =\int |f_j|^2(V_0\circ T)\,d\mu_j+O(N^{-1/2}).
\]
This is only a fixed one-step comparison. Conjugation by \(V\otimes V^*\) on observables gives pullback by T to \(O(1/N)\) for the fixed smooth observable, by the one-step Weyl calculation in C §2 and (R5). In the sandwich by \(A_j\), multiplying three Weyl series costs \(O((1+|n_j|+|p_j|)^2/N)\) in operator norm: use the product phase bound \(C|k||l|/N\) and \(1-e^{-\pi^2h|k|^2}\le C|k|^2/N\); the unshifted Fourier factors have uniformly bounded absolute second moments by analyticity or smoothness. This includes returning to the frame symbol. Finally the weight \(1-|f_j|^2\) costs at most \(2d_j\) against \(V_0\circ T\). No \(N^{-1/2}/u\) loss is needed.

The two nonnegative terms in (V5) simultaneously vanish only when \(x=w\) belongs to \(\mathcal F=\operatorname{Fix}(F^2)\), a **finite** set by conjugacy. Thus for every fixed neighborhood of \(\mathcal F\) the first marginal of \(\mu_j\) has mass outside that neighborhood bounded by the right side of (V5), with a neighborhood-dependent constant, by compactness. It would be incorrect to assert localization at a predetermined single point of \(\mathcal F\).

## 4. Annular escape on the first chord alone

Double the evolving state to \(v_j v_j^*\), a Hilbert–Schmidt vector \(z_j\) of norm \(\|v_j\|^2\). Its evolution is \(\mathcal M_j\otimes\overline{\mathcal M_j}\); its squared norm loss is at most \(2d_j\). Use the normalized equal-character Weyl basis on the **first** matrix factor and the entire Hilbert–Schmidt space on the second factor. On the first chord \(\rho\in\mathbb Z^2\cap[-N/2,N/2)^2\) use J's
\[
 r=\max(|\rho_q+\rho_p/\sqrt2|,|\rho_q-\rho_p/\sqrt2|).
\]
Choose a sufficiently small constant \(\delta>0\) and put \(R_*=\delta N\), with \(\delta<1/100\). Whenever (V5) applies, we claim
\[
 \begin{split}
  \|P_{R_*<r\le7R_*} z_j\|^2
       &\le C\big[(d_j+d_{j+1})/u+N^{-1/2}\big],\\
  \|P_{r\le R_*} z_j\|^2 &\ge c_\delta\|v_j\|^4-C_\delta/N,\qquad
  \|P_{r<K}z_j\|^2 \le C K^2/N\quad (1\le K\le R_*).
 \end{split}                                                               \tag{V6}
\]
For any smooth torus function f, the integral of \(f(x-\widetilde x)\) against two independent copies of the first marginal is the sum of the squared chord components of \(z_j\), weighted by \(f(J_0\rho/N)+O_f(1/N)\), where \(J_0\) is the quarter-turn from R12 (its sign is immaterial for even f). Indeed a difference harmonic acts by Weyl conjugation on the first matrix with the R5 Gaussian factor \(e^{-2\pi^2 h |k|^2}\), and these conjugations diagonalize in that basis. The second factor is untouched.

For the annulus, majorize its indicator in the rotated scaled frequency by an even smooth cutoff supported away from zero and at distance \(<20\delta\) from zero, using \(|\rho|\le2r\) and \(r\le2|\rho|\). Choose \(\delta\) so \(40\delta\) is smaller than the minimum distance of distinct points of \(\mathcal F\). For sufficiently small fixed neighborhoods of those points, two first coordinates in the neighborhoods have difference outside that support, whether they are near the same center or distinct centers. The first inequality follows by (V5). In contrast take a nonnegative even cutoff bounded by one, equal to one near zero and supported inside the rotated low region \(r\le R_*\). Partition the torus into finitely many sets of diameter smaller than that inner neighborhood. The sum of squared marginal masses of the sets is at least \(c_\delta\|v_j\|^4\) by Cauchy. This proves the second bound **without** a single-center assumption. For the third, view \(v_j\) as a matrix X from a conjugate space into the first fibre, with \(\|X\|_{\rm HS}\le1\). The coefficient vector of \(v_jv_j^*\) in a prescribed first chord is, up to transpose and Weyl sign, \(N^{-1/2} X^* W_\rho X\); its Hilbert–Schmidt norm is at most \(N^{-1/2}\). Count the \(O(K^2)\) low chords.

The leakage bound J5 has the following more precise version for the doubled step. From the forward cone at \(L\le r\le R_*\) the image outside the forward cone at
\[
                               5L\le r\le7 R_*
\]
has norm \(O(e^{-c L})\); the adjoint has the corresponding property on the backward cone. This holds uniformly even for the **arbitrary harmonic shifts** in (V3). In fact the doubled frame operator is a sum of terms in frequencies \((n_j+k,-p_j+l)\) on one side and \((n_j+k',-p_j+l')\) on the conjugate side. The first chord shifts by \(k-k'\), not by \(n_j\). The two Gaussian factors are at most one, and the unshifted coefficients decay exponentially in all four indices, uniformly in \(t a_j\). The second factor costs at most one per Weyl word and its free evolution is unitary. J5's path estimate on the first coordinate thus applies literally, including the adjoint order: retain analytic displacement of size \(\le10^{-4} L\) and at most \(10^{-4} r\) kick shifts. The expanded coordinate is then between \(5r\) and \(7r\) in modulus, remains dominant, and there is no wrap. The other paths cost \(O(e^{-cL})\) by the same input-restricted weighted-permutation estimate. This proves the assertion.

Use J6's squared projection inequalities for this leakage bound, keeping the **upper cutoff** \(7R_*\). The forward dilation pays at most \(2d_j\); the reverse estimate needs no such loss. Take a fixed large K and \(a=1+\lfloor\log_5(R_*/K)\rfloor\). For a fully retained interval of length at least \(2a+2\), center at i after a steps. Iterate at \(K,5K,\ldots,5^{a-1}K\) in both directions, clipping only the annulus \(R_*<r\le7R_*\) at each input. At the terminals \(5^aK>R_*\), and the extra date permits (V5) even for the last clipping. By (V6), on a packet where all labels meet the size threshold and \(t a_j\ge u>0\), this gives
\[
       \|P_{K\le r\le R_*}z_i\|^2
          \le C u^{-1}\sum_{\rm packet}d_j
                         +C(\log N)N^{-1/2}+C e^{-cK}.                      \tag{V7}
\]
In particular no estimate of the entire high-frequency projection \(r>R_*\) has been used. Such an estimate could lose coherences between distinct centers.

By the other two bounds of (V6), if the packet loss is less than \(1/4\) the left side is bounded below by a fixed positive constant after taking N large. Choose K to absorb the exponential tail first. We obtain loss at least \(cu\) on every good packet, hence operator norm at most \(1-c'u\). The prescribed b permits this argument on each selected interval independently.

## 5. Paying for arbitrary exterior harmonic labels

Fix the offset and packing realizing \(\mathcal R(B)\). A packet is spoiled if a date is omitted in the squarefree transfer or its total label size exceeds \(N^{1/20}\). Let \(H\) be the number of dates with this latter defect, and E the omission set. At most \(H+|E|\) packets are spoiled and each carries weight at most one. In every realization the retained trace on **any** pair of return fibres therefore has modulus at most
\[
              C N^2 e^{-c t\mathcal R(B)} e^{C(H+|E|)}.                   \tag{V8}
\]
All other steps are contractions. This alone is not sufficient: the norms of the masks on R's complex strip may grow with the labels.

Put \(w(n,p)=\exp(\alpha(|n|_1+|p|_1))\) with \(\alpha>2\pi\,10^{-4}\), and apply R10 to \(\widetilde f_j=f_j/w(n_j,p_j)\), uniformly bounded on that strip. Write \(\widetilde C_E\) for its squarefree inverse coefficients. The coefficients \(C_E\) for the actual masks are exactly
\[
              C_E=\widetilde C_E\prod_{j\in E} w(n_j,p_j).                   \tag{V9}
\]
Indeed the one-site transverse defect is linear in its mask, and each nilpotent variable occurs only once in a squarefree coefficient of the inverse. Equivalently rescale the variables of R9. In particular \(\widetilde C_E\) depends on the random labels only at E. R11 uses these actual coefficients with the **unscaled** retained words of (V8).

For any fixed assignment \((n_j,p_j)_{j\in E}\) and fixed \(C>0\),
\[
 \mathbf E\!\left[e^{C H}
           \mathbf1_{\{\mathrm{assigned\ labels\ on}\ E\}}\right]
     \le C' e^{C'|E|}
             \prod_{j\in E}\sqrt{\nu_j(n_j)\nu_j(p_j)},
       \qquad \nu_j=p^{(1)}_{t(1-a_j)}.                                      \tag{V10}
\]
In fact split H into row and column counts above half threshold, using their sum as an upper bound. Apply Cauchy to the row and column events with their own exponential weights. Each resulting expectation factors by independence **within** that list. Off E the product of exponential moments is bounded, since \(m\asymp N\) and the single-site tail is bounded by \(C e^{-cN^{1/20}}\) from the Poisson law. On E pay the displayed exponential and exact marginal probabilities.

The positive measure \(w(n,p)\sqrt{\nu_j(n)\nu_j(p)}\) on integer pairs has total mass at most a fixed \(K_0\), uniformly in j, by the Poisson exponential moments and Cauchy with a summable exponential. Normalize it to a probability at each j and use **independent pairs across all j** as a reference distribution. Applying (V10) to (V9) and then using that only labels at E matter shows
\[
      \sum_E e^{C|E|}\mathbf E[e^{C H}\|C_E\|_{\mathcal A_m}]
          \le C'\,\mathbf E_{\rm ref}
                      \sum_E (K_0 e^{C''})^{|E|}
                                      \|\widetilde C_E\|_{\mathcal A_m}
          \le C''' .
\]
The last inequality is R10 at one fixed sufficiently large weight, uniformly for every realization of the normalized masks. This order of operations avoids interchanging a supremum and a sum over subsets. Fourier-expand \(D C_E\), apply (V8) at each character, and average. This proves (V1).

## 6. Restrictions and the critical endpoint

For a fixed rotation \(y=F^r x\), its matched weight \(\sum_j b_{j,j-r}\) has deficit \(h_r\ge b\mathcal R(B)-2\): all the selected reverse edges count toward the deficit except at dates solving \(2j=r\bmod m\), of which there are at most two. Thus (A9) bounds every rotation in absolute value by \(C e^{-c t b\mathcal R(B)}\), enough even after summing m rotations. The imprimitive slices and their intersection cost at most \(C N e^{-c mt/\log N}+C e^{-c mt}\) as in A §6. Since \(\mathcal R(B)\le m/b\), this proves the restricted (V1).

Through \(t_0=A\log^2N/N\), use A §5's critical comparison, uniform over all couplings; the restrictions and replacing the unmasked term cost \(o(1/\log N)\) by A §6. Above \(t_0\) the complete sum is \(O(1)\) by (A1) even with \(\eta=0\), and the same holds for the restricted sum by A §6. The weight \(2t\,dt\) therefore charges at most
\(C\min(1,\log^2N/(1+\mathcal R(B))^2)\)
up to \(t=C'\log N/(1+\mathcal R(B))\) or the end of the interval. Beyond that threshold (V1) is \(O(N^{-2})\) by taking \(C'\) sufficiently large whenever the threshold is below 1. This gives (V2).

The proof uses only the finite coincidence set of the two forward models \(F\) and \(F^{-1}\), not a special numerical separation of their periodic roots. Its key frequency estimate is the escape from a small annulus of the **doubled first marginal**, not an absolute count of classical trajectories shadowing their reversals.
