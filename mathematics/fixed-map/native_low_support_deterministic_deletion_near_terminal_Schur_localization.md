# Deterministic low-support deletion and near-terminal Schur reveal localization

**Registry:** BGS-TRACE-1378.

## Low-support deterministic deletion and terminal coordinate reveal {#sec:native-low-support-terminal-reveal}

The uniform polynomial entry cap gives an exact deletion of words confined to a small label set, and a separate localization of the independent-phase comparator at the terminal portion of its coordinate reveal. The latter is not an identification of the actual literal phase with independent phases.

Fix $m\in[aN,bN]$, let $r(\mathbf i)$ be the number of distinct labels visited by a rooted word, $W_{\mathbf i}=\prod_{\ell\bmod m}M'_{i_\ell i_{\ell+1}}$, and choose $0<\beta<\min(c_0/2,1/2)$, $R=\lfloor N^\beta\rfloor$, where $\max |M'_{ij}|^2\le CN^{-c_0}$.

::: theorem
[]{#thm:native-low-support-deterministic-deletion label="thm:native-low-support-deterministic-deletion"} For some fixed $c>0$, $$\sum_{\mathbf i:r(\mathbf i)\le R}|W_{\mathbf i}|
       \le e^{-c m\log N}$$ uniformly on the Heisenberg band. Deleting these words and all their cross terms changes the squared trace of the actual $U_N(t)^m$ by at most $O(N e^{-c m\log N})$, uniformly in real common $t$.
:::

::: proof
*Proof.* The number of rooted words visiting at most $R$ distinct labels is at most $\sum_{r\le R}\binom Nr r^m\le RN^RR^m$; each bare amplitude has modulus at most $(CN^{-c_0})^{m/2}$. The logarithm of the total is bounded by $$\log R+R\log N+m\log R+\tfrac m2(\log C-c_0\log N).$$ This is at most $-cm\log N$ since $\beta<c_0/2$ and $R=o(m)$. All actual kick factors have modulus one, and the full trace is at most $N$ in modulus. The squared-modulus difference is at most $2N$ times the discarded amplitude norm plus its square. ◻
:::

::: theorem
[]{#thm:native-terminal-reveal-localization label="thm:native-terminal-reveal-localization"} For independent uniform phases $D$ in the actual generator basis, write $$T_m(D)=\operatorname{Tr}(DM')^m=\sum_{|n|=m}c_n D^n .$$ For a uniformly chosen $k$-subset $S$ of the labels define $B_{N,k}(m)=
 \mathbb E_{S,D}|\operatorname{Tr}(D_S M'_{S,S})^m|^2$. For all $k\le N-\lceil N^{1-\beta/2}\rceil$, $$B_{N,k}(m)\le CN^2 e^{-c' N^{\beta/2}}+e^{-cm\log N}.$$ Hence in the positive coordinate-martingale decomposition of the independent-phase squared trace, all reveal steps except the last $O(N^{1-\beta/2})=o(N)$ have a combined contribution smaller than every fixed inverse power of $N$, uniformly at Heisenberg clocks. Equivalently this holds for the corresponding degree-$m$ Schur-energy increments. The terminal increments are not evaluated.
:::

::: proof
*Proof.* Each $c_n$ is the sum of the amplitudes of words with occupation vector $n$; thus the preceding absolute bound implies $\sum_{|\operatorname{supp}n|\le R}|c_n|^2\le e^{-cm\log N}$ after decreasing $c$. The principal-subset polynomial consists precisely of the monomials supported inside $S$. Fourier orthogonality of independent phases and exact subset counting give $$B_{N,k}(m)=\sum_{|n|=m}|c_n|^2
           \frac{(k)_{|\operatorname{supp}n|}}{(N)_{|\operatorname{supp}n|}},$$ where the ratio is zero when the support has more than $k$ labels. For $r>R$ that inclusion probability is at most $(k/N)^r\le\exp[-(N-k)R/N]\le e^{-c'N^{\beta/2}}$. Parseval and unitarity give $\sum_n|c_n|^2\le N^2$. Summing high and low support contributions proves the bound.

For the reveal statement, choose a uniform random order of coordinate phases independently of them. The conditional expectation of $T_m(D)$ given the first $k$ revealed phases equals the principal-compression trace polynomial: integration of each absent phase deletes exactly the monomials using it, whose exponents are nonnegative. This is an exact $L^2$ martingale starting at zero for $m\ge1$. Orthogonality of increments gives that the sum of their squared norms through step $k$ is $B_{N,k}(m)$, after order averaging. Extracting degree $m$ in the earlier logarithmic determinant reveal gives the same martingale up to its fixed $1/m$ factor, hence the identical positive degree-$m$ Schur energies after differentiation. The bound therefore localizes their sum to the terminal sublinear layer. No propagation of a stochastic entry bound or singular gap through the random Schur eliminations is asserted. ◻
:::

This identifies a necessary late-stage region for the phase-averaged comparator; it does not approximate the actual remaining Schur scatterers or evaluate the literal unmarked trace.
