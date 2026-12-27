# The entire pre-Heisenberg sparse deletion, typical denser-sphere dephasing and a forced signed complement

**Companion to BGS-TRACE-1862.** Full pre-Heisenberg sparse deletion including logarithmic transition, denser true carry sphere relative dephasing and surviving signed complement bounds. Not total dense cancellation.

Continue the genuine ordinary one-body notation of `native_critical_sparse_carry_signed_entropy.md`, SHA `3553731b6e18c8414f2607fad6d768b6fdb465a97e29ba0583d096492421f695`: $C_m(a)=\sum_x\beta(x+a)\overline{\beta(x)}$, $W_m(a)=\sum_x|\beta(x+a)\beta(x)|$, $V_{m,k}=\{a\in G_m:\sigma(a)=k\}$, $k_m=\lfloor\gamma m/\log(2N)\rfloor$, $0<\gamma\le1/1000$, and $\mathcal V_m=\bigcup_{1\le k\le k_m}V_{m,k}$. The first two results below are different: one bounds an *absolute sum after the inner signed summation* throughout the literal prefix; the other bounds a *ratio*, even on much denser spheres, but is not an absolute deletion there.

## 1. No untreated logarithmic transition: the full unnormalized prefix

Uniformly on the fixed positive-coupling tower,
\[
 \sum_{1\le m\le2N}\sum_{a\in\mathcal V_m}|C_m(a)|=O_\gamma(N^{-1/\gamma}).             \tag{1}
\]
In particular the bound holds on the entire strict weak prefix with any additional weight of modulus at most one, including $1/m$. Simultaneously, for every fixed $0<D\le2$,
\[
 \frac{\log N}{N\log\log N}\log\left[\sum_{1\le m<DN}\frac1m\sum_{a\in\mathcal V_m} W_m(a)\right]\longrightarrow\gamma D,          \tag{2}
\]
including if $5\nmid m$ is imposed. These statements require no time- or phase-randomization. In the actual $D=1/4$ case the same original pairs with termwise mass $\exp[(\gamma/4+o(1))N\log\log N/\log N]$ therefore contribute $O(N^{-1/\gamma})$ even taking the absolute of every inner complex sum over $x$. For any prescribed polynomial saving one may fix a sufficiently small positive $\gamma$; for $\gamma=1/1000$ the displayed power is already $1000$. This is an asymptotic fixed-pin bound, not an estimate of its starting dimension.

Indeed if $k_m\ge1$ then $m\ge\log(2N)/\gamma\ge1000\log(2N)$. On **all** such $m\le2N$, the exact ordinary full-character aperture argument from the preceding proof bounds each signed coefficient, after cutting only the true kick jump tail, by
\[
 N^2(8R)^{8q}8^{-.8m}(1+\delta)^m +N^2m\delta(1+\delta)^m,
 \quad q\le k_m,\ R=2(\lceil240\tau N+1000\log(2N)\rceil+4),\quad
 \delta\le e^{-12\tau N}(2N)^{-100}.                                                  \tag{3}
\]
The proof of its clean length $\ge.8m$ uses only $k_m\le m/[1000\log(2N)]$: delete short zero runs, trim a fixed logarithmic window at every remaining end, handle wrap exactly and use the exact finite $1/8$ nonscalar compression. Its no-alias inequality holds eventually for this common $R$. In (3), $N^2\le e^{.002m}$, $q\log(8R)\le.002m$ for large $N$, and $(1+\delta)^{2N}$ is bounded. The count from the preceding binary paper has the **uniform** bound $|\mathcal V_m|\le e^{\epsilon_N m}$ with $\epsilon_N\to0$: put $x=k_m/m\le\gamma/\log(2N)$, and use $\log \sum_{k=1}^{k_m}\binom mk80^k\le m x\log(80e/x)+\log(1+k_m)$, with $\log(1+k_m)/m\le k_m/m$. After counting, the first term of (3) is $O(e^{-1.5m})$ because $.8\log8>1.66$. Its sum starting at $\log(2N)/\gamma$ is $O(N^{-1/\gamma})$. For the second term sum the **one** uniform upper $e^{2\epsilon_N N}$ on the number of selected directions times the fixed polynomial number of clocks and factors; since $\tau>0$ is fixed, the result is $O(e^{-6\tau N})$ eventually. It is important not to charge the large-time tail against a fictitious $N$-independent kick cutoff at arbitrarily late clocks. No early $m$ is left over, since its selected set is empty.

For (2), a fixed fractional band ending at $D$ gives the lower by the preceding result. Uniformly $k_m\le\gamma m/\log(2N)$, each $\sigma=k$ sphere has $W$-sum at most $C\binom mk80^k$ by uniform $C_m(0)$. For the upper, $x\log(80e/x)$ is increasing here; its largest possible value is $(\gamma/\log(2N))[\log\log N+O_\gamma(1)]$. The cumulative harmonic weight grows only $O(\log N)$ and counting spheres contributes at most $O(\log N)$ to the logarithm. This gives exactly the same limsup $\gamma D$. The argument even allows the reflected union $\mathcal V_m\cup(-\mathcal V_m)$ in (1),(2), since $C_m(-a)=\overline{C_m(a)}$, $W_m(-a)=W_m(a)$. It need not assume symmetry of digits at half-grid ties.

## 2. A square-root entropy loss on typical more widely supported directions

Fix a true band $a_0N\le m\le a_1N$, $0<a_0<a_1<\infty$, and $1\le k\le m/2$. Let $V=V_{m,k}$, $H=k\log(m/k)$. In the preceding paper $|V|\ge\binom mk\ge e^H$ and $W_m(a)\ge c e^{-Ck}$ for every $a\in V$. The exact ordinary all-Bloch Fourier identity, finite Parseval and unitarity at **all** invariant fibres give
\[
 \sum_{a\in G_m}|C_m(a)|^2=\operatorname{mean}_{\chi\in\widehat G_m}|p_{m,\chi}|^4
                    \le N^2\operatorname{mean}_{\chi}|p_{m,\chi}|^2=N^2 C_m(0)\le C N^2 .   \tag{4}
\]
Consequently
\[
 \frac{\sum_{a\in V}|C_m(a)|}{\sum_{a\in V}W_m(a)}\le\min\{1,CN\exp(Ck-H/2)\}.       \tag{5}
\]
For every $0<\eta<1/2$ the fraction of directions in the entire $V$ for which
\[
       |C_m(a)|/W_m(a)\ge\exp[-(1/2-\eta)H]
\]
is at most $\min\{1,C N^2\exp(2Ck-2\eta H)\}$. This follows directly by summing squared coefficients over exceptions and using their individual lower modulus bound, then dividing by $|V|\ge e^H$. In particular at $m/\log N\ll k\ll m$ the *relative* after-sign/termwise mass is at most $\exp[-(1/2-o(1))k\log(m/k)]$, and almost every direction has a matching first-phase deficit with any strict slack below $1/2$. This includes spheres for which no clean-block assertion was used. The result is a genuine statement about the original relative phase under the positive weights $|\beta(x+a)\beta(x)|/W_m(a)$: if its first circular moment is at most $\delta$, any arc of half-width $0<u<\pi$ carries at most $(1+\delta)/(1+\cos u)$ of that probability, from the real part aligned to the arc centre. It does not show uniformity of all phase harmonics, sharpness of the square-root exponent, or $o(1)$ **total** signed mass on the dense sphere. The all-twist $L^2$ method itself is classical and already used in `physical_uniform_signed_winding_entropy_20261204.md`; (5) couples it to an entire true carry sphere with the actual termwise entropy.

## 3. What the surviving signed complement must carry

Let $R_m$ include $\{0\}$, the reflected sparse union for $m\le2N$ (empty beyond), and the fixed-$B$ primary/polynomial union of `native_sparse_lag_arithmetic_conditioning.md` (final SHA-256 `46547b754dfcce2a042b9bba16abd26f8d9f58814dd99a0698cd8e2eda6496a7`). Here 'include' denotes exactly this union; one may additionally include a reflected mixed-conductor/carry family *only if* its prior verified total $\sum_{a}W_m(a)$ is at most $C_A(2+m)^{-A}$ uniformly all clocks for some $A>1$. Arbitrary other extra deletions are not permitted. Put $D_m^{\rm surv}=\sum_{a\notin R_m}C_m(a)\in\mathbb R$. By (1), the primary bound and $C_m(0)=1+O(e^{-cm})$,
\[
           \sum_{m\ge1}\big||p_{m,1}|^2-1-D_m^{\rm surv}\big|=O(1).                 \tag{6}
\]
This is unconditional for the specified union and exact normalization; beyond $2N$ no uncontrolled high-time sparse signed sum is discarded. For the genuine Abel energy therefore
\[
 \sum_{m\ge1}e^{-\theta m/N}D_m^{\rm surv}/m
    \ge -N\log(1-e^{-\theta})+\log(1-e^{-\theta/N})-O(1),\qquad\theta>0\ \text{fixed},  \tag{7}
\]
by the universal regular-clock floor (TRACE1847, known lower). This is an extensive **signed positive lower bound** on the remaining original directions, not an upper for their unnormalized termwise mass.

A finite-frequency consequence needs only the positive Fejér kernel. For fixed $0<\omega<1$, $M=\lceil(1+\omega)N\rceil$, $F_M(0)=M$, $F_M\ge0$, summing over ordered eigenangles gives $N^2+2\sum_{1\le m<M}(1-m/M)|p_{m,1}|^2\ge NM$. Thus (6) implies
\[
 \sum_{1\le m<M}(1-m/M)D_m^{\rm surv}\ge (NM-N^2-M+1)/2-O(1).                       \tag{8}
\]
In particular the actual remainder cannot be killed at all times even at signed level. If a positive $b$ is chosen small enough that the true TRACE113 short-time bound $|p_m|\le C\rho^m$ gives $\sum_{m\le b\log N}|p_m|^2=o(N^2)$, one may also omit those clocks from (8) at cost $o(N^2)$ by (6). Some $b\log N<m<(1+\omega)N+1$ consequently has $D_m^{\rm surv}\ge(\omega/(1+\omega)-o(1))N$, using the nonnegative weights of total at most $(M-1)/2$. The support can extend beyond $N$; Fejér positivity here does **not** give a lower of that scale on $m<N/4$, let alone solve the desired sub-Heisenberg upper or Sine law. A finite regular clock has all its nonzero prefix traces there equal to zero. No conclusion in (4)–(8) is obtained by assuming a rate for a bare-frequency Poisson cutoff on a structurally conjugated phase.
