# A fixed mesoscopic unitary gauge removes the first harmonic loss in the uncensored arithmetic plateau

**Stronger native shrinking-coupling theorem.** On every fixed odd prime tower $N=p^n$ with the unchanged native generator and cat, the full original squared-tent scalar of $U_N(t)=e^{iNtA_N}M_N$ has the explicit bare arithmetic limit (1) of the harmonic-transport theorem already under
$$ |t_N|N^{3/2}(\log N)^{1/4}\longrightarrow0.                \tag{1}$$
In particular on the genuine $41$-tower the physical **perturbed** value is $157511996/7245215$ asymptotically in this regime. At $|t_N|N^{3/2}(\log N)^{1/4}=O(1)$ the entire scalar is uniformly bounded. Relative to the successive $41$-tower uncensored pair/canonical windows this improves the earlier logarithmic denominator powers $7/4$ (TRACE2009), $1$ (TRACE2263) and $1/2$ (the preceding all-prime harmonic theorem) to $1/4$ in $u=N^2|t|=o(\sqrt N/(\log N)^{1/4})$. The old log-free chronological source already gave bounded local tests/weak information at this scale. Here ordinary *uncapped* mean unfolded spectral transport tends to zero and the *unbounded original band* transfers. The scope is varying coupling; no assertion concerns $n\to\infty$ at fixed $10^{-80}$.

There is also a prime-level result across **varying** prime $N$, with arithmetic indices $(N-(2/N))/r$ bounded by a fixed $d_0$ ($r$ the native order). Here the divisor count is $2$ rather than $n+1$, and the condition is only
$$ |t_N|N^{3/2}\sqrt{\log\log(3N)}\longrightarrow0.           \tag{2}$$
The entire scalar differs by $o(1)$ from the exact bare scalar and, on any fixed arithmetic index $d$, tends to $\sum_{k\ge1}w(k/d)$. This equals zero at maximal inert index, and is bounded strictly above $8/3$ at every integer $d\ge2$ (the two nearest positive multiples suffice). No prime distribution assumption is made and no existence of infinitely many primes of any particular fixed index is inferred. All constants in this part are uniform in those prime levels at fixed $d_0$.

## 1. First-order linearization of the true partial physical word, with an integrable remainder

Use normalized Schatten norms, $s=Nt$, $A_j=M^j A_NM^{-j}$ and $S_j=\sum_{q=0}^{j-1}A_q$. We work throughout with $r\asymp N$, with system constants allowed to depend on the fixed prime tower or the fixed index upper bound. Let $\alpha=|t|N^{3/2}$. The actual odd arithmetic estimates in `log_free_chronological_return_20261130.md` on any contiguous block $I$ of length $j\le r$, with $v=j/r$, are
$$ \|sS_I\|_2\le A\sqrt v,\quad \|(sS_I)^2\|_2,\ \|Y_I\|_2\le Z v,\qquad
 A\le C\alpha,\quad Z\le C\alpha^2\sqrt{n+1}.\tag{3}$$
Here $Y_I$ is the signed chronological quadratic correction, and for prime levels replace $\sqrt{n+1}$ by a uniform constant since $K(N)=1+1/N$ and the divisor count is $2$. Cyclic translates satisfy the same estimates by exact conjugation and periodicity $A_{j+r}=A_j$. In particular $\|S_I\|_2\le C\sqrt j$ and $\|S_I\|_4\le C(n+1)^{1/4}\sqrt j$; in the prime-level statement omit the $n$ factor. These follow from (3) and its explicit input constants independently of $s$, including at $s=0$.

Write $P_j=U^jM^{-j}$ and $W_j=e^{isS_j}e^{Y_j}$, both unitary. The absolute dyadic proof of the same chronological estimate, *before* taking real traces, bounds
$$\|P_j-W_j\|_1\le C[(A\sqrt v)(Zv)+(Zv)^2],\quad
  \|W_j-I-isS_j\|_2\le(3/2)Zv.$$
Indeed the first inequality sums $\|W_LW_R-W_I\|_1$ over the binary tree, with all exterior factors unitary; the source's bound even includes its extra comparison from $W_{\rm root}$ to the quadratic polynomial. The second follows from real-time exponential remainders. Using $\|P_j-W_j\|_{op}\le2$ and $\|B\|_2^2\le\|B\|_{op}\|B\|_1$ therefore gives
$$ \|P_j-I-isS_j\|_2^2\le C[AZ v^{3/2}+Z^2v^2].          \tag{4}$$
The chronological error has a power of $v$ *strictly greater than one*: it will not pay the leading harmonic sum. Estimate (4) is not an operator-norm expansion and does not assume $|s|j\ll1$.

## 2. A single conjugation, not a different model for each relative power

Let $K=\max(1,\lfloor r/(\log(2N))^2\rfloor)$, $L=r/K\asymp (\log N)^2$, eventually. Form the partial rectangle average $A_{\rm lo}=K^{-1}\sum_{m=0}^{K-1}A_m$, and the Hermitian partial primitive
$$ G=\sum_{m=0}^{K-1}(1-(m+1)/K) A_m=K^{-1}\sum_{v=1}^{K-1}S_v. $$
Thus $G-MGM^{-1}=A_N-A_{\rm lo}$, with this sign. Use **one fixed unitary** $e^{-isG}$ at the given level, for all clocks, defining $U^\sharp=e^{-isG}Ue^{isG}$ with exactly the same spectrum as $U$. This gate is where an uncapped argument differs from choosing unrelated power-by-power comparisons.

Put $G_j=M^j G M^{-j}$, $S_{j,\rm lo}=\sum_{q<j} M^q A_{\rm lo}M^{-q}$ (here $0\le q<j$), $D_j=G-G_j=S_j-S_{j,\rm lo}$. Averaging translated blocks and also using the single-block $K$ bound gives
$$ \|S_{j,\rm lo}\|_2\le C\min(\sqrt j,j/\sqrt K),\qquad
 \|G\|_4\le C(n+1)^{1/4}\sqrt K,\quad
 \|D_j\|_4\le C(n+1)^{1/4}\sqrt j.                     \tag{5}$$
For the last inequality write $S_{j,\rm lo}$ as a convex average of cyclic translates of $S_j$ and use (3); once again on prime levels omit the logarithmic factor in the two Schatten-four bounds.

There is a useful exact all-$s$ endpoint estimate for arbitrary Hermitian $G,G_j$. With $D=G-G_j$, integrating the derivative of $e^{-iuG}e^{iuG_j}$ gives
$$ \|e^{-isG}(I+isD)e^{isG_j}-I\|_2
 \le (s^2/2)(\|GD\|_2+\|DG_j\|_2)\le s^2\|G\|_4\|D\|_4. \tag{6}$$
Indeed, after adding $is e^{-isG}D e^{isG_j}$, the integral is of the difference of $e^{-iuG}D e^{iuG_j}$ at $u$ and at $s$; differentiate this term once more and use unitarity, also for negative $s$. This is a relative endpoint bound: expanding the two large exponential endpoints separately would erroneously pay a nonvanishing error at every small $j$.

The exact relative unitary is $(U^\sharp)^jM^{-j}=e^{-isG}P_j e^{isG_j}$. Insert $I+is S_j$, then $S_j=D_j+S_{j,\rm lo}$. From (4)–(6) we obtain, uniformly at all $j\le r$,
$$ \boxed{\ 
 \|(U^\sharp)^j-M^j\|_2^2\le C\{A_0^2\min(v,Lv^2)
       +A_0Z_0 v^{3/2}+Z_0^2v^2+(Z_0^2/L)v\},\quad v=j/r .\ } \tag{7}$$
Here $A_0=C\alpha$, $Z_0=C\alpha^2\sqrt{n+1}$ (or $C\alpha^2$ at prime levels); increasing fixed constants absorbs the comparison between $r$ and $N$. The new linear error comes only with $Z_0^2/L$, not $A_0^2$. No Taylor approximation of $U^\sharp$ at a Heisenberg power was made.

## 3. Price of the remaining clocks and direct evaluation

Use the single overlap coupling of the eigenbases of $U^\sharp,M$, not of differently conjugated powers. In the proof of (5) of the preceding harmonic-transport theorem substitute the increasing right side of (7) for its power discrepancy. For $1\le y\le c N$, the normalized Fejér filter gives a tail bound at $Nx\ge y$ by $C$ times the same expression with $v$ replaced by $1/y$ (constant-factor changes in $v$ are harmless). Near $y=0$ use the square root of the bound at $v=1$ for the capped mean; for $y\ge cN$ use monotonicity at $cN$ as before. In particular
$$ \int_1^{N/2}\min(1/y,L/y^2)\,dy\le 1+\log L, $$
whereas the $1/y^{3/2}$ and $1/y^2$ costs remain bounded. We find a single actual spectral permutation satisfying
$$ e\le C\{A_0+\sqrt{A_0 Z_0}+Z_0+
          A_0^2(1+\log L)+A_0 Z_0+Z_0^2+(Z_0^2/L)\log(2N)\}.\tag{8}$$
No estimate here integrates a tail belonging to a different coupling. For fixed $p$, (1) says $A_0\to0$, $Z_0\to0$. Also $A_0^2\log L=O(\alpha^2\log\log(3N))\to0$ and $\log N/L$ is bounded. On varying prime levels with bounded index, (2) gives the same conclusions. At the bounded fixed-tower endpoint (8) gives $e=O(1)$.

For the fixed towers use the preceding sharp arithmetic-source canonical transport, including boundedness at bounded mean displacement and direct convergent depth sum. For varying prime levels the bare sites have uniform bin cap: $r$-grid multiplicities are bounded by $d_0+2$. To see this without invoking a local limit, up to rotation the maximal split torus generator has its regular $p-1$ grid with one extra fixed zero-position level (permutation by a primitive unit); the maximal inert torus generator has the $p+1$ grid with one missing site by fixed-label trace Parseval. Passing to the power of index $d$ identifies at most $d$ sites; the ratio $r/N\le 1+1/N$ bounds the number of grid sites per unit bin. Equivalently a split multiplicative dilator of order $r$ has $(p-1)/r=d$ position cycles and one fixed position, giving the same estimate directly. Thus there is a uniform (system-dependent) cap for unit bins, sufficient for canonical stability by TRACE1984 or the preceding endpoint proof. In the inert case the full norm-one torus is cyclic over the prime field and acts by genuine zero-character Weyl implementations up to phase; its cyclic generator can be chosen and powered so its $d$-th power has the same arithmetic order class as the native map, or simply use the appropriate unit multiple of that $d$-th power, which has the identical occupancy bound. Finally the exact prime fixed-label trace is $p^2$ at multiples of $r$ and one otherwise (here $p=N$), so its full bare band tends to $\sum_{k\ge1} w(k/d)$ on each fixed-index subsequence. This establishes the direct evaluations (1)–(2) and their precise scope.
