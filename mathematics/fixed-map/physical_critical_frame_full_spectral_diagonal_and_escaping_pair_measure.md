# Full spectral weights in the critical native Weyl frame: a 16/3 diagonal and an escaping probability

**Companion to `physical_positive_weyl_frame_full_pin_and_critical_bias.md` (892b74f2).** Use its actual finite positive frame, native $U_N$, $N=41^n$, $Q$ a power of 41, and $L=41^{\lfloor n/2\rfloor}$. This resolves the entire *diagonal spectral sector* of the critical measurement independently, and identifies the correction at every pair-angle scale, without assuming the full spectrum has any limiting local law. An off-diagonal signed term still prevents treating $16/3$ as the value of the full critical readout.

Let $E_i=|\psi_i\rangle\langle\psi_i|$ be rank-one normalized eigenprojections of $U_N$, $U\psi_i=e^{i\theta_i}\psi_i$. The following decomposition can use any eigenbasis; the literal spectrum is simple (FM008). For $s\in\Gamma=(\mathbb Z/N)^2$ let $q(s)$ denote additive order, and $\mathcal K_Q=\{s:q(s)\le Q\}$. Write $P_0(X)=\operatorname{tr}_N(X) I$, $\mathcal P_Q$ for normalized HS projection onto the span of $W_s$, $s\in\mathcal K_Q$, and $\mathcal A_B$ for the superoperator with Weyl multiplier $k_B(s)$ from the positive frame. Explicitly $\mathcal A_B$ is a convex combination of conjugations by $W_v$: the coefficients are $D_B(v)/N^2$. The positive form $\langle X,\mathcal A_B X\rangle_{2,N}$ is the squared normalized HS norm after the *box* average of conjugations; $D_B$ itself uses the two triangular autocorrelations. Formula (1) of the companion gives as an **operator identity**
\[
 \mathbb E_B \mathcal A_B=P_0+Q^{-2}(I_{\rm HS}-\mathcal P_Q).                 \tag{1}
\]
The projection $\mathcal P_Q$ is also unital completely positive: it is exactly the conjugation average of $W_t$ on the symplectic annihilator of $\mathcal K_Q$ by character orthogonality. This remains true above the commuting threshold.

Set $D_{ij}=\operatorname{Tr}(E_i\mathcal P_Q(E_j))$. It is a nonnegative symmetric bistochastic matrix; this follows from complete positivity, self-adjointness, unity, and trace preservation. If $Q=L$, maximal tower projections $P_\alpha$ have common rank $r=N/L^2$, and
\[
 D_{ij}=r^{-1}\sum_\alpha b_{i\alpha}b_{j\alpha},\qquad b_{i\alpha}=\langle\psi_i,P_\alpha\psi_i\rangle .          \tag{2}
\]
Indeed $\mathcal P_L(X)=r^{-1}\sum_\alpha\operatorname{Tr}(P_\alpha X)P_\alpha$. TRACE1121 gives $\max_{i,\alpha} b_{i\alpha}\le C/\log N$: for a unit $g\in P_\alpha$ and $H=\lfloor c\log N\rfloor$, the $H$ vectors $U^j g$ have Gram norm $\le1+2HCN^{-\gamma}\le2$ by block flatness; against an eigenstate this bounds $H|\langle g,\psi_i\rangle|^2$. Maximize over $g$. Thus for $Q=L$, $\max_{ij}D_{ij}\le C/(r\log N)$. More generally for $L\le Q<N/2$ each coset $t+\mathcal K_L$ contributes at most $C/(r\log N)$ in absolute value to each $D_{ij}$. Its summands are the cross products of $\langle\psi_i,W_tP_\alpha\psi_i\rangle$ and their counterparts for $j$, divided by $r$. Their squared sum for each eigenstate is bounded by $\sum_\alpha b_{i\alpha} b_{i,\alpha+\bar t}\le\max_\alpha b_{i\alpha}$ by Weyl transport of color blocks. Hence $\max_{ij}D_{ij}\le C(Q/L)^2/(r\log N)$, in particular $o(1)$ for $Q^2=o(N\log N)$. Only $Q\ge L$ is needed for this entrywise statement; (4) below also holds for $Q<L$.

Define unfolded differences $x_{ij}=N(\theta_i-\theta_j)/(2\pi)\pmod N$ with their natural period-$N$ circle. For the unmarked pair measure use $\rho_N=N^{-1}\sum_{ij}\delta_{x_{ij}}$, including its diagonal atom. The averaged measured pair measure uses weights $\beta_{ij}=N\operatorname{Tr}(E_i\mathbb E\mathcal A_B(E_j))$ in place of weight one. Thus
\[
 \beta_{ij}=1+\frac N{Q^2}(\delta_{ij}-D_{ij}),\qquad
 \overline\rho_{N,Q}-\rho_N=\frac N{Q^2}(\delta_0-\nu_{N,Q}),\qquad
 \nu_{N,Q}:=N^{-1}\sum_{ij}D_{ij}\,\delta_{x_{ij}}.                           \tag{3}
\]
The last measure is a **positive probability**, not merely a signed Fourier remainder. No uniform bound on the unweighted pair measure, which has total mass $N$, was used. At even $n$, $Q=L=\sqrt N$, the diagonal weights are $2+O(1/\log N)$ *for every eigenstate*, whereas every off-diagonal weight is $1+O(1/\log N)$ and never exceeds one. Consequently in the **actual** canonical readout $\mathbb E_B T_B$, the entire $i=j$ part is
\[
 N^{-2}\sum_m w_m\sum_i\beta_{ii}=\frac{16}{3}+O(1/\log N),
\]
independently of the full pin. At odd $n$ and $Q=L$ or $41L$, the respective diagonal constants are $(8/3)(1+41)$ or $(8/3)(1+1/41)$, with the same $O(1/\log N)$ accuracy. All diagonal contributions use the ordinary scalar origin; no time averaging over distant starts or phase change has been used.

## Positive correction leaves all moving submacroscopic windows

Its angular Fourier coefficients are, at every integer $h$,
\[
 \widehat\nu_{N,Q}(h)=\langle U^h,\mathcal P_Q U^h\rangle_{2,N}
 =\sum_{s\in\mathcal K_Q}|\operatorname{tr}_N(W_s^*U^h)|^2\ge0,
\]
up to the irrelevant global Fourier sign (the probability is symmetric). For $1\le |h|\le H=c\log N$,
\[
 0\le \widehat\nu_{N,Q}(h)\le C(1+Q^2/N)N^{-2\gamma}=:e_N.                    \tag{4}
\]
For $Q\le L$ bound by the nonnegative sum over $\mathcal K_L$. Otherwise decompose into its $(Q/L)^2$ cosets. Inequality (2) in the positive-frame proof bounds each coset by the mean of $|\langle W_t e_{\alpha k},U^h e_{\alpha k}\rangle|^2$ in a maximal block basis. Both vectors are in known maximal blocks before applying $U^h$ and the genuine $\max_{\alpha,\beta}\|P_\beta U^hP_\alpha\|\le CN^{-\gamma}$ applies. The constant absorbs the bounded parity factor $r$; negative powers follow adjunction/symmetry. No large-clock microlocal estimate is implicitly used here.

For completeness a self-contained interval argument gives uniformly on *every* arc $I$ in the period-$N$ unfolded circle
\[
 \left|\nu_{N,Q}(I)-|I|/N\right|\le C(H^{-1}+H e_N).                           \tag{5}
\]
Work on the unit-turn circle. The usual Fejér kernel $K_h(x)=h^{-1}|\sum_{k=0}^{h-1}e(kx)|^2$ has integral one, degree $h-1$, peak $h$ and is $\ge c h$ on $|x|\le 1/(4h)$ (elementary sine bounds). Its convolution with the probability differs from $1$ in sup norm by $\le2H e_N$ when $h\le H$. Cover any interval by arcs of radius $1/(4H)$ to obtain $\nu(J)\le C(|J|+1/H)(1+H e_N)$ in unit turns. Put $h=\lfloor H/2\rfloor$, $J(x)=K_h(x)^2/\int K_h^2$; this nonnegative degree-$\le H$ kernel has integral one and first absolute moment $O(1/H)$. Indeed $\int K_h^2\asymp h$ by its near-zero lower bound and $K_h\le C\min(h,1/(hx^2))$; thus $J\le C\min(h,h^{-3}|x|^{-4})$. Its convolution with the probability differs from $1$ by $\le2H e_N$ since each normalized Fourier coefficient is bounded by one. For each shift $t$ the symmetric difference of $I+t$ and $I$ fits into two arcs of length $O(|t|)$, so the previous local bound and the first moment give $|\nu(I)-(\nu*J)(I)|\le C(H^{-1}+e_N)$. These statements prove (5), including moving endpoints/point masses by one-sided limits.

In particular at the critical parities, $\nu_{N,Q}(I)=|I|/N+O(1/\log N)$ uniformly. The positive correction probability therefore disappears from **every** $o(N)$ moving window, while its rescaling $x/N$ tends to uniform measure on the unit circle. For even critical $Q^2=N$, the entire locally observed difference of pair measures is $\delta_0+o(1)$ in the sense of locally tested signed measures; even on growing submacroscopic windows, the error from this atom is uniformly small in total variation. This is stronger than one test with the squared tent and does not assert local convergence for $\rho_N$ itself.

**Open.** Formula (3) and (5) do not set the *absolute* critical readout to $16/3$. The phase factor in the off-diagonal physical term changes sign. A small relative entrywise error in its positive weights does not force that sum to vanish. At even critical rank the ordinary spectral diagonal is $8/3$ and the measured diagonal is $16/3+o(1)$; the difference is resolved, while the actual original off-diagonal canonical term remains to be evaluated.
