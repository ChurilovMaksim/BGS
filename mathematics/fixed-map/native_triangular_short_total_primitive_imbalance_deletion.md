# Native triangular determinant ratio: signed deletion of all short total primitive multiplicity imbalances, with unrestricted common repetitions

**Stable claim:** BGS-TRACE-1213

**Independently audited scoped theorem.** Keep the actual literal \(U_N\), \(N=41^n\), fixed \(\tau=10^{-80}\), exact physical W6 primitive Fredholm factors, and exact direct/reflected triangular representation from the two independently audited notes
\(\texttt{native_exact_w6_primitive_matched_determinant_ratio.md}\) and
\(\texttt{native_w6_projected_matched_full_canonical_plateau.md}\)
(including exact general per-clock shift identity (D) in §6).

For any real \(L\ge1\), on each represented ratio term define its primitive multiplicity difference \(\delta_\gamma=k_\gamma-\ell_\gamma\), where \(k_\gamma,\ell_\gamma\) are its positive and negative Fredholm marker degrees. Select *all* nonzero balanced vectors \(\delta\) of total imbalance time
\[
0<|\delta|_d:=\sum_\gamma d_\gamma|\delta_\gamma|\le L,\qquad
\sum_\gamma d_\gamma\delta_\gamma=0.
\]
Balance is automatic after the original physical global center average, including reflection of both numerators. The selection imposes no restriction on the common multiplicities \(\min(k_\gamma,\ell_\gamma)\), nor on the periods of matched primitives. Write \(K^{\rm imbal}_{N,L}(m)\) for the resulting additive signed mixed source derivative at clock \(m\), after exact finite triangular projection. For every fixed \(B>0\) and all \(1\le m\le BN\), there are constants \(C,C_B\) independent of \(L,m,N\) such that
\[
|K^{\rm imbal}_{N,L}(m)|\le C_B e^{CL}.
\tag{A}
\]
Thus for *any* bounded weight supported in \(0<m/N\le B\),
\[
N^{-2}\left|\sum_{m\ge1} w(m/N) K^{\rm imbal}_{N,L}(m)\right|
 \le C_{B,w} e^{CL}/N .
\tag{B}
\]
In particular, choosing \(L=c\log N\) with a sufficiently small fixed \(c>0\) deletes this whole unequal-primitive sector with \(o(1)\) error from the actual canonical statistic, including all common matched repetitions, not just terms with small total clock. Moreover the light portion of this selected sector is exponentially small on each fixed band bounded away above \(m/N=1\). There are no independent primitive phase averages, no positivity assertion about signed sectors, and no conclusion for the unrestricted imbalance remainder.

## 1. Exact balanced difference decomposition

Let \(D_U(z)=\prod_\gamma\det(I-z^{d_\gamma}T_\gamma)\) be the exact W6 analytic germ established in the primitive-matched theorem. In the positive side of the ratio, set \(T=C/A\); for the negative side set \(T'=D/B\) and \(x=AB\). The local expansion on a primitive has coefficients
\[
P_{\gamma,k}(T^d)
 =[\xi^k]\frac{\det(I-T^d\xi\,T_\gamma)}
                    {\det(I-\xi\,T_\gamma)},
\quad   P_{\gamma,0}=1,\quad
P_{\gamma,k}(1)=0\ \ (k>0),
\quad \deg P_{\gamma,k}\le k.
\]
A bar on a polynomial below means conjugating coefficients only. The positive/negative factors carry \(A^{dk}\), \(B^{d\ell}\), respectively. Equivalently introduce Laurent phase markers \(z_\gamma^{k-\ell}\) formally; the physical unit-circle center is the substitution \(z_\gamma=z^{d_\gamma}\). At each finite total degree the expansion is finite because there are only finitely many geometric primitives of bounded period and all powers are nonnegative. The center integral in either the direct or doubly reflected representation retains precisely the terms with \(\sum d_\gamma(k_\gamma-\ell_\gamma)=0\). The determinant phases of the doubly reflected numerator cancel exactly and the physical center exponent is preserved, as already checked in the projected matched theorem. This is *not* an independent integral in each Laurent marker.

For a balanced difference vector of finite support \(S=\{\gamma:\delta_\gamma\ne0\}\), set
\(\delta_+=\max(\delta,0)\), \(\delta_-=\max(-\delta,0)\), and
\[
M=\sum_\gamma d_\gamma(\delta_\gamma)_+
 =\sum_\gamma d_\gamma(\delta_\gamma)_-
 =|\delta|_d/2.
\]
Write
\[
G_\gamma(x,T,T')=\sum_{b\ge0}x^{db}P_{\gamma,b}(T^d)\overline P_{\gamma,b}(T'^d),\\
J_{\gamma,\delta}(x,T,T')=
 \sum_{b\ge0}x^{db}
 P_{\gamma,b+\delta_+}(T^d)\overline P_{\gamma,b+\delta_-}(T'^d).
\]
The exact coefficientwise balanced difference germ is
\[
F_\delta=x^M\prod_{\gamma\in S}J_{\gamma,\delta_\gamma}
                  \prod_{\gamma\notin S}G_\gamma .       \tag{1}
\]
Indeed the exponents \(k=b+\delta_+\), \(\ell=b+\delta_-\) on \(S\) and \(k=\ell=b\) elsewhere give total positive and negative powers each equal to \(M+\sum_\gamma d_\gamma b_\gamma\). Thus every monomial \(x^p T^r T'^s\) in \(F_\delta\) has \(p\ge\max(r,s)\), with \(p\ge M\). A nonzero balanced vector has at least one positive and one negative entry, so (1) vanishes identically at either \(T=1\) or \(T'=1\).

For each such germ apply the same triangular direct/reflected finite projection \(H_N\) as in the previous theorem: a monomial \(x^pT^rT'^s\) is retained directly when \(r+s\le N\), and is additionally represented by \(x^{p+N-r-s}T^{N-s}T'^{N-r}\) when \(r+s<N\). This is a partition of original numerator coefficient pairs, not of the represented pairs. Selecting differences in the represented ratio terms gives exactly the additive signed physical remainder partition
\[
K_N(m)=K_N^{\rm match}(m)+\sum_{\delta\ne0,\ \sum d\delta=0}K_N^{F_\delta}(m),
\]
where \(K_N^F(m)=[x^m](T\partial_T T'\partial_{T'} H_NF)|_{T=T'=1}\). Each clock has only finitely many contributing \(\delta\), by \(M\le p\le m\) and finite primitive count. This selects a representation-dependent part of the original statistic; no regrouping relies on a summability assumption at the unit physical radius.

## 2. Uniform analytic light factor for each difference vector

Use the exact heavy/light factorization of the full matched product
\[
\prod_\gamma G_\gamma = R\,L_N^{\rm light}\exp E_N^{\rm heavy},
\quad R=\frac{(1-xT)(1-xT')}{(1-x)(1-xTT')},
\quad
E_N^{\rm heavy}=\sum_{d\ge d_0}\eta_{d,N}x^d(1-T^d)(1-T'^d),
\]
with \(|\eta_{d,N}|\le C N^{-2}\exp(Cd/N^2)\). The light factor is bounded analytic on a fixed tridisk of radius \(R_*>1\), and all its monomials satisfy the same support constraint \(p\ge\max(r,s)\). Its construction uses finite small-period products unlogged, while \(G_\gamma\) for \(d\ge d_0\) satisfy \(|G_\gamma-1|\le1/2\) there and are logged analytically. This radius can be shrunk to a still fixed \(R_*>1\); all bounds below are on this smaller tridisk.

Remove the matched factors on \(S\) as follows. For \(d<d_0\) omit exactly those factors from the finite product in the light definition, without division; they may have zeros on the tridisk. For \(d\ge d_0\), multiply the light factor by \(\exp(-\sum_{\gamma\in S,d\ge d_0}\log G_\gamma)\); the logs are uniformly bounded since \(|G_\gamma-1|\le1/2\). The same heavy factor \(E_N^{\rm heavy}\) is retained in this algebraic factorization; the large-period removed terms are accounted for by their full analytic logs, and the small-period removal only by omitting the actual finite product. In particular
\[
\prod_{\gamma\notin S}G_\gamma=R\,L_N^{(S)}\exp E_N^{\rm heavy},
\quad
\sup_{R_*}|L_N^{(S)}|\le C\exp(C|S|).
\]
The support constraint persists: each \(\log G\) has zero constant and this support, and finite products and such formal exponentials preserve it. The light bound for the finitely many small-period choices is uniform over \(N,S\), using the original uniform individual factor bounds rather than dividing by any \(G_\gamma\).

For completeness the local mismatched factors have a uniform quantitative bound. Use the actual W6 estimates
\(\|T_\gamma\|\le .415^d\), \(\|T_\gamma\|_1\le C\Lambda_\gamma^{-1/2}\exp(Cd/N^2)\), \(\Lambda_\gamma\ge5^d\).
On \(|\xi|=(.7R_*)^{-d}\) and \(|T|\le R_*\), both Fredholm log series in the ratio defining \(P\) are bounded by one uniform constant: \(|\xi|\max(1,|T|^d)\|T_\gamma\|\le(.415/.7)^d<1\), and \(|\xi|\max(1,|T|^d)\|T_\gamma\|_1\le C(1/(.7\sqrt5))^d\exp(Cd/N^2)\) is uniformly bounded for large \(N\). Hence Cauchy gives
\[
|P_{\gamma,k}(T^d)|\le C(.7R_*)^{dk}\quad(k\ge0).
\]
Choose \(R_*\) close enough to 1 that \(.49R_*^3<1\). Summing the geometric \(b\) series yields
\[
\sup_{R_*}|J_{\gamma,\delta}|\le C_1(.7R_*)^{d|\delta|}.
\]
In (1) we therefore have the exact factorization
\[
F_\delta=R\,B_{\delta,N}\exp E_N^{\rm heavy},
\qquad B_{\delta,N}=x^M L_N^{(S)}
                   \prod_{\gamma\in S}J_{\gamma,\delta_\gamma},
\quad \sup_{R_*}|B_{\delta,N}|\le C e^{CM}.             \tag{2}
\]
The support condition of \(B_{\delta,N}\) follows because the prefactor \(x^M\) supplies both positive and negative remaining powers for the combined mismatched polynomials; the same support for the complementary light factor was just verified. Both margins of \(B_{\delta,N}\) vanish identically at \(T=1\) or \(T'=1\). Also \(M>0\) so there is no \(x^0\) coefficient.

## 3. All difference vectors within a total imbalance budget

The actual primitive count is \(O(\lambda^d/d)\) and there are two signs at each nonzero coordinate. For a fixed real \(0<h<1/\lambda\) the positive ordinary generating product
\[
\prod_\gamma\left(1+2\sum_{j\ge1}h^{d_\gamma j}\right)
\]
is finite: its logarithm is bounded by a constant times \(\sum_d(\lambda h)^d/d\). Expanding it with nonnegative coefficients bounds the number of *all* integer difference vectors of total length at most \(L\) by \(C_h h^{-L}\). Restricting to balanced nonzero vectors only decreases the count. Thus the single finite sum
\[
B_{L,N}=\sum_{\substack{0<|\delta|_d\le L\\\sum d\delta=0}}B_{\delta,N}
\]
is analytic on the same fixed tridisk, bounded there by \(C e^{CL}\). By Cauchy on a smaller fixed tridisk its coefficients \(b_{p,r,s}\) have
\[
\sum_{p,r,s}|b_{p,r,s}| R_1^{p+r+s}\le C e^{CL},
\qquad R_1>1.
\tag{3}
\]
They have support \(p\ge\max(r,s)\), no constant term, and for *each* \(p,r,s\) the exact margin identities \(\sum_s b_{p,r,s}=0\), \(\sum_r b_{p,r,s}=0\). The finite budget sum of represented terms is exactly \(R B_{L,N}\exp E_N^{\rm heavy}\). This includes arbitrarily many common repetitions in \(G_\gamma,J_{\gamma,\delta}\): no cutoff has been imposed on \(b\).

## 4. Pointwise signed deletion estimate

Apply the audited per-clock shift identity of the projected plateau theorem: set \(D_0=N-r-s\). For \(D_0\ge1\),
\[
K_N^{x^pT^rT'^s R}(m)
 =rs\,{\bf1}_{m=p}+\min((m-p)_+,D_0);
\]
for \(D_0=0\) it is \(rs\,{\bf1}_{m\ge p}\); for \(D_0<0\) it vanishes. This is the exact finite triangular identity including the seam at the reflected constant monomial. The comparison with \(\min(m,N)\) differs by at most \(p+r+s+p^2\) in every case: in the first case the min terms differ by at most \(p+r+s\), and \(rs\le p^2\); in the exceptional or excluded cases \(N\le r+s\). The sum of \(b\) coefficients at each \(p\) is zero; hence subtract \(\min(m,N)\) before summing. By (3), \(K_N^{R B_{L,N}}(m)=O(e^{CL})\) uniformly in \(m\). If \(m\ge(1+\epsilon)N\) and \(p\le c_\epsilon N\) for a fixed sufficiently small \(c_\epsilon>0\), the coefficient shift identity instead equals exactly \(N-r-s\); this is annihilated by both margin identities at each \(p\). Only the exponentially small light tail in (3) remains, giving \(O_\epsilon(e^{CL-c_\epsilon' N})\) (absorb polynomial factors by reducing \(c_\epsilon'\)). This high-band strengthening uses \(r+s\le2p\) and \(m>p\), so the exceptional seam is excluded in this low-degree range.

For the heavy factor work modulo \(x^{\lfloor BN\rfloor+1}\); reflection never decreases the original \(x\)-degree, so no discarded term enters. By the already checked coefficient estimate for \(E_N^{\rm heavy}\), \(F=\exp E_N^{\rm heavy}-1\) has absolute total coefficient norm \(O_B(N^{-1})\), each positive total numerator shell \(r+s=q\) norm \(O_B(N^{-2})\), and each positive \(x\)-degree shell norm \(O_B(N^{-2})\), with no \(x\)-degree zero. These estimates follow directly by convolution from \(|\eta_{d,N}|\le C_BN^{-2}\) for \(d\le BN\); a positive numerator shell in a product must use at least one positive-shell factor. Multiplication by \(B_{L,N}\), with (3), yields
\[
\|B_{L,N}F\|_1=O_B(e^{CL}/N),\quad
\|B_{L,N}F\|_{r+s=N,1}=O_B(e^{CL}/N^2),\quad
\|B_{L,N}F\|_{p=m,1}=O_B(e^{CL}/N^2)\ (m>0).
\]
For the exceptional numerator shell use the positive shells of \(F\) times the total light bound, plus its zero shell \(O_B(N^{-1})\) times exponentially small light tail at \(r+s=N\). The positive \(x\)-degree shell follows by the absence of \(p=0\) in \(F\). Now each min part of the shift identity is bounded by \(N\), its exceptional \(r+s=N\) multiplier by \(N^2\), and its isolated \(p=m\) multiplier by \(N^2\) for retained \(r+s\le N\). Thus \(K_N^{R B_{L,N}F}(m)=O_B(e^{CL})\).

Combining light and heavy proves (A). Sum over \(O_B(N)\) clocks with normalized factor \(N^{-2}\) to obtain (B). Together with the exact established selected matched plateau \(K_N^{\rm match}(m)=\min(m,N)+O_B(1)\), this proves for the native canonical tent-squared weight
\[
 V_N=\frac83+V_{N,\{|\delta|_d>c\log N\}}^{\rm unmatched,triangle}+o(1)
\]
for some fixed \(c>0\). The remaining signed contribution still comprises all high total primitive imbalances in this physical finite representation and is not bounded by this argument.
