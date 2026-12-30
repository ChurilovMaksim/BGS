# Complete signed primitive imbalance calendars in the literal triangular Heisenberg ratio

Keep the original fixed \(\tau=10^{-80}\), zero characteristic and \(N=41^n\). Let \(B>0\) be fixed and use the exact physical W6 monodromy factors and the finite triangular numerator reflection of [TRACE1210](native_w6_projected_matched_full_canonical_plateau.md). For each represented monomial mark the **entire period-by-signed-charge calendar** of its primitive multiplicity imbalances, retaining count of distinct primitives separately for every period \(d\) and every nonzero difference \(\delta=k-\ell\). These are counts of primitives, not of individual occurrences. All common multiplicities are unrestricted. Consider long periods in an interval \([D,BN]\), with all longer periods omitted only by the exact degree cutoff.

There is an exponentially accurate joint signed approximation to all these calendars simultaneously. In particular:

* For \(D\ge M_BN/\log N\) with a sufficiently large fixed \(M_B\), unrestricted shorter primitive imbalances and every common repetition are retained. The complete signed subtotal of each calendar having **any** long \(|\delta|\ge2\) is negligible, even in the absolute sum over all such calendars and all finite clocks \(1\le m\le BN\).
* If all shorter primitive imbalances are forbidden but their common multiplicities remain unrestricted, the same statement reaches \(D\ge M_B\sqrt{N\log N}\).
* In both regimes the actual remaining long singleton calendars, with every orientation and period index simultaneously recorded, are evaluated to an absolute exponentially small total error by a quadratic generating exponent below. No bound on the unmarked macroscopic trace intensity or independent primitive phases is assumed.

Explicitly let
\[
 S_d=\sum_{\gamma:d_\gamma=d}\beta_\gamma,\qquad
 W_d=\sum_{\gamma:d_\gamma=d}|\beta_\gamma|^2,\quad
 \beta_\gamma=\operatorname{Tr}T_{\gamma,N},
\]
\[
 L_{d,+}=S_d(A^d-C^d),\quad L_{d,-}=\overline{S_d}(B_1^d-D_1^d),\quad
 R_d=W_d(A^d-C^d)(B_1^d-D_1^d).
\]
Here \(A,C,B_1,D_1\) are four independent complex variables; \(B\) above is the fixed clock cap and \(D\) the cutoff, not a variable. Let \(z_{d,\delta}\) mark an orbit of imbalance \(\delta\); write \(z_{d,\pm}=z_{d,\pm1}\). For unrestricted shorter imbalances the approximating pre-balance germ is
\[
 \mathcal Q\exp\left\{\sum_{D\le d\le BN}
  [(z_{d,+}-1)L_{d,+}+(z_{d,-}-1)L_{d,-}+(1-z_{d,+}z_{d,-})R_d]\right\},       \tag{1}
\]
where \(\mathcal Q=D_U(C)\overline D_U(D_1)/(D_U(A)\overline D_U(B_1))\) is the true unmarked positive times negative ratio (bar conjugates coefficients only). In the second regime, with only long mismatches allowed, replace (1) by
\[
 Z_{\rm match}\exp\left\{\sum_{D\le d\le BN}
       [z_{d,+}L_{d,+}+z_{d,-}L_{d,-}-z_{d,+}z_{d,-}R_d]\right\},              \tag{2}
\]
where the matched germ is placed in the same four variables. Apply the original center balance, then its triangular direct/reflected finite representation and mixed source derivative to (1) or (2), and extract the exact same calendar monomials as in the actual marked germ. If \(K_{m,\kappa}\) and \(\widetilde K_{m,\kappa}\) denote actual and approximating signed coefficients, respectively, then for both regimes
\[
     \sum_{1\le m\le BN}\sum_\kappa|K_{m,\kappa}-\widetilde K_{m,\kappa}|
                  \le \exp(-c_B D).                                           \tag{3}
\]
This is absolute joint signed total variation on *complete represented signed cells*, not variation over their individual microscopic orbit products. The approximants are independent of every nonunit-charge marker, so (3) includes the asserted exclusion, even if those charges are tested by arbitrary jointly calendar-dependent bounded complex weights. Actual complete high-band unmatched singletons remain unknown; (1) in particular contains the true scalar trace ratios and is not their evaluation by CUE.

## 1. Exact local expansion with every signed charge marker

Let
\[
 P_{\gamma,k}(T^d)=[\xi^k]\det(I-T^d\xi T_\gamma)/\det(I-\xi T_\gamma),
 \qquad P_{\gamma,0}=1,\quad\deg P_{\gamma,k}\le k.
\]
Write \(a_{\gamma,k}=A^{dk}P_{\gamma,k}((C/A)^d)\) and \(b_{\gamma,\ell}=B_1^{d\ell}\bar P_{\gamma,\ell}((D_1/B_1)^d)\); these are homogeneous polynomials and have no negative powers. Put the marker \(z_{d,0}=1\). Then the exact long primitive factor is
\[
 K_\gamma(\mathbf z)=\sum_{k,\ell\ge0}z_{d,k-\ell}\,a_{\gamma,k}b_{\gamma,\ell}.\tag{4}
\]
Markers for \(|\delta|>\lfloor BN/d\rfloor\) can be set to 1 without affecting any relevant balanced coefficient: its positive or negative shore would have degree exceeding \(BN\). For shorter periods all these factors are either fully unmarked (regime 1) or purely matched (regime 2); the latter equals \(G_\gamma=\sum_k a_{\gamma,k}b_{\gamma,k}\). The center balance retains total equal positive/negative degree \(p\) and reindexes the monomial as \(x^p T^rT'^s\) with \(r,s\le p\). Reflection increases, never decreases, the total clock degree, so the positive and negative degrees above \(BN\) cannot enter any considered output. The matched identity and triangular operation are those in TRACE1210, including the seam; no independent average of orbit phases is used.

The actual W6 norm estimates from TRACE1215/1217 give \(\|T_\gamma\|_1\le C_0\rho_\gamma\), \(\rho_\gamma=\Lambda_\gamma^{-1/2}\exp(C_0d/N^2)\), \(\Lambda_\gamma\ge5^d\), \(\sum_{\gamma:d}d\Lambda_\gamma^{-1}\le C_0\), and the signed W17 square theorem gives, for \(d\le BN\),
\[
  |\sum_{\gamma:d}\operatorname{Tr}T_\gamma^2|+|\sum_{\gamma:d}\beta_\gamma^2|
      \le C_BN(1+\log d)e^{-c_0d} .                                           \tag{5}
\]
Specifically (5) follows from the doubled-clock W17 identity and least-period Möbius inversion; the ground/transverse gap compares \(\beta^2\) with \(\operatorname{Tr}T^2\). The exact native pressure and signed repeat input also give \(W_d=1/d+O(N^{-2})\) and \(S_d=\operatorname{Tr}U_N^d/d+O(e^{-c_1d})\) for \(D\gg\log N\) in this finite range, absorbing polynomial factors in the exponential. In particular \(\sum_{D\le d\le BN}(|S_d|+W_d)\le C_B N\log(2N)\), by unitarity alone.

Take fixed \(R>1\) sufficiently close to one. The local Cauchy estimate applied directly to the homogeneous polynomials in (4) gives \(\|a_{\gamma,k}\|,\|b_{\gamma,k}\|\le C_1(C_2\rho_\gamma R^d)^k\) on the four-variable polydisk radius \(R\): use \(a_{\gamma,k}=[\xi^k]\det(I-\xi C^dT_\gamma)/\det(I-\xi A^dT_\gamma)\) on the circle \( |\xi|=c_2/(\rho_\gamma R^d)\) for small fixed \(c_2>0\). The two Fredholm log series have uniformly bounded absolute sum, by the trace norm bound and the geometric power bound \(\|T_\gamma^j\|_1\le\|T_\gamma\|_1^j\). This also treats \(b_{\gamma,k}\) by conjugation. Let \(q_\gamma=C_2\rho_\gamma R^{2d}\). Taking the extra radius small enough, \(q_\gamma\to0\) uniformly on long periods. All marker values may range independently in the unit disk (indeed a fixed slightly larger disk is allowed). The corresponding series (4) is absolutely convergent locally, and \(K_\gamma=1+O(q_\gamma)\) there uniformly in all markers, even the number of them grows. All terms with \(k+\ell\ge3\) have total absolute local bound \(Cq_\gamma^3\), by geometric summation.

Write \(u=(A^d-C^d)\beta_\gamma\), \(v=(B_1^d-D_1^d)\bar\beta_\gamma\), and
\[
 a_2=\tfrac12[u^2+(A^{2d}-C^{2d})\operatorname{Tr}T_\gamma^2],\quad
 b_2=\tfrac12[v^2+(B_1^{2d}-D_1^{2d})\overline{\operatorname{Tr}T_\gamma^2}].
\]
These are exact degree-two local expansions in the Fredholm amplitude (the log ratio's second coefficient is half the signed difference of the doubled powers). Thus
\[
 \log K_\gamma(\mathbf z)=z_+u+z_-v+(1-z_+z_-)uv
     +z_{2}a_2-\tfrac12z_+^2u^2+z_{-2}b_2-\tfrac12z_-^2v^2+O(q_\gamma^3).      \tag{6}
\]
If a marker is absent by the cutoff use value 1 in (6). The local matched factor has log \(uv+O(q_\gamma^4)\), and the fully unmarked factor is obtained in (6) by setting all markers to 1. In particular the mixed contribution to the difference from the matched log is \(-z_+z_-uv\). The signs follow by subtracting one half the square of the first-order term, not by replacing a signed sector with a nonnegative one.

Sum the differences in (6) over the exact long period groups. The signed pure squares vanish to exponential accuracy by (5), since their coefficients are common to all primitives of that period and the chosen fixed disk can be shrunk to keep the exponential margin. Higher-degree terms sum absolutely:
\[
 \sum_{\gamma:d}q_\gamma^3\le C (R^6/\sqrt5)^d\exp(Cd/N^2)/d.
\]
Choose \(R^6<\sqrt5\). Therefore the actual multiplicative correction is precisely either exponential in (1) or (2), times \(\exp E(\mathbf z)\), where \(\|E\|\le e^{-cD}\) on the fixed four-variable disk and every marker unit disk. These are formal germ equalities; no continuation of the full physical denominator above its unit circle is required, only the normalized long-factor corrections and errors on this fixed disk. This proves the claimed quadratic reduction before extraction.

## 2. Uniform exponential error in every signed calendar cell

For polynomial/series coefficient bounds work modulo terms of total four-variable degree exceeding \(2BN\). Each long local factor contains a marker at most once in any term and only at total four-degree at least \(d\ge D\); the same weighted support survives local logarithms and every formal product. The main exponent terms with two marker powers have degree \(2d\). Consequently the total marker degree of every monomial after truncation is at most \(K=\lfloor2BN/D\rfloor\), including in \(E\) and \(\exp E-1\). The number of available marker variables is at most \(J=2\lfloor BN\rfloor^2\) (much sharper counting unnecessary). Hence the number of marker monomials through degree \(K\) is at most \((1+J+K)^{K+1}\). Cauchy in the four variables on a fixed radius \(R>1\) and in markers on the unit circles shows that the total absolute coefficient norm of \(\exp E-1\) through the truncation is at most
\[
      \exp[-cD+O_B((1+N/D)\log(2N))].                                      \tag{7}
\]
One may also bound the number of four-variable coefficient indices trivially by \((2BN+1)^4\). This step is an absolute sum over all exact calendar cells, not a pointwise marker estimate extrapolated without a cardinality factor.

Let \(P\) stand for the exponent polynomial displayed in (1) or (2). Its *coefficient* \(\ell^1\) norm, including marker coefficients, is \(\le C_B N\log(2N)\) by the bound in §1 (each period has only finitely many monomials of bounded integer coefficients). Every monomial has total four-degree at least \(D\). The truncated exponential is therefore bounded in this same norm by
\[
  \sum_{k\le K}\frac{(C_B N\log(2N))^k}{k!}
     \le \exp[O_B((1+N/D)\log(2N))].                                      \tag{8}
\]
No potentially enormous exponential in the physical number of primitive orbits appears.

For the fully unmarked ratio \(\mathcal Q\), the actual native short pressure, exact Fejér coarse arc cap and smoothed reciprocal determinant estimate already proved in TRACE1215 §5 give a coefficient norm through degree \(2BN\) bounded by \(\exp(C_B N/\log N)\). Use that proof with cap \(2B\) on each positive/negative ratio; the product bound is then valid in our truncation. For the matched base \(Z_{\rm match}\), TRACE1210's fixed light/heavy factorization \(R_{\rm ref} L_{\rm light}\exp E_{\rm heavy}\) gives a coefficient norm through that degree \(O_B(N^2)\): the rational reference has \(O_B(N^2)\) total absolute coefficient mass through the balanced \(x\) cutoff, the light factor uniformly summable, the heavy truncated norm bounded. The bijection between balanced four-degree monomials and \(x,T,T'\) preserves this coefficient norm, since the nonnegative exponents \(A^{p-r}C^rB_1^{p-s}D_1^s\) are uniquely recovered.

Multiply the respective base bound with (7) and (8). For regime 1, choosing \(D\ge M_B N/\log N\) with a sufficiently large fixed \(M_B\) absorbs \(C_B N/\log N\) into \(cD/2\), and the remaining overhead \(O((1+N/D)\log N)\) is \(O_B(\log^2 N)=o(D)\). For regime 2, choosing \(D\ge M_B\sqrt{N\log N}\) with sufficiently large fixed \(M_B\) absorbs that remaining overhead directly into \(cD/2\), while the base norm has only polynomial size. If \(D>BN\) the long replacement is empty and the conclusion trivial. Otherwise in either regime the truncated joint coefficient error is \(e^{-c' D}\).

Center balancing cannot increase the absolute coefficient norm. The two triangular images of any represented term have output clock at least its input balanced clock, and their derivative multipliers are each at most \(N^2\), since numerators after either image have degrees in \([0,N]\). Enforcing all output clocks \(m\le BN\), the sum of absolute differences over output times and calendar indices is thus at most \(2N^2e^{-c'D}\); absorb this polynomial. This proves (3) with the full triangular seam retained and every common multiplicity. Calendar coefficients may be complex when positive/negative markers are not exchanged, so absolute values are complex moduli throughout.

## 3. Boundaries

The known all-long hard-core deletion TRACE1215 replaces repeated *same-shore marker multiplicities* before center projection without a complete calendar norm. TRACE1217 deletes arbitrary nonunit imbalances when the total single imbalance time is short. TRACE1218 evaluates two selected macroscopic singletons and their finite seam. Here the joint all-period, all-signed-charge calendar and total absolute signed error hold without a restriction on the singleton time budget (besides the inevitable finite represented degree cutoff). Short imbalances can be completely arbitrary in regime 1; regime 2 trades their exclusion for a much lower mesoscopic threshold. The surviving singleton multiplier still contains the original signed physical sums \(S_d\); it is not asserted small or independently centered. No implication of the full literal J₂ value or Sine₂ is claimed. This is a new complete signed deletion/aggregation, not another positivity assumption on unmatched terms.
