# Actual clean Weyl norm below $10^{-13}$ by exact symbol moments and type-sensitive dyadic geometry

**Registry:** BGS-TRACE-1871. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


This companion of the independently obtained higher-power clean steps uses the original literal physical coupling $\tau=10^{-80}$, the exact clean finite Weyl lift of `physical_logarithmic_blank_winding_suppression_2026-12-04.md`, §§2–4, and the same dyadic admitted block partition, with weight exponent $p=23$. The new optimization uses the **actual finite Fourier coefficients** of the fixed model and the dyadic-index structure of a reverse-type far step, not an arbitrary small-strength estimate. It is an alternative strongest explicit constant for the combined high-power clean claim, not a separate claim about full unprojected quantum dynamics.

Let $A=L^{-t}$ have eigenvalues $\lambda,\lambda^{-1}$, $\lambda=3+2\sqrt2$, and coefficients in the basis $(1,\pm\sqrt2)$. Put $r(l)=\max(|l_u|,|l_s|)$, $d(l)=|l_u|+|l_s|$, $k(l)=\lfloor\log_2(4r(l))\rfloor\ge0$ on nonzero integer labels, stable type when $|l_s|\ge|l_u|$, and $Q_p(l)=2^{p(k(l)+1)}$ on stable type, $2^{-p(k(l)+1)}$ on unstable type. On any non-scalar **no-alias clean aperture** in $d(l)\le R$ and any total-jump cut whose per-step removed norm is at most $.01$, the actual translated cat-kick step $T$ satisfies
\[
        \boxed{\|Q_{23}TQ_{23}^{-1}\|_{2\to2}\le10^{-13},\qquad
               \|Q_{23}\|\|Q_{23}^{-1}\|\le(8R)^{46}.}             \tag{1}
\]
All translated real twist phases are retained. The elementary sine-Dyson bounds, complete admitted blocks and disallowed block Schur remain those of the native source, with the following stronger constants.

## 1. Exact symbol relative moment at exponent five

The actual physical model `fixed_map_path_model.md` has
\[
 g(q,p)=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100
       +r(q+1/2)\cos(2\pi p-\alpha)/100-1/10,
\quad r=(1-\cos14\pi q)(1+\cos2\pi q),
\quad e^{i\alpha}=(-3+4i)/5.
\]
Its exact $r$ Fourier coefficients are $r_0=1$, $r_{\pm1}=1/2$, $r_{\pm7}=-1/2$, $r_{\pm6}=r_{\pm8}=-1/4$, all others zero. Thus in the ordinary midpoint Fourier register $u=(j,b)$, $b=0,\pm1$, the coefficient majorants $c_{jb}=|\Re\widehat g_{jb}|+|\Im\widehat g_{jb}|$ are explicitly
\[
 c_{j0}=\left|\tfrac12\mathbf1_{|j|=7}+r_j/10-\mathbf1_{j=0}/10\right|
               +|r_{j-1}-r_{j+1}|/200,\quad
 c_{j,\pm1}=7|r_j|/1000 .
\]
The physical half translation on $r$ changes only signs in the $b\ne0$ coefficients. This is the actual 32-term generator (any equivalent Weyl parity convention preserves these modulus majorants), not a Fourier fit. For $E_-=2718/1000<e<E_+=2719/1000$, $\sqrt2<1.415$, the actual exact sine bound $|\Omega(u,l)|\le(\sqrt2|j|+|b|)d(l)$ yields the elementary weighted sum
\[
 \sum_u2N|\widehat g_u||\sin(\pi\Omega(u,l)/N)|e^{5d(u)}
 \le\frac{44}{7}\sum_{h=1}^9M_h E_+^{5h}d(l)<D d(l),
 \quad D=8.23\cdot10^{18},                                         \tag{2}
\]
where $M_h=\sum_{\max(1,|j|)=h} c_{jb}(1.415|j|+|b|)$. For clarity the exact nonzero grouped values $(h,M_h)$ are

| $h$ | $M_h$ |
|---|---|
| 1 | $10173/50000$ |
| 2 | $283/20000$ |
| 5 | $283/16000$ |
| 6 | $26669/50000$ |
| 7 | $906717/100000$ |
| 8 | $17721/25000$ |
| 9 | $2547/80000$ |

This groups $d(u)\le\max(1,|j|)$, uses only $2\pi<44/7$, and the rational RHS multiplier is strictly below $8.23\cdot10^{18}$ (approximately $8.22588221\cdot10^{18}$). Every elementary move increases $d(l)$ by at most nine. The actual relative rising-factorial Dyson sum therefore gives, with $t=D\tau$,
\[
 \sum_{u\ne0}|K_{l+u,l}|e^{5d(u)}
 \le(1-9t)^{-d(l)/9}-1\le2t d(l)e^{2t d(l)}.                    \tag{3}
\]
This is the same exact sine-Dyson series with its factorial denominators, keeping the original translated phases; summing their absolute weights is only used for specified far blocks. The same row bound uses the reversed kick. Cuts restrict integer total jumps on the nonaliased lift, and compressions restrict its rows and columns. Therefore they can only decrease the lifted absolute entry sums in (3); this is not an entrywise monotonicity claim for folded modular sums.

## 2. Three distinct far geometries, including the dyadic reverse-type estimate

The original admitted full block pairs, characterized by the existence of an edge with $x=d(u)\le r(l)/20$, have same-type index shift in the favorable direction by 2,3 or 4, and only stable-to-unstable cross type with $|k'-k|\le4$. Keep each full admitted block as in the older source. Its unweighted operator norm is at most $1+\delta$, $\delta\le.01$, so exact ratio sums bound the admitted operator by $(1+\delta)(s_p+c_p)$, where $s_p=2^{-2p}+2^{-3p}+2^{-4p}$, $c_p=2^{-2p}/(1-2^{-p})$. This is the same geometric block sum as previous refinements, not a new mask.

Every disallowed edge has $x>r/20$ and $r'\le6r+x<121x$. Nonzero integer labels have $r,r'>1/4$ and $4r<2^{k+1}\le8r$. For $l'=Al+u$, the ratio in same-type edges is much smaller than a generic product:

* Stable-to-stable: $r'=|l'_s|\le\lambda^{-1}r+x$, hence $Q_p(l')/Q_p(l)\le(2r'/r)^p\le(.344+8x)^p\le[8(1+x)]^p$.
* Unstable-to-unstable: $\lambda r\le r'+x$, hence $Q_p(l')/Q_p(l)\le(2r/r')^p\le[.344(1+4x)]^p\le[8(1+x)]^p$.
* Stable-to-unstable: the ratio is at most one.

Only unstable-to-stable has a product of the two weights. In that case $|l_u|=r$, $|l'_s|=r'\ge|l'_u|$ implies
\[
 x\ge(\lambda-\lambda^{-1})r=4\sqrt2 r\ge5.656r,\qquad
 r'\le\lambda^{-1}r+x<1.031x .                                    \tag{4}
\]
These stronger far-distance inequalities are used again in the residual exponential. The dyadic structure sharpens the product ratio even beyond $12x^2$. If $k'-k\le2$, then $2^{k+k'+2}\le16\,2^{2k}$ and $x\ge4\sqrt2\,2^k/4$, so $2^{k+k'+2}\le8x^2$. If $k'-k\ge3$, then $r<2^k/2\le2^{k'}/16$, $r'\ge2^{k'}/4$. Since the output is stable, $x\ge |u_s|\ge r'-\lambda^{-1}r\ge .23925\,2^{k'}$ using $\lambda^{-1}<.172$. Also $2^{k+k'+2}\le.5\,2^{2k'}$, and $9(.23925)^2>.5$. In both cases the reverse ratio satisfies
\[
              Q_p(l')/Q_p(l)=2^{p(k+k'+2)}\le(9x^2)^p.              \tag{5}
\]
No arithmetic lower bound on $x$ beyond the displayed exact geometry is needed. The cases at the dyadic transition $k'-k=2,3$ are included explicitly.

## 3. Separate Schur estimates and the resulting strongest explicit constant

Put $p=23$, $b=1/10$, $a=5-b=49/10$. For same type absorb $[8(1+x)]^p e^{-ax}$ by the rational maximum bound
\[
 M_S=8^p E_+^5(p/(E_-a))^p;
\]
for reverse type absorb $(9x^2)^p e^{-ax}$ by $M_U=9^p(2p/(E_-a))^{2p}$. These follow from the elementary maxima at $1+x=p/a$ or $x=2p/a$. The remaining $e^{-bx}$ is paid using the far distance. The postcat input to (3) has $d(Al)\le12r$, and reversed kick input $d(l')\le2r'$. Therefore bounds on absolute weighted row and column sums are
\[
 \begin{array}{ll}
 B_{S,c}=M_S\,24t/[E_-(b/20-24t)], & B_{S,r}=M_S\,4t/[E_-(b/121-4t)],\\
 B_{U,c}=M_U\,24t/[E_-(5.656b-24t)], & B_{U,r}=M_U\,4t/[E_-(b/1.031-4t)],\\
 B_{F,c}=24t/[E_-(5/20-24t)], & B_{F,r}=4t/[E_-(5/121-4t)].
 \end{array}                                                       \tag{6}
\]
Here $S$ denotes both same-type blocks, $U$ the unstable-to-stable reverse block using (4), and $F$ the stable-to-unstable forward block whose weight ratio is at most one, so it can retain the entire exponent five. For each column, e.g. (3) gives $24tr e^{24tr}$, and the remaining exponential gives $e^{-br/20}$ or $e^{-5.656br}$ as appropriate. Maximizing $v e^{-cv}\le1/(E_-c)$ proves the first factors; row proof is the same with $4tr'$ and the output-distance estimate. All denominators are positive by the actual $t=8.23\cdot10^{-62}$.

These six explicit rational expressions satisfy
\[
 \max(B_{S,c},B_{S,r})<3.687\cdot10^{-30},\quad
 \max(B_{U,c},B_{U,r})<6.589\cdot10^{-14},\quad
 \max(B_{F,c},B_{F,r})<3\cdot10^{-60},\quad
 s_{23}+c_{23}<2.843\cdot10^{-14}.                                  \tag{7}
\]
The weighted disallowed same-type operator is block diagonal across the two types and has norm at most the maximum of their scalar Schur bounds; the two cross-type blocks are off-diagonal, so their combined norm is the maximum of their norms (not their sum). Each ordinary Schur bound is in turn at most the maximum of its row/column pair in (7). Thus the complete weighted norm is bounded by
\[
 1.01(2.843\cdot10^{-14})+3.687\cdot10^{-30}+6.589\cdot10^{-14}<10^{-13}.
\]
The condition number follows from $2^{k+1}\le8r\le8R$ as in earlier weights. This proves (1), with exact rational constants. The dyadic reverse factor, type-specific residual damping and exact physical Fourier series are all used; the stated constant is not an empirically extrapolated optimum.

## 4. Stronger actual clustered signed sectors, and final combined scope

Apply (1) to the same explicit common-cut full-Bloch fixed-origin formula of the clustered native proof TRACE1863 and its topological entropy/rectangular extension TRACE1870. In the latter the actual total-jump cutoff is $J=\lfloor.17N\rfloor$, its one common Fourier error is $\delta=e^{-3.225N}$, lifted aperture has $|l_s|\le.207N, |l_u|\le.037N$ ($R=.244N$), exact no alias, and each original zero interval loses at most eight dates. The exact fixed-origin terminal phases and scalar deletion are as in those proofs; the higher power of $Q$ changes only condition numbers. Thus (5) of the twenty-power companion now has clean factor $10^{-13(m-K-8q)}$, endpoint weight $(8R)^{46q}$ and **unchanged** global square-root-support error $\sqrt{s}N^2m\delta(1+\delta)^m$.

Let $H=\log\lambda$, $b_*=13\log10$, $q=\lfloor m/[\log(2N)\log\log(3N)]\rfloor$, $K=\lfloor\epsilon m\rfloor$. For full carry language $H_0=H$, for binary $\{0,(1,-1)\}$ take $H_0=\log2$. Exact word-entropy bounds give $\log s\le H_0K+o(m)$. Nonempty classes force $m\ge\log(2N)\log\log(3N)$, so all endpoint-weight and dimension factors are subexponential in $m$. Therefore, on the full integer clock interval $1\le m\le DN$, the genuine selected after-root-sum $\ell^1$ is $O(\exp[-c\log N\log\log N])$ if
\[
             \epsilon H_0<(1-\epsilon)b_*,\qquad D\epsilon H_0/2<3.225.
\]
In particular full arbitrary carry alphabet with $\epsilon=.94$ through $D=3.8$ satisfies the inequalities already using $H<1.763$, $b_*>29.9$. On the whole strict pre-Heisenberg harmonic prefix every fixed $\epsilon<b_* /(b_*+H)=.94439\ldots$ qualifies. Binary $\epsilon=.975$ through $5N$ also satisfies them and meets the independently proved distinct-primitive ground entropy cap ($.975\log2<-\log(0.42)$). Full-alphabet primitive **rooted-mask** excision still has its separate sufficient entropy restriction, not lifted by a stronger clean weight alone. On fixed macroscopic bands the same classes contain an exponentially large genuine positive-mass subset at a fixed extensive carry density by the earlier exact periodic strip and binary-language theorems. Applying these rates to the full one-copy $S_2$ target uses the original rooted $C_m$ directly. No claim is made for arbitrary distributed dense words with no adequate zero coverage, the complete literal pinned prefix, or BGS.

These improvements belong to the same combined high-power clean result, alongside the independently validated seventh-, twenty- and twenty-one-power proofs and their applications. The novelty of this strongest constant is the **dyadic reversal factor 9**, the truly fixed physical 32-term symbol's weighted moment and the different residual damping on the reversing block. It is not a new independent phase model or an inference from higher tensor Haar statistics.
