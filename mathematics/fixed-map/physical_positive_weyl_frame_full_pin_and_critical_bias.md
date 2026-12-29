# Positive near-Planck Weyl capture of the whole pinned trace and the actual critical 8/3 excess

**Literal scope.** Let $p=41,N=p^n$, $U=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, with the original zero-character convention. No kick or boundary or time origin is randomized. Only the coordinates of a *reading mask on the existing exact Weyl expansion* may be selected at random. The extrapolated value of the **unmasked** $V_N$ remains unknown. The positive, absolutely calibrated critical **excess** and the one-sided sparse capture below are separate assertions. TRACE2027 already approximates the full scalar via a different profinite primitive-carrier construction; no first general sparse-to-full priority claim.

## Exact finite readout

Write $\Gamma=(\mathbb Z/N)^2$ and let $W_s$ be the physical Weyl basis, orthonormal in $\operatorname{tr}_N=\operatorname{Tr}/N$. Put $u_s(m)=\operatorname{tr}_N(W_s^*U^m)$, $c_v(m)=\operatorname{tr}_N(W_v^*U^mW_vU^{-m})$. Unitarity gives $\sum_s|u_s(m)|^2=1$. Expanding both powers gives $c_v(m)=\sum_s|u_s(m)|^2 e_N(\pm[v,s])$; the immaterial sign reverses Fourier labels and every kernel below is even. For any bounded nonnegative clock weights $w_m$, supported on a finite set $I$, put $E_s=\sum_{m\in I}w_m|u_s(m)|^2$. The full physical scalar is $E_0=N^{-2}\sum_m w_m|\operatorname{Tr}U^m|^2$. For the canonical choice $w_m=(4-16|m/N-3/2|)_+^2$ this is $V_N$. In particular $\sum_sE_s=\sum_m w_m$ exactly.

Take $Q=p^j$, $1\le Q<N/2$. Let $J_Q(a)=Q^{-2}(Q-|a|)_+$ on centered residues, the autocorrelation of the uniform mass on $0,\ldots,Q-1$, and $F_Q(k)=|Q^{-1}\sum_{b=0}^{Q-1}e_N(bk)|^2$. For any $B\in SL_2(\mathbb Z/N)$ set $D_B(v)=N^2 J_Q((B^{-1}v)_1)J_Q((B^{-1}v)_2)$. This nonnegative mask has mean one and at most $(2Q-1)^2$ nonzero tags, versus $N^2$ for the original sum. Define the actual weighted clock readout
\[
 T_B=N^{-2}\sum_m w_m\sum_vD_B(v)c_v(m).
\]
By character orthogonality the symplectic Fourier multiplier $k_B(s)$ of $D_B$ is the product $F_Q((B^{-1}s)_1)F_Q((B^{-1}s)_2)$ (the dual symplectic coordinate swap/sign has no effect on the product). In particular $T_B=\sum_s k_B(s)E_s\ge E_0$ **for every orientation and every underlying spectrum**, with no absolute-value loss on the unknown full pin.

Let $q=\operatorname{ord}(s)$ denote additive order. For $s\ne0$ and $B$ uniform over the finite group, $B^{-1}s$ at order $q$ is uniform over $(N/q)(u_1,u_2)$ with $(u_1,u_2)\bmod q$ primitive, meaning not both divisible by $p$. Indeed a primitive vector extends to a determinant-one basis by Bezout over the local ring; determinant-one matrices modulo $q$ lift (lift a primitive column, and correct the second column to exact determinant one). If $1<q\le Q$ at least one unit coordinate has a complete geometric sum zero. If $q>Q$, both $q$ and $q/p$ are at least $Q$. On each unconditioned square of side $d=q$ or $q/p$, the product multiplier sums to $(d/Q)^2$ by finite orthogonality. Subtract the imprimitive square and divide by $q^2-(q/p)^2$. Thus
\[
 \mathbb E_B k_B(s)=\begin{cases}1&s=0,\\0&1<q\le Q,\\ Q^{-2}&q>Q.\end{cases}
 \qquad \mathbb E_B(T_B-E_0)=Q^{-2}\sum_{q(s)>Q}E_s.               \tag{1}
\]
No equidistribution of native eigenangles or traces is used here.

Consequently for any clock interval of length $O(N)$, $Q^2\gg N$ gives additive $o(1)$ recovery of the complete true scalar, with error **nonnegative** and expectation at most $C N/Q^2$. The same random orientation controls all clock submasks and all bounded real/complex clock coefficients on that fixed interval, by bounding their absolute error by the positive excess for unit weights. In particular a mask of cardinality $O(N^{1+\epsilon})$ suffices for arbitrary fixed $\epsilon>0$ (choose $Q$ to the next $p$-power). One may take a single Haar element of $SL_2(\mathbb Z_p)$, reduced at each level: finite reductions are uniform, and $\sum_n N/Q_n^2<\infty$ makes the unweighted total excess tend to zero almost surely by nonnegative summability. E.g. $Q_n^2\asymp N n^{1+\epsilon}$ uses $O(N(\log N)^{1+\epsilon})$ true Weyl tags. This is a positively error-certified readout, **not an evaluation** of its leading term. A positive-frame finite search can minimize $T_B$ without knowing $E_0$; no efficiency guarantee for evaluating the Weyl returns is implicit.

## Actual critical correction, not just a generic upper budget

Let $L=p^{\lfloor n/2\rfloor}$ and $\mathcal K_L=(N/L)\Gamma$, the genuine commuting maximal tower-color Weyl algebra with $L^2$ characters $P_\alpha$ of common rank $r=N/L^2\in\{1,p\}$ (TRACE1064 §1). TRACE1121, *Uniform maximal-isotropic block flatness through logarithmic clocks*, gives fixed $c,C,\gamma>0$ and $H=\lfloor c\log N\rfloor$ with $\max_\alpha\|P_\alpha U^hP_\alpha\|\le CN^{-\gamma}$ for $1\le h\le H$. This is a fact about the literal operator on this same infinite tower.

For **every moving coset** $t+\mathcal K_L$, the normalized HS projection onto $W_t\operatorname{span}\{P_\alpha\}$ gives exactly
\[
 \sum_{s\in t+\mathcal K_L}|u_s(m)|^2
   =\frac1{Nr}\sum_\alpha |\operatorname{Tr}(P_\alpha W_t^*U^m)|^2
   \le \frac1N\sum_{\alpha,i}|\langle W_t e_{\alpha i},U^m e_{\alpha i}\rangle|^2,      \tag{2}
\]
where $e_{\alpha i}$ is any block-orthonormal basis. The inequality is ordinary $r$-term Cauchy. On every translated clock interval of $H$ integers, the Gram matrix of $U^m e_{\alpha i}$ has unit diagonal and off-diagonal entries bounded by $CN^{-\gamma}$, hence operator norm $\le1+2H CN^{-\gamma}\le2$. Bessel, also for the possibly different unit output $W_te_{\alpha i}$, then yields on every interval of $D\ge1$ consecutive clocks
\[
  \sum_{m\in I}\sum_{s\in t+\mathcal K_L}|u_s(m)|^2\le2(D/H+1).        \tag{3}
\]
In particular the total (unnormalized) $E_s$ with $q(s)\le Q$ is at most $C\|w\|_\infty(1+Q^2/L^2)(D/H+1)$: the subgroup is contained in $\mathcal K_L$ when $Q\le L$ and otherwise is precisely a union of $Q^2/L^2$ cosets. This includes the possibly large identity trace; no independent phases, local crowding or near-commutant assumption is inserted. For canonical $D\asymp N$ it follows that, uniformly for $Q^2=o(N\log N)$,
\[
  \frac{Q^2}{N}\,\mathbb E_B(T_B-V_N)
    = \frac1N\sum_m w_m + O\!\left(\frac{1+Q^2/N}{\log N}\right)
    = \frac83+o(1).                                                \tag{4}
\]
Specifically when $n$ is even and $Q^2=N$ the measured **excess** tends to $8/3$. With $Q=L$ at odd $n$ it tends to $41\cdot8/3$, and with $Q=41L$ it tends to $(8/3)/41$. The equation is first-moment in mask orientation; no typical critical orientation is asserted. For $N\ll Q^2\ll N\log N$, even the leading small one-sided error is $(8/3+o(1))N/Q^2$ in mean. Securing the full conjectured $V_N\to 8/3$ would require evaluating, not merely upper reading, one sparse positive frame or deriving another independent bound on its value. (1)–(4) do not supply this.
