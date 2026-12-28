# Counting signed Cayley spectral flow: actual unfolded transport through level 32

**Finite physical result.** For the unchanged $U=e^{isA}M$, $s=N10^{-80}$, $N=41^n$, zero characteristic, let $\mu_U,\mu_M$ be their unweighted empirical probabilities on the *unfolded* circle of circumference $N$, with all multiplicities and the same phase origin. Then
\[
        W_1(\mu_U,\mu_M)<0.043\quad(1\le n\le32),\qquad
        W_1(\mu_U,\mu_M)<0.000039\quad(1\le n\le31).                               \tag{1}
\]
This is dimensionless in mean-spacing units; it is not merely closeness of folded phases at one return. The proof uses the precise **signed discrepancy** between counting staircases, rather than declaring every eigenvalue near a bad barrier untracked. For the fair binary absolute secular-slope mask and $H=41^5/5$, the literal two-position joint probability therefore exceeds $0.413$ at $n=32$ and $0.4995$ at every $5\le n\le31$, compared with the rigorous sine upper bound $0.290$. The signed transport estimate itself covers all indicated levels, including the small ones. No extension to an infinite fixed-$\tau$ subsequence is claimed.

## 1. A finite spectral-shift primitive

For an angular cut $v=e^{i\theta}$ away from all bare eigenvalues and their antipodes, let $D_v=(M-vI)[i(M+vI)]^{-1}$ and $G=\tan(sA/2)$. These are Hermitian. Define, with $n_-$ the negative inertia,
\[
           \xi(v)=n_-(D_v+G)-n_-(D_v).
\]
Away from the finitely many relevant angles this is a real integer-valued *periodic* primitive of the point count $\Xi_U-\Xi_M$: it jumps up by native multiplicity at native phases and down by bare multiplicity at bare phases. Here is a justification covering seams, poles and multiplicities. On a pole-free open arc each bare diagonal entry is $\tan((\theta_j-\theta)/2)$, with strictly negative derivative. The derivative of $D_v+G$ is therefore negative definite; at any zero its negative inertia increases by the nullity. The exact Cayley factorization gives
\[
     (I-iG)(U-vI)=i(D_v+G)(M+vI)
\]
so the nullity there is exactly that of $U-vI$. The same argument for $G=0$ gives the bare contribution. At an antipode of a bare eigenvalue, $d$ diagonal entries jump together from negative infinity to positive infinity as $\theta$ increases. They contribute the *same* negative-inertia jump to both matrices; the remaining block of $D_v+G$ tends on either side to its finite compression there (use its Schur complement, since the inverse of the diverging block tends to zero). If this compression is invertible, there is no other jump. One may assume this generic condition first for every one of the finitely many poles, and no coincident crossings, by replacing $G$ with $G+tI$, $t\to0$; each nonempty compression is nonsingular outside a finite set of $t$. The finite spectra converge under this perturbation, and all inequalities below extend by continuity of $W_1$: on barriers at distance at least the fixed cutoff the added sandwiched operator norm is uniformly $o(1)$ as $t\to0$ for this finite $N$. Strict margins in the remainder bound permit this. Generic simplification is not an assumption on actual phase multiplicities. Values at isolated cut points are immaterial.

Transferring $\xi$ to the unfolded coordinate $x=N\theta/(2\pi)$, summation by parts around the circle gives, for any periodic 1-Lipschitz $f$,
\[
 \left|\int f\,d(\mu_U-\mu_M)\right|
  =\left|N^{-1}\int_0^N f'(x)\xi(x)\,dx\right|
  \le N^{-1}\int_0^N|\xi(x)|\,dx .                                                      \tag{2}
\]
Equivalently this upper bound follows from unit-mass circular transportation: transporting cumulative signed counts through adjacent length elements costs the integral of the absolute flow, and choosing its additive circulation can only reduce the cost. Thus it bounds actual $W_1$. The argument does not assert that every eigenvalue moves monotonically under coupling; opposite crossings may cancel in $\xi$.

## 2. Integrate inertia, do not remove entire bad teeth

The bare Cartan support is the grid with $T=5N/41$ teeth, spacing $D=N/T=41/5$ unfolded, including their common scalar. At the $j$-th tooth plus fractional cell offset $u$ let $0<|u|<1/2$ and denote by $\mathbb E_j$ the uniform average over teeth. For $|u|\ge d>0$, whenever $(as)^3T/(3d)<\rho<1$ and $as\le1/2$, the native Weyl rail estimate of TRACE-807 §1 gives
\[
 \mathbb E_j|\xi(j+u)|\le b(|u|),\quad
 b(u)=\frac{c}{9}\left[u^{-1}+\frac{B}{1-u}\right]^2,
 \quad c=\frac{s^2 a^2 N}{4(1-\rho)^2},\quad B=2(1+\log T),\quad a=1.151 .               \tag{3}
\]
Indeed put $J=\operatorname{sign}D_v$. By congruence, the perturbed inertia equals that of $J+|D_v|^{-1/2}G|D_v|^{-1/2}$. The cubic remainder after replacing $G$ by $sA/2$ has operator norm less than $\rho$ on this whole band by the cited true native bound. Discard from the sandwiched linear term the spectral subspace of singular values $\ge1-\rho$. Its complementary term plus the remainder has norm $<1$ and cannot change the inertia of $J$. Restoring a perturbation of rank $k$ changes *absolute inertia difference* by at most $k$. Consequently $|\xi|\le (s/2)^2\||D_v|^{-1/2}A|D_v|^{-1/2}\|_{HS}^2/(1-\rho)^2$. The ordinary HS and the factor $N$ are essential. TRACE-807 bounds its average by $a^2 N(W/T)^2$, $W/T<[u^{-1}+B/(1-u)]/3$. This proves (3). There is no assumption of independence or an operator perturbation uniformly small at every center.

In the exceptional symmetric strip $[-d,d]$ about a given tooth, counts for $U$ increase monotonically as the cut passes through it, and the total bare count increase there is exactly that tooth's multiplicity $d_j$. Hence throughout that strip
\[
          |\xi(j+u)|\le d_j+|\xi(j-d)|+|\xi(j+d)| .
\]
The gridwide average of $d_j$ is exactly $D$, including all exceptional shorter Cartan cycles. Combine (2)–(3) to obtain the entirely explicit finite bound
\[
 W_1\le 2d[D+2b(d)]+\frac{2c}{9}\left[
 d^{-1}-2+2B\log\frac{1-d}{d}+B^2\left(2-\frac1{1-d}\right)\right].                    \tag{4}
\]
The second term integrates $[u^{-1}+B/(1-u)]^2$ from $d$ to $1/2$; the two signs account for the numerator two. Endpoint $u=1/2$ may be a Cayley pole and is not included as an isolated datum. The centers $j\pm d$ are not such poles; cuts with eigenvalues exactly there can be taken from either side or by the generic limiting argument including exclusion of finitely many additional scalar shifts.

## 3. Actual endpoint guards and consequences

Take $\rho=.001$. For $n\le32$, $s^2N<6.72\cdot10^{-6}$ and $\log T<121$ as in TRACE-807; thus $B<244$, $c<2.24\cdot10^{-6}$. With $d=1/3000$, $b(d)<2.622$, $\log((1-d)/d)<9$, and the second term of (4) is at most $(2c/9)(3000+2\cdot244\cdot9+244^2)<.03333$. The first is $<.00897$; the sum is $<.043$. For $n\le31$, $s^2N<9.75\cdot10^{-11}$, $\log T<116$ give $B<234$, $c<3.24\cdot10^{-11}$. With $d=10^{-6}$ we have $b(d)<3.604$, $\log((1-d)/d)<14$. The first term is at most $.000030816$, and the second is $<(2c/9)(10^6+2\cdot234\cdot14+234^2)<.00000765$, giving $W_1<.000039$. At their respective largest dimensions $as<1/2$ and $(as)^3T/(3d)\ll.001$; smaller $n$ only improve these guards. All parameter statements are for the literal $s=N10^{-80}$.

The preceding true binary-return theorem established $d(A_U,A_M)\le2W_1$ by matching flat labels and transporting the two level-crossing spectra, with approximation at repeated bare labels. The bare bit for $n\ge5$ differs by $<.00034$ from a fair mask invariant under $H=41^5/5$. Therefore $p_N(H)\ge1/2-.00034-2W_1$, which gives the displayed lower bounds; these are for the full, actual joint probabilities. At $n=33$ the parameter $s^2N$ grows by $41^3$, and (4) no longer gives a small enough bound. TRACE-1600 obtains a different full transport bound $W_1<.355$ at this one dimension via a further true two-gauge comparison; merely inserting it into $d\le2W_1$ does not separate this lag from sine. Neither the finite separation nor the present inertia upper bound survives on an infinite fixed-$\tau$ subsequence by direct substitution: $s^2N=N^3\tau^2$ grows, and the cubic remainder eventually also violates its hypotheses. A uniform microscopic claim would need new control of the *actual* integrated signed inertia or an independently proved transport/active-threshold estimate, not the existing one-return trace, bounded matrix elements at logarithmic clocks, or a coupling shrinking with $N$.

**Dependencies.** Direct native input is TRACE-807 §1 with the exact native Cartan grid, and the bit/transport and reference bounds in the preceding literal-return theorem. TRACE-1600 is used only to delimit what is already known at $n=33$; no new external named theorem is imported.
