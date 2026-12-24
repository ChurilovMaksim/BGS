# Exponentially-in-\(p/\log N\) small actual cross-tower matched prefix covariance

**Stable claim:** BGS-TRACE-1230

**Scope.** Actual fixed pin, \(N=41^n\), \(M=41^j N\) with fixed integer \(j\ge1\), zero character at both odd dimensions. Match identical geometric primitive multiplicities between the positive determinant ratio at \(N\) and the negative ratio at \(M\), using the dimension-independent primitive winding/action identity and the exact finite-\(h\) Fredholm factors. For fixed \(0<\epsilon<B<\infty\), the actual matched cross-prefix covariance at coefficient degrees \(\epsilon N\le p\le BN\) has trace norm
\[
 \|J_p^\times(N,M)\|_1\le C_{\epsilon,B,j,L}N^{-L}
 \quad\text{for every fixed }L>0 .
\]
In fact the proof gives a polynomial prefactor times \(e^{-c p/\log N}\) at all \(p\). Thus the same-dimension matched Toeplitz bulk has no macroscopic matched cross-tower analogue at two distinct fixed levels. This is an actual signed decorrelation of identical primitive multiplicities, not a full correlation of the two physical trace ratios: their distinct-orbit products remain uncontrolled. No assertion of spectral independence, pinned diagonal, or BGS.

## 1. Same primitive combined coefficient and its signed first marker mode

Use the exact physical W6 primitive determinant germ and full Fredholm monodromies \(T_{\gamma,N},T_{\gamma,M}\) on the same geometric primitives \(\gamma\), of period \(d=d_\gamma\). At positive dimension \(K=N,M\), let
\[
 \frac{\det(I-y\xi T_{\gamma,K})}{\det(I-\xi T_{\gamma,K})}
 =\sum_{k\ge0} P_{\gamma,K,k}(y)\xi^k ,
\]
with \(P_0=1\), \(P_{\gamma,K,k}(1)=0\) for \(k\ge1\), and
\(P_{\gamma,K,1}(y)=(1-y)\operatorname{Tr}T_{\gamma,K}\).
Define the actual cross matched germ
\[
 Z_\times(x,T,T')=\prod_{\gamma}G_\gamma^\times,\qquad
 G_\gamma^\times=\sum_{k\ge0} x^{dk}P_{\gamma,N,k}(T^d)\overline{P_{\gamma,M,k}}(T'^d).
\]
The bar conjugates coefficients, not formal variables. This is the exact coefficientwise equal-primitive-multiplicity selection between the two determinant ratios. It is not physical averaging of primitive phases. Unequal dimensions still have the same classical periods and monodromy labels.

Put \(c_d=\sum_{\gamma:d_\gamma=d}\operatorname{Tr}T_{\gamma,N}\overline{\operatorname{Tr}T_{\gamma,M}}\). The established monodromy trace bounds and inverse-stability primitive sum give
\[
 |c_d|\le C d^{-1}e^{C d/N^2}.
\]
More importantly use Pell's signed cross-tower (11) at multiplicity two, charge \(1-41^j\ne0\), on the primitive-root subset. Each orbit has exactly \(d\) roots with identical trace. Hence
\[
 |c_d|\le C_j \frac N d\,e^{-c_0 d+C_j d/N+C_j .22^d}
       \le C'_j \frac N d\, e^{-c_1 d},                 \tag{A}
\]
with fixed positive \(c_1<c_0=(\log\lambda)/2-.001\), all sufficiently large \(N\). Although the initial cross-tower statement was formulated for a compact positive \(d/N\) band, this particular amplitude estimate also holds at other periods: its proof uses solely the exact (W6) Wiener log bound \(C(d/K+.22^d)\), valid for every positive period \(d\) and integer \(K\) large, and the auxiliary all-character plane cap at dimension \(|1-41^j|N\), valid for all such periods, with no use of the normalized half-pressure CLT or a fixed \(d/N\) bound. The primitive restriction estimate is likewise uniform: for proper \(e\mid d\), the real zero-Planck reference weight satisfies \(r_d=r_e^{d/e}\), \(\sum_{G_e}r_e^2\le C\) and \(\max r_e\le e^{-c_0 e}\); the geometric sum over \(e\le d/2\) costs \(O(e^{-c_0 d})\) at total multiplicity two. Remainders are bounded by the same \(C_j(d/N+.22^d)\). In particular there is no extrapolation of a fixed-lag FIO or use of a normalized probability discrepancy outside its band. For bounded \(d\) the absolute bound alone suffices. With \(j\) fixed, all constants in (A) are independent of \(d,N\).

## 2. Exact log factorization and analytic norm

The audited W6 estimates give \(\rho_{\gamma,K}=\Lambda_\gamma^{-1/2}e^{C d/K^2}\), \(\|T_{\gamma,K}\|_1\le C\rho_{\gamma,K}\), and \(\|T_{\gamma,K}\|\le .415^d\). For \(|y|\le R_*^d\) with fixed \(R_*>1\) sufficiently close to one, Cauchy on \(|\xi|=c/(\rho_{\gamma,K}R_*^d)\) (small uniform \(c\)) gives
\[
 |P_{\gamma,K,k}(y)|\le C(c^{-1}\rho_{\gamma,K}R_*^d)^k,\qquad k\ge1
\]
exactly as in the matched ratio proof. For large fixed \(d_0\), all \(d\ge d_0\) and \(|x|,|T|,|T'|\le R_*\), the local cross factor differs from one by uniformly less than \(1/2\), and analytic log expansion gives
\[
 \log G_\gamma^\times =
 x^d(1-T^d)(1-T'^d)\operatorname{Tr}T_{\gamma,N}\overline{\operatorname{Tr}T_{\gamma,M}}
 + O\!\left((\rho_{\gamma,N}\rho_{\gamma,M})^2 R_*^{6d}\right).
\]
The error is a uniformly absolutely summable analytic series over all large-period primitives: use
\[
 (\rho_{\gamma,N}\rho_{\gamma,M})^2
 \le \Lambda_\gamma^{-1}5^{-d} e^{C d/N^2},\qquad
 \sum_{\gamma:d}\Lambda_\gamma^{-1}\le C/d
\]
and choose \(R_*^6<5\) with strict margin. Finite small-period \(G_\gamma^\times\) are uniformly bounded analytic near the fixed unit tridisk by the same trace-class/operator norm control; they need not have logarithms on it. The resulting factorization is
\[
 Z_\times=L_\times\exp H_\times,\qquad
 H_\times=\sum_{d\ge d_0} c_d x^d(1-T^d)(1-T'^d),
\]
with \(L_\times\) analytic and uniformly bounded on a fixed tridisk of radius \(>1\). The first-term series is grouped by period using the signed bound (A); no claim of absolute summability over individual first-term primitive factors outside the original small-\(|x|\) germ. Equality holds by absolutely convergent expansion near zero and analytic continuation. By (A) the grouped series itself converges absolutely on a possibly smaller fixed tridisk \(|x|,|T|,|T'|<R_*\), with \(3\log R_*<c_1\).

For fixed small \(\eta>0\) set \(R_N=\exp(\eta/\log N)>1\). For \(d\le A\log N\), the absolute term in \(H_\times\) is bounded by \(C_A/d\) on this tridisk: \(R_N^{3d}\le e^{3\eta A}\) and \(e^{C d/N^2}\) is uniformly bounded. For \(d>A\log N\), use the signed part in (A), so \(\sum |c_d|R_N^{3d}\le C_j\sum_{d>A\log N}Nd^{-1}e^{-c_1d/2}=O(1)\) for a fixed \(A>4/c_1\), for \(N\) sufficiently large. Since \(|(1-T^d)(1-T'^d)|\le4R_N^{2d}\), this proves
\[
 \sup_{|x|,|T|,|T'|\le R_N}|H_\times|\le C\log\log N+C,\qquad
 \sup |Z_\times|\le C(\log N)^C .                         \tag{B}
\]
All convergence/estimates are uniform over the fixed dimension ratio and all degrees in the stated range. They do not assume that the geometric action phases at different levels are independent; (A) is specifically their shared-action signed relation.

## 3. Prefix covariance on a growing coefficient window

Every local ratio has \(P_k(1)=0\) for \(k\ge1\), so \(Z_\times(x,1,T')=Z_\times(x,T,1)=1\) exactly. Define
\[
 J_\times(x,T,T')=\frac{Z_\times-1}{(1-T)(1-T')}.
\]
The quotients extend analytically; e.g. integrate the mixed derivative from \((1,1)\) along the two straight line segments (contained in the complex disk). On the slightly smaller tridisk radius \(r_N=\exp(\eta/(2\log N))\), double Cauchy derivative bounds with margin \(R_N-r_N\gtrsim1/\log N\), together with (B), give
\[
 \sup_{|x|,|T|,|T'|\le r_N}|J_\times|
     \le C(\log N)^{C+2}.
\]
Cauchy coefficient extraction therefore yields for every \(p,r,s\ge0\)
\[
 |[x^p T^rT'^s]J_\times|
 \le C(\log N)^{C+2}\exp\!\left[-\frac{\eta(p+r+s)}{2\log N}\right].
\]

To identify the matrix, for each complete primitive marker multi-index \(\kappa\) of degree \(p>0\), let \(F_{\kappa,K}(T)=\prod_{\gamma}P_{\gamma,K,k_\gamma}(T^{d_\gamma})\) and \(A_{\kappa,K}(T)=F_{\kappa,K}(T)/(1-T)\) (degree at most \(p-1\)). Thus the \(x^p\) coefficient matrix of \(J_\times\) is exactly
\[
 J_p^\times(N,M)=\sum_{\kappa:\,\mathrm{clock}\ p} A_{\kappa,N}A_{\kappa,M}^*.
\]
Each matrix is \(p\times p\), supported on \(0\le r,s<p\). Summing absolute coefficients (or the weaker \(p^2\) times maximal entry) bounds its ordinary trace norm by
\[
 \|J_p^\times\|_1
 \le C p^2(\log N)^{C+2}\exp[-\eta p/(2\log N)] .            \tag{C}
\]
This gives the claimed superpolynomial smallness uniformly for \(\epsilon N\le p\le BN\).

The block matrix
\[
 J_p^{\mathrm{both}}=
 \sum_\kappa\binom{A_{\kappa,N}}{A_{\kappa,M}}
          \binom{A_{\kappa,N}}{A_{\kappa,M}}^*
\]
is PSD, with diagonal actual same-level matched prefix Gram matrices and superpolynomial small off-diagonal (C) at common macroscopic degrees. The diagonal Toeplitz descriptions apply at these degrees (since \(M/N\) is fixed). Subtracting this block from the rank-one aggregate \((A_{p,N},A_{p,M})(A_{p,N},A_{p,M})^*\) again yields at most one positive direction and extensive negative bulk. This does **not** bound the actual off-diagonal aggregate \(A_{p,N}A_{p,M}^*\), nor determine either of the diagonal actual rank-one prefix pairings. In particular no conversion to independence of actual long traces or to pinned BGS is claimed.
