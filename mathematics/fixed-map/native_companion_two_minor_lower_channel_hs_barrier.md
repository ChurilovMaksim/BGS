# Two-companion-minor representation of the lower secular channel

**Companion to the exact rational-character theorem, not an additional native limit claim.** Retain the actual literal simple $U_N$, zero characteristic, $\tau=10^{-80}$, $N=41^n$. Use the exact finite polynomial $P_N$ and its lower diagonal coefficients $c_{p,L}$ from the global anti-reciprocal Gram theorem. Below, $c_j$ with one subscript always denotes a secular coefficient, not a lower-channel coefficient. This proof gives the lower-channel rational character equality directly from elementary interpolation and the Weyl alternant, then an exact $N$-dimensional two-minor representation. The resulting signed telescoping is **not** an estimate of native inter-source compensation.

## 1. Exact elementary coefficient identity without a universal rational Cauchy theorem

Write $D(z)=\det(I-zU)=\sum_{j=0}^N c_j z^j$, $1/D(z)=\sum_{j\ge0}h_jz^j$, and set $h_j=0$ for $j<0$. Let $F_p(T)=\sum_r c_r h_{p-r}T^r$ be the ratio coefficient (with $c_r=0$ off $0\le r\le N$), and for $p\ge1$ set
$$
  g_{p,r}=[T^r](F_p(T)/(1-T))=\sum_{i=0}^r c_i h_{p-i}.
$$
It vanishes for $r\ge\min(p,N)$; put $g_{p,r}=0$ for $p\le0$. Let 
$$
G=(Z-1)/((1-T)(1-T'))=\sum_{p\ge1}x^p G_p(T)\overline{G_p}(T').
$$
where $G_p=F_p/(1-T)$ and $Z$ is the original exact centered ratio. The raw divided error is
$$
 C_{\rm act}=G-\frac{xZ}{(1-xT)(1-xT')}.
$$
This follows from $R^{-1}=1-x(1-T)(1-T')/((1-xT)(1-xT'))$. The universal tail removed in $P_N$ is supported on $r,s\ge N$, so every lower coefficient with $L=r+s\le N-2$ is unchanged.

Fix $r,s\ge0,\ L\le N-2,\ d=N-1-L>0$. For $p\ge1$ the coefficient of the convolution term $xZ/((1-xT)(1-xT'))$ at $x^pT^rT'^s$ factors exactly as
$$
 \left(\sum_{a=0}^r c_{r-a}\overline{h_{p-s-1-a}}\right)
 \left(\sum_{b=0}^s \overline{c_{s-b}}h_{p-r-1-b}\right).        \tag{1}
$$
Indeed the $a,b$ shift gives the pair of ratio entries $F_{p-1-a-b,r-a}\overline{F_{p-1-a-b,s-b}}$; substituting the elementary $c,h$ formulas separates the independent summations. Terms with negative first degree are automatically zero under $h_j=0$. The $p-1-a-b=0$ term uses precisely $F_0=1$ and obeys the same formula.

The total secular convolution $\sum_i c_i h_{p+d-i}=0$ and self-inversive $c_{N-b}=c_N\bar c_b$ give
$$
g_{p+d,r+d}
  =-\sum_{i=N-s}^N c_i h_{p+d-i}
  =-c_N\sum_{b=0}^s\overline{c_{s-b}}h_{p-r-1-b}.
$$
The conjugate version with $r,s$ interchanged equals $-\bar c_N$ times the first factor of (1). As $|c_N|=1$, the lower physical coefficient itself is therefore exactly
$$
[x^p T^r T'^s]P_N
       =g_{p,r}\bar g_{p,s}-
                   g_{p+d,r+d}\bar g_{p+d,s+d}.                 \tag{2}
$$
This is a per-coefficient statement before summing $r+s=L$, and uses no stable-range character product theorem.

## 2. Companion interpolation and the rational character

Let $P_U(z)=z^N+c_1z^{N-1}+\cdots+c_N=\prod_i(z-\lambda_i)$. Denote by $M$ multiplication by $z$ in the $N$-dimensional quotient polynomial algebra modulo $P_U$, in the ascending monomial basis $e_0,\ldots,e_h$, $h=N-1$. This notation does not denote the bare quantum cat matrix. It is invertible because the roots are on the unit circle. Evaluation at the distinct actual $\lambda_i$ is an invertible Vandermonde change of basis and sends $M$ to $\operatorname{diag}\lambda_i$.

The elementary interpolation identity is
$$
\sum_{a\ge0}u^a(M^a e_0)_i
                  =u^i D_{\le h-i}(u)/D(u),\qquad 0\le i\le h. \tag{3}
$$
For a direct proof multiply $\sum_{i=0}^h u^i D_{\le h-i}(u)z^i$ by $1-uz$. The result is $D(u)-u^N P_U(z)$, hence gives $D(u)$ in the quotient. Since $M^j e_0=e_j$ for $0\le j\le h$, (3) gives every positive-power entry by shifting its index. Reversal $J e_i=e_{h-i}$ obeys $M^{-p}=J\overline{M^p}J$: on the roots $J\bar f(z)=z^h\overline{f(z)}$, where conjugating multiplication by $z$ is multiplication by $z^{-1}$.

Put $n=h-r=s+d$. For $p\ge1$ the entries $(M^p)_{nn}=g_{p,r}$, $(M^{-p})_{ss}=\bar g_{p,s}$, $(M^p)_{sn}=g_{p+d,r+d}$, and $(M^{-p})_{ns}=\bar g_{p+d,s+d}$ follow from (3) and reversal. Thus (2) is precisely
$$
 \boxed{\quad [x^p T^rT'^s]P_N=
             (M^{-p})_{ss}(M^p)_{nn}
                         -(M^p)_{sn}(M^{-p})_{ns} .\quad}        \tag{4}
$$
The right side is a two-column interpolation minor in the quotient algebra, a true $N$-dimensional representation instead of exponential-dimensional hook tensors.

When $r,s<p$, the rational irreducible of highest weight
$(p-r,1^r,0^{N-r-s-2},-1^s,-(p-s))$ has Weyl alternant exponents equal to $0,\ldots,h$ with the two holes $s,n$ replaced by $s-p,n+p$. Replace those two base Vandermonde columns, using the interpolation coordinates $M^{-p}e_s,M^p e_n$. Its determinant divided by the original Vandermonde is the minor (4). Moving the new smallest column from position $s$ to the beginning and the new largest column from $n$ to the end contributes precisely $(-1)^{s+h-n}=(-1)^{r+s}$. Thus the signed rational character equals (4) without using a universal Cauchy identity. If $s\ge p$, $M^{-p}e_s=e_{s-p}$, and both relevant entries vanish; if $r\ge p$, $M^pe_n=e_{n+p}$ and both relevant entries vanish. This covers the unsupported hooks as zero (and agrees with the exact formal support). Summing over $r+s=L$ proves
$$
 c_{p,L}=\sum_{s=0}^L \big[(M^{-p})_{ss}(M^p)_{s+h-L,s+h-L}
                    -(M^p)_{s,s+h-L}(M^{-p})_{s+h-L,s}\big].
$$
The interpolation proof was for the distinct roots of the native map; the polynomial coefficient identity extends by continuity at repeated roots if wanted. It is an alternative finite algebra proof of the existing rational-character representation, not a separate asymptotic assertion.

## 3. Exact signed telescoping does not create free native cancellation

This lower-dimensional representation makes the remaining scalar circularity explicit. For $0\le s<n\le h$, $d=n-s$, denote the first product of (4) by $a_{s,n}(p)$, and let $a_{n,s}(p)=(M^{-p})_{nn}(M^p)_{ss}$. Because $M^j e_0=e_j$, its off-diagonal product is exactly $a_{n,s}(p+d)$. Also
$$
 a_{s,n}(p-d)=(M^{-p})_{s,n}(M^p)_{n,s}\qquad(p>d).
$$
Thus summing the canonical coefficient identity with weights $w_p-w_{p+d}$ ($w_p=w(p/N)$), and reindexing the shifted terms, gives for every active $p>N$
$$
 \sum_{s<n}
 \big[(M^{-p})_{ss}(M^p)_{nn}+(M^{-p})_{nn}(M^p)_{ss}
       -(M^{-p})_{s,n}(M^p)_{n,s}-(M^{-p})_{n,s}(M^p)_{s,n}\big]
             =|\operatorname{Tr}U^p|^2-N .
$$
The boundary shifts are legitimate since $d\le N-1$ and the canonical weight is supported strictly above $N$. The equality is exactly the product-of-traces identity minus $\operatorname{Tr}(M^{-p}M^p)=N$. It therefore restores the complete desired scalar deficit and does not prove its cancellation. Bounding the minors by ordinary companion spectral radius (one) loses their angular interference, and the companion's eigenvector Vandermonde conditioning is not controlled by local near-orthogonality of short monomial prefixes. In particular controlling only the norm of the physical unitary, which is exactly one, does not transfer a bound to all dual interpolation rows.

## 4. Deterministic failure of necessity of the proposed lower-channel HS budget

This paragraph is deliberately **nonnative**. It reuses the already known sharp clock-cluster boundary construction of TRACE2284, replicated by the same root-of-unity device as the coarse-prefix comparisons. The new point is a direct lower-channel HS failure even when the canonical scalar has its target limit and the coarse native all-clock exponential upper guard holds. It is not a counterexample to the literal map, not an argument that the budget is insufficient, and does not claim matching the exact native short complex traces.

Fix any $A>1$ in the usual all-clock bound $C A^m$. On $N=41^t$ choose a divisor $L=41^j\asymp\log N$ with $L\ge\log N/\log A$, and let $M_0=N/L$ (thus $M_0\to\infty$). Start with the $M_0$-clock; remove $a=2\lfloor\sqrt{M_0}/2\rfloor$ consecutive nodes conjugate-symmetrically about $-1$, and insert $a$ copies of 1 in their place. Keep the original site at 1. At every active base canonical clock the old clock trace is zero, the removed geometric run is $O(1)$ uniformly, and the inserted trace equals $a$. Hence its normalized canonical energy tends to $8/3$, because $a^2/M_0\to1$.

Replicate by taking all the $L$-th roots of every resulting base eigenvalue. The full determinant is $D_N(z)=D_{M_0}(z^L)$; its $m$-trace vanishes unless $L\mid m$, and at $m=Lr$ equals $L p_r^{\rm base}$. The full canonical energy is therefore **exactly** the base canonical energy, tending to $8/3$. All nonzero positive traces obey $|p_m|\le N\le A^L\le A^m$. This is only the coarse all-clock prefix upper, not equality of the true native prefix.

The removed nodes $\zeta$ have negative real parts, and are conjugate-paired, so their product $P_{\rm rem}(z)=\prod_{\rm removed}(1-\zeta z)$ has nonnegative real coefficients with constant one (each pair gives $1-2\operatorname{Re}\zeta\,z+z^2$). The base inverse secular polynomial is exactly $P_{\rm rem}(z)/[(1-z)^a(1-z^{M_0})]$. At $r=\lfloor M_0/2\rfloor$ its coefficient $h_r^{\rm base}\ge\binom{r+a-1}{a-1}\ge (r/(a-1))^{a-1}$. In the replicated inverse determinant the coefficient at $p=Lr$ is this same value, whereas the coefficient at $p-1$ is zero. The lower channel at $L_{\rm degree}=0$ is exactly $[x^pT^0T'^0]P_N=|h_p|^2-|h_{p-1}|^2$ from (2) (or directly setting $r=s=0$ in the convolution formula). Therefore in the macroscopic $p$-range of the sufficient HS condition,
$$
 |c_{p,0}|\ge(r/(a-1))^{2(a-1)},\qquad p=L\lfloor M_0/2\rfloor\asymp N.
$$
This grows faster than every power of $N$; in particular the proposed lower-channel HS budget $o(N)$ fails grossly on this correctly targeted canonical sequence. If simple spectra are required, perturb all repeated phases by sufficiently small distinct amounts at each finite $N$. Continuity preserves the strict coefficient lower with an arbitrary fixed factor loss, and perturbations can be made so small that the scalar energy difference and the coarse prefix effect both vanish. No such artificial perturbation estimates the actual native coefficients.

The point is that large lower-channel coefficients can and do cancel in their signed aggregate; a strong unsigned HS budget is sufficient but not necessary, even for the intended scalar and with the coarse pressure upper. Actual global phase control in the signed native grouping remains necessary. No native scalar limit, unit void limit or Sine law is proved here.
