# Native triangular W6 ratio: unrestricted double and higher unequal multiplicities; only short single-imbalance budget

**Stable claim:** BGS-TRACE-1217

**Independently audited scoped theorem.** This strengthens the independently audited short-total and high-multiplicity imbalance deletions. On the literal original \(U_N\), \(N=41^n\), use the exact physical W6 primitive Fredholm ratio and finite triangular self-inverse representation. For a represented balanced primitive difference vector \(\delta_\gamma=k_\gamma-\ell_\gamma\), put
\[
L_1(\delta)=\sum_{\gamma:|\delta_\gamma|=1}d_\gamma .
\]
Select every nonzero balanced vector with \(L_1(\delta)\le L\), allowing all \(|\delta_\gamma|\ge2\) changes without any length or multiplicity restriction and all common matched multiplicities. For every fixed \(B>0\) there are constants \(C_B,C,A_B\) such that, uniformly \(1\le m\le BN\), the resulting additive signed triangular mixed source derivative satisfies
\[
 |K^{\mathrm{imb},1}_{N,L}(m)|\le C_B e^{CL}(\log N)^{A_B}. \tag{A}
\]
Hence its normalized sum with any fixed bounded compact clock weight supported in \([0,B]\) is \(O_{B,w}(e^{CL}(\log N)^{A_B}/N)\). At \(L=c\log N\) with sufficiently small fixed \(c>0\), this whole sector is \(o(1)\). In particular *all* nonzero balanced differences supported only on \(|\delta|\ge2\) are deleted, not merely \(|\delta|\ge3\). This uses genuine signed physical square cancellation W17 across long primitives; it does not bound the remaining long single-imbalance sector or prove full BGS. Exact represented selection and no independent phase averaging are as in prior theorems.

## 1. Homogeneous marking and a common light/heavy factor

The signed repeat input W17 is used only through its odd-dimensional deck-phase and auxiliary integer-dimension Wiener identity, whose derivation is independent of the split-line arithmetic in the surrounding 7-adic discussion. It therefore applies on the literal 41-adic tower as well, uniformly on the fixed upper clock band.

Notation from the exact W6 matched proof and short-total imbalance proof:
\[
 P_{\gamma,k}(T^d)=[\xi^k]\frac{\det(I-T^d\xi T_\gamma)}
                                      {\det(I-\xi T_\gamma)},\quad
 P_{\gamma,0}=1,\quad P_{\gamma,k}(1)=0\ (k>0),\quad \deg P_{\gamma,k}\le k.
\]
Put \(x=AB=y^2,\ T=C/A,\ T'=D/B\). The extra variable \(y\) avoids fractional powers prior to balance; \(z\) is one global unit-circle Laurent marker of total positive-minus-negative degree, not separate phase randomness. The variable \(v\) marks the total length of changes \(|k-\ell|=1\). For any primitive of period \(d\), define
\[
 G_\gamma(x,T,T')=\sum_{b\ge0}x^{db}P_{\gamma,b}(T^d)\overline P_{\gamma,b}(T'^d),\\
 J_{\gamma,\delta}(x,T,T')=\sum_{b\ge0}x^{db}
 P_{\gamma,b+\delta_+}(T^d)\overline P_{\gamma,b+\delta_-}(T'^d).
\]
Here a bar conjugates coefficients, not variables. Exact local Laurent expansion before balance is
\[
 K_\gamma=G_\gamma(y^2,T,T')
 +\sum_{|\delta|\ge2} y^{d|\delta|} z^{d\delta}J_{\gamma,\delta}(y^2,T,T')
 +v^d\sum_{\delta=\pm1}y^d z^{d\delta}J_{\gamma,\delta}(y^2,T,T').
 \tag{1}
\]
Indeed the powers are \(y^{d(k+\ell)}z^{d(k-\ell)}\) after substituting positive \(A^{dk}\), negative \(B^{d\ell}\) by \(A=yz,B=y/z\). Taking the constant Laurent coefficient in \(z\) enforces the actual center balance; total \(y\)-degree then equals \(2p\), and \(r,s\le p\). Retaining \(v\)-degrees \(\le L\) and evaluating at \(v=1\) enforces the stated short single budget. Subtracting the matched germ excludes \(\delta=0\). No other phase integrations are used.

For the uniform clock range \(m\le BN\), it is enough to allow changes \(\delta\ne0\) only on \(d\le BN\). Any balanced vector with such a change on \(d>BN\) has \(p\ge\sum d\,\delta_+=\sum d\,\delta_-\ge d>BN\). Reflection never decreases \(p\), so none can contribute. Matched factors on larger periods are still unrestricted; they also have no positive contribution below clock \(BN\). This is a coefficientwise convention for this finite clock range, not an exclusion of longer unequal terms at other clocks.

Use the independently audited matched decomposition
\[
 \prod_\gamma G_\gamma=R(x,T,T')L_N^{\rm light}(x,T,T')\exp E_N^{\rm heavy}(x,T,T'),
\quad R=\frac{(1-xT)(1-xT')}{(1-x)(1-xTT')}.
\]
On a fixed tridisk radius \(R_0>1\) the light factor is uniformly analytic and bounded; for sufficiently large fixed \(d_0\), the \(G_\gamma\) with \(d\ge d_0\) have \(|G_\gamma-1|\le1/2\) there. The light construction involves the finite \(d<d_0\) products unlogged; \(E_N^{\rm heavy}=\sum_{d\ge d_0}\eta_{d,N}x^d(1-T^d)(1-T'^d)\), \(|\eta_{d,N}|\le C N^{-2}\exp(Cd/N^2)\). In all calculations below factor \(G_\gamma\) only on \(d\ge d_0\). For \(d<d_0\) remove those finitely many actual factors from the light construction by omission, not division, leaving a bounded analytic light factor \(L_N^{(0)}\) with
\[
 \prod_{\gamma:d\ge d_0}G_\gamma=R L_N^{(0)}\exp E_N^{\rm heavy}.
 \tag{2}
\]
All equalities are formal germs (and on domains of absolute convergence where used). Choose the fixed \(d_0\) sufficiently large below as well.

## 2. Uniform local marker bounds and leading signed double term

Let \(\rho_\gamma=\Lambda_\gamma^{-1/2}\exp(Cd/N^2)\), \(\Lambda_\gamma\ge5^d\), with the actual W6 bounds \(\|T_\gamma\|_1\le C\rho_\gamma,\ \sum_{\gamma:d}d\Lambda_\gamma^{-1}\le C\). Choose a fixed \(R_*>1\) close enough to 1 (in particular \(R_*^2<R_0\), and small enough for the absolute sums below). For any \(1\le R'\le R_*\) and \(|y|,|T|,|T'|\le R'\), use the Fredholm log Cauchy radius \(c_*/(\rho_\gamma (R')^d)\) in \(\xi\) as previous proof. This yields
\[
 |P_{\gamma,k}(T^d)|\le C(c_*^{-1}\rho_\gamma(R')^d)^k .
\]
Let \(q_\gamma=c_*^{-1}\rho_\gamma(R')^{2d}\). The \(b\)-series in \(y^{d|\delta|}J_{\gamma,\delta}\) therefore has sup bound \(C q_\gamma^{|\delta|}\sum_{b\ge0}q_\gamma^{2b}\). The large-period bound \(q_\gamma\le1/10\) holds uniformly for \(d\ge d_0\) upon increasing \(d_0\), since \(R_*^2/\sqrt5<1\), \(N\) large, and the multiplier \(c_*^{-1}\) is fixed. In particular \(G_\gamma-1=O(q_\gamma^2)\) on these disks. For \(|z|=1\) define the normalized terms
\[
 H_{\gamma,\delta}=y^{d|\delta|}z^{d\delta}J_{\gamma,\delta}/G_\gamma
 \quad(d\ge d_0),\qquad
 H_\gamma^{\ge2}=\sum_{|\delta|\ge2}H_{\gamma,\delta},
 \quad H_\gamma^1=H_{\gamma,1}+H_{\gamma,-1}.
\]
All \(|\delta|\ge3\) terms have total sup \(O(q_\gamma^3)\), and \(H_\gamma^1=O(q_\gamma)\), \(H_\gamma^{\ge2}=O(q_\gamma^2)\). Increase \(d_0\) further so the last absolute bound is at most \(1/2\). For \(\delta=\pm2\), only the \(b=0\) term survives to order \(q_\gamma^2\); \(b\ge1\) terms cost \(O(q_\gamma^4)\), and replacing \(G_\gamma^{-1}\) by 1 in the leading term costs the same. Thus
\[
 \log(1+H_\gamma^{\ge2})
 =y^{2d}\{z^{2d}P_{\gamma,2}(T^d)+z^{-2d}\overline P_{\gamma,2}(T'^d)\}
     +O(q_\gamma^3).                                    \tag{3}
\]
The quadratic log error is \(O(q_\gamma^4)\le O(q_\gamma^3)\). The exact local polynomial is
\[
 P_{\gamma,2}(Y)=\tfrac12[(1-Y^2)\operatorname{Tr}T_\gamma^2
                            +(1-Y)^2\beta_\gamma^2],
 \qquad \beta_\gamma=\operatorname{Tr}T_\gamma .
 \tag{4}
\]
This follows directly by exponentiating the two first Fredholm log terms. The leading expression of (3) is signed and must be summed *before* estimating its absolute size.

The total absolute error of (3), over all \(d\ge d_0\), is uniformly bounded even at \(R'=R_*\): by stability sum,
\[
 \sum_{\gamma:d}q_\gamma^3\le
 C (R_*^6/\sqrt5)^d \exp(Cd/N^2)/d.
\]
Choose \(R_*^6<\sqrt5\). This also controls any higher differences, without a length cutoff.

## 3. Actual signed square cancellation and logarithmic-period light radius

The independently checked native hard-core ratio theorem uses W17 from
\(\texttt{mathematics/fixed-map/physical_native_split_line_fejer_bridge.md}\) §W6 at clock \(2d\) and all divisor periods \(e\mid d\), together with the exact W6 repetition identity and Möbius inversion. Its proof is uniform whenever \(2d\le 2BN\): W17 has error constant depending only on that upper ratio, and
\[
 \left|\sum_{\gamma:d}\operatorname{Tr}T_\gamma^2\right|
 \le \frac1d\sum_{e\mid d} C_B (2d/e)N
       \exp[-c_0(2d-e)]
 \le C_B N(1+\log d)e^{-c_0d},
 \quad c_0=\tfrac12\log\lambda-.001>0.
\]
The exact GC ground/transverse splitting also gives
\[
 \left|\sum_{\gamma:d}(\beta_\gamma^2-\operatorname{Tr}T_\gamma^2)\right|
 \le C d^{-1}\exp(Cd/N^2)(.175)^d .
\]
These are the already audited square estimates, before absorbing the polynomial into a new exponential. Set \(D_N=C_B'\log N\) with fixed \(C_B'\) sufficiently large. For \(D_N\le d\le BN\) both signed sums in (4) are bounded by \(C_B e^{-c_1d}\) for a fixed \(c_1>0\) (e.g. reduce \(c_0/2\) further). Since \(y,T,T'\) have absolute value at most \(R'\), the leading terms in (3) summed at one period have cost at most \(C_B(R')^{4d}e^{-c_1d}\) for all \(|z|=1\); choose \(R_*\) still smaller if needed. Their sums over \(d\ge D_N\) are uniformly bounded (indeed exponentially small in \(D_N\)).

For the remaining \(d_0\le d<D_N\) no signed cancellation is required. By the bound on \(P_2\) and stability sum, the sum of the absolute leading terms over \(\gamma:d\) is at most
\(C(R')^{4d}\exp(Cd/N^2)/d\).
Use now the near-unit light radius \(R_N=\exp(1/\log N)\le R_*\) instead of the fixed radius. For \(d<D_N\), \((R_N)^{4d}\le \exp(4C_B')\), a constant depending on \(B\) and not \(N\). Hence
\[
 \sup_{\substack{|y|,|T|,|T'|\le R_N\\|z|=1}}
 \left|\sum_{\substack{\gamma:d_0\le d\le BN}}
       \log(1+H_\gamma^{\ge2})\right|
 \le C_B(1+\log\log N).
\]
The large-period errors were bounded at the fixed radius in §2, and the short-period contribution used the actual reciprocal unstable product stability sum, not the exponentially larger count times a crude minimum multiplier. Therefore
\[
 \sup\left|\prod_{\gamma:d_0\le d\le BN}
                  (1+H_\gamma^{\ge2})\right|
 \le C_B(\log N)^{A_B}.                                  \tag{5}
\]
This is the essential signed improvement over bounding each double imbalance absolutely at all periods.

## 4. All single changes marked with one length variable

For \(d\ge d_0,\ d\le BN\), equation (1) becomes exactly
\[
 K_\gamma=G_\gamma(1+H_\gamma^{\ge2})
          \left(1+v^d\,H_\gamma^1/(1+H_\gamma^{\ge2})\right).
\]
All denominators here are bounded away from zero uniformly on the fixed tridisk by the local large-\(d\) construction, for all \(|z|=1\). For a sufficiently small fixed \(v_0>0\), the product of the last factors is bounded uniformly on \(|v|\le v_0\) even at \(R'=R_*\): its absolute deviation sum is bounded by
\(\sum_{\gamma:d\ge d_0}C v_0^d \rho_\gamma R_*^{2d}<\infty\).
Indeed the primitive count is \(O(\lambda^d/d)\), \(\rho_\gamma\le 5^{-d/2}\exp(Cd/N^2)\), so choose \(v_0\lambda R_*^2/\sqrt5<1/2\). No nonvanishing of the last product is needed.

For the finitely many small primitives \(d<d_0\), use \(K_\gamma\) as written in (1), not divided by any \(G_\gamma\). The prior local Cauchy radius \((.7R_*)^{-d}\), \(\|T_\gamma\|\le .415^d\), ensures \(|P_{\gamma,k}|\le C(.7R_*)^{dk}\) for \(|T|\le R_*\). Choosing \(.7R_*^2<1\) makes the positive/negative pair series absolutely bounded uniformly on \(|y|,|T|,|T'|\le R_*, |z|=1, |v|\le v_0\). There are only finitely many such factors; all estimates uniform in \(N\). For large \(N\), \(BN>d_0\).

Combine with (2), (5) to write the whole marked ratio germ as
\[
 R(y^2,T,T')\exp E_N^{\rm heavy}(y^2,T,T')\,
 \mathcal B_N(y,T,T',z,v),
\]
where \(\mathcal B_N\) is the bounded light factor \(L_N^{(0)}(y^2,T,T')\) multiplied by the finite small \(K_\gamma\) and the two normalized products above. Its sup on the near-unit tridisk, \(|z|=1,|v|\le v_0\), is at most \(C_B(\log N)^{A_B}\). Changes for \(d>BN\) are omitted and their \(G_\gamma\) included in (2) as stipulated. All products here are finite except the already justified light factor and the absolutely convergent local multiplicity series. At each finite original degree the exact expansions are finite. The global Laurent constant extraction is the ordinary integral over \(|z|=1\), justified by uniform convergence of the local Laurent series there. Extract all \(v^k\) for \(k\le L\) and evaluate their sum at \(v=1\); Cauchy in \(|v|=v_0\) bounds the resulting analytic function by
\(C_B v_0^{-\lfloor L\rfloor}(\log N)^{A_B}/(1-v_0)\).
After Laurent balance the function is even in \(y\) (the ratio before factoring has only even powers after balance, as do \(R\) and \(\exp E\), both formally invertible). Regard it as analytic in \(x=y^2\), with radius \(R_N^2\) for \(x\) and \(R_N\) for \(T,T'\). Subtract the original matched light factor to exclude \(\delta=0\), obtaining \(B_{L,N}\) with
\[
 \sup_{|x|,|T|,|T'|\le R_N}|B_{L,N}|
        \le C_B e^{CL}(\log N)^{A_B}.
 \tag{6}
\]
The selected balanced nonzero germ is exactly \(R B_{L,N}\exp E_N^{\rm heavy}\) through all relevant clocks. The support \(p\ge\max(r,s)\) follows first for the actual selected ratio from degree balance and local numerator bounds, then for \(B_{L,N}\) by formal multiplication with \(R^{-1}\exp(-E)\), since the support semigroup is closed under product and inversion of series with constant 1. The margins at \(T=1\) or \(T'=1\) vanish: at either specialization all terms other than the fully zero positive/negative powers are excluded by balance and \(P_{k>0}(1)=0\); the δ=0 matched ratio equals 1 there, and \(R\exp E\) does as well. The constant \(x^0\) of \(B_{L,N}\) is zero.

## 5. Pointwise triangular derivative stability with near-unit light radius

Set \(R_N'=\exp(1/(2\log N))\). Cauchy from (6) (three variables) gives the absolute coefficient bound
\[
 \sum_{p,r,s}|b_{p,r,s}|(R_N')^{p+r+s}
 \le C_B e^{CL}(\log N)^{A_B+3},                         \tag{7}
\]
since each ratio \(R_N'/R_N\) geometric sum costs \(O(\log N)\).
All fixed polynomial moments similarly cost at most an additional fixed power of \(\log N\), by using one further radius \(\exp(1/(4\log N))\); in particular \(\sum|b|(p+r+s+p^2)=O_B(e^{CL}(\log N)^{A_B+5})\). The tail at numerator shell \(r+s=N\) is \(O_B(e^{CL}(\log N)^{A_B+3}e^{-N/(2\log N)})\).

Use the exact triangular per-clock monomial response (D) already independently audited: for \(D_0=N-r-s>0\), it is \(rs\,{\bf1}_{m=p}+\min((m-p)_+,D_0)\); for \(D_0=0\), \(rs\,{\bf1}_{m\ge p}\); for negative \(D_0\) zero. By the zero marginal identities of \(B_{L,N}\), subtract the common \(\min(m,N)\) in every light clock shell. The difference is bounded by \(p+r+s+p^2\) exactly as in short-total theorem. Thus the light contribution has the bound (A) with adjusted fixed power of \(\log N\).

For the heavy factor \(\exp E_N^{\rm heavy}-1\), truncate at \(p\le BN\); its total absolute norm is \(O_B(1/N)\), every positive numerator shell and every positive \(x\)-degree shell \(O_B(1/N^2)\), with zero \(x^0\) coefficient. These are the same already audited convolution estimates and do not require a fixed analytic radius. Multiply by the coefficient norm (7). The exceptional numerator shell \(r+s=N\) of the product is \(O_B(e^{CL}(\log N)^{A_B+3}/N^2)\) because the term from the heavy zero-numerator shell uses the exponentially small light shell above. Each positive \(p=m\) shell is bounded the same way since the heavy factor has no \(x^0\). The ordinary min multiplier is \(\le N\), the exceptional numerator shell and isolated \(p=m\) derivative multipliers are \(\le N^2\). Hence the heavy contribution also obeys (A). All constants are independent of \(L,N,m\); \(C\) can be taken \(\log(1/v_0)\) plus a fixed additive amount. The normalized clock error follows by summing \(O_B(N)\) clocks.

On a fixed plateau band \(m\ge(1+\epsilon)N\) the light clock error is even \(O_{B,\epsilon}(e^{CL}\log^{A_B'}N\exp(-c_\epsilon N/\log N))\) by exact low-shell identity \(N-r-s\) for \(p\le c_\epsilon N\), both margins zero, and tail (7). This is not needed for (A).

**Scope:** previously verified matched plateau remains \(K^{\rm match}_N(m)=\min(m,N)+O_B(1)\). Consequently only balanced differences with \(\sum_{|\delta_\gamma|=1}d_\gamma>c\log N\) remain after deleting the entire stated signed sector. Arbitrarily many double differences and their interactions with higher and common matched powers were accounted for, using the same finite triangular representation. No assertion of smallness for individual signed terms or the remaining long single-imbalance sector.
