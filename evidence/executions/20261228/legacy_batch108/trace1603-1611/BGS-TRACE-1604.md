# A polylogarithmic Weyl Lie frame from bounded sums of logarithmic cat clocks

**Registry:** BGS-TRACE-1604.


**Status.** The full two-copy collective Lie complement of the literal $N=41^n$ arithmetic admits an explicit frame of $O((\log N)^9)$ distinct Weyl generators, formed using only bounded sums of real lifts of cat powers at dates $|j|\le\log_\lambda N+O(1)$. Its normalized coercivity is $\gg(\log N)^{-19}$. Unlike the longer one-orbit panel its lower bound is not constant, but a power of a logarithm suffices for many candidate bridge mechanisms. These are **additive Lie observations**; no claim equating them with true physical or chronological holonomy observations is made. The actual high-sector gap remains open.

## 1. Frame, target and hyperbolic detector

Put $V=(\mathbb Z/N)^2$, with the usual nondegenerate integer symplectic pairing $[v,a]$. Let $T_v$ be the exact finite Weyl matrices in the symmetric modular-half convention (available for odd $N$), so $T_v^*=T_{-v}$, $T_v^2=T_{2v}$ and $T_v T_a T_v^*=e(\pm[v,a]/N)T_a$. Different standard Weyl phases do not affect Lie defect norms; the symmetric convention fixes signs when computing the neutral block. Use normalized Hilbert--Schmidt norm in $\operatorname{End}((\mathbb C^N)^{\otimes2})$. Define
$$J_v=T_v\otimes I+I\otimes T_v,\qquad \mathcal L_v X=[J_v,X].$$
The universal invariant space is spanned by $I\otimes I$ and the place swap. This follows either from the given collective-invariant theory or directly from the proof below for this degree.

Let $A=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$ be the cat label matrix, $\lambda=3+2\sqrt2$, and define a finite symmetric set of directions
$$F=\{\pm A^j e_i: -L\le j\le L,\ i=1,2\}\bmod N,\quad L=\lceil\log_\lambda N\rceil+C_0,$$
where $C_0$ is an absolute sufficiently large integer. Retain each residue once. For a fixed sufficiently large integer $B_0$ define $S$ to consist of all sums $\sum_{j=1}^9 c_j v_j\bmod N$ with $v_j\in F$, $0\le c_j<B_0$; omit zero and repetitions. In particular $F,2F\subset S$. Then $|S|\le C(\log N)^9$, and every listed residue has a specified integer lift of size at most $C N$: $B_0,C_0$ are fixed and the largest real matrix norm is $O(\lambda^L)$. No long single orbit of length $N^{1/2+\epsilon}$ is required.

There is an absolute $\gamma>0$ such that every nontrivial character $\eta$ of $V$ has some $v\in F$ with $\|\eta(v)\|_{\mathbb R/\mathbb Z}\ge\gamma$. Here additive characters are written by their phase modulo one. If all observations were smaller, the standard centered representatives of $x_j=(A^T)^j\eta/N\bmod1$ would remain in the cube of width $2\gamma$ at every $|j|\le L$ (represent $\eta$ by an ordinary integral dual frequency). Choose $(\|A^T\|_\infty+1)\gamma<1$. Then each $x_{j+1}=A^T x_j$ lifts exactly, with no possible integer jump. Control of the expanding component by $x_L$, and the contracting one by $x_{-L}$, forces $\|x_0\|_\infty\le C\gamma\lambda^{-L}<1/N$. This is impossible for a nonzero character. By symplectic nondegeneracy the detector applies equally to $\eta(v)=[v,a]/N$ for every $a\ne0$.

## 2. Simultaneous avoidance of three resonances

For arbitrary $a,b,v\in V\setminus\{0\}$ one can select $w\in S$ such that
$$ \min_{t\in\{a,b,v\}}\|[w,t]/N\|_{\mathbb R/\mathbb Z}\ge1/40. \tag{1}$$
For each of those three $t$ and each $h=1,2,3$, choose a detector $v_{t,h}\in F$ for the nonzero character $h[\cdot,t]/N$. These are nonzero since $N$ is a power of $41>3$. Sample $w=\sum_{t,h} c_{t,h}v_{t,h}$ with the nine coefficients independent uniform on $\{0,\ldots,B_0-1\}$ (keep three slots even if some $t$ are equal). For any one of the nine prescribed characters the corresponding factor alone implies
$$ |\mathbb E e(h[w,t]/N)|\le (B_0\sin\pi\gamma)^{-1}\le1/50,$$
by finite geometric summation. Other coefficient averages have modulus at most one. For the degree-three Fejer kernel $K_4(x)=\tfrac14|1+e(x)+e(2x)+e(3x)|^2$, its nonconstant Fourier coefficient absolute sum is three, so $\mathbb E K_4([w,t]/N)\le1+3/50$. On $\|x\|\le1/40$ the four vectors have angular deviation from their common mid-arc direction at most $3\pi/40<\pi/10$, hence $K_4(x)\ge4\cos^2(\pi/10)>3.6$. The chance of hitting any one forbidden strip is below $(1+3/50)/3.6<1/3$. A union bound gives a valid nonzero $w$. Only the proof of deterministic existence uses this finite auxiliary random sampler; no physical randomness is introduced.

## 3. Every nonzero total label: Newton identity

The ordinary total-label blocks $\mathcal K_d$ are spanned by $T_a\otimes T_{d-a}$. The maps $\mathcal L_v$ send $\mathcal K_d$ into $\mathcal K_{d+v}$, so for each fixed $v$ different total sectors incur orthogonal squared costs. The elementary Newton identity
$$ 2T_v\otimes T_v=J_v^2-J_{2v} $$
gives
$$ \|[T_v\otimes T_v,X]\|_2\le 2\|\mathcal L_vX\|_2+\tfrac12\|\mathcal L_{2v}X\|_2 . \tag{2}$$
For $X\in\mathcal K_d$ the left hand side equals $|1-e([v,d]/N)|\|X\|_2$. When $d\ne0$, one of the $v\in F$ detects $d$ and $2v\in S$, giving $\sum_{w\in S}\|\mathcal L_wX\|_2^2\ge c\|X\|_2^2$. No separation between individual physical eigenangles is involved.

## 4. Neutral sector: weighted nearest-neighbor energy with a resonance bypass

Write $X=\sum_{a\in V} f(a) T_a\otimes T_a^*$ in total zero. The two invariant directions correspond to $f=\mathbf1_{a=0}$ and constant $f$ (swap is $N^{-1}\sum T_a\otimes T_a^*$). Thus $f(0)=0$ and $\sum_{a\ne0}f(a)=0$ on their orthogonal complement. In the symmetric modular-half Weyl convention the exact Weyl commutator coefficients along $v$ have opposite sign for $a$ and $-a$, and are unchanged by adding $v$. Collecting the output coefficient at $T_{a+v}\otimes T_{-a}$ therefore gives the exact identity
$$ \|\mathcal L_v X\|_2^2=4\sum_{a\in V}\sin^2(\pi[v,a]/N)\,|f(a+v)-f(a)|^2 . \tag{3}$$
Indeed the modulus of the antisymmetric product phase is $|1-e([v,a]/N)|$. Both orientations have the same midpoint-phase convention before the two terms cancel; rephasing the original Weyls does not change $T_a\otimes T_a^*$. Edges incident on zero carry zero weight, exactly as necessary.

The unweighted generator family $F$ has a dimension-uniform **sum-form** Poincare bound on the full group: ordinary Fourier transform and the detector in Section 1 imply
$$ \sum_{a\in V}|g(a)-\bar g|^2\le C\sum_{a\in V,t\in F}|g(a+t)-g(a)|^2 . $$
It survives on the punctured group with a factor $C|F|$ that suffices here. Extend a mean-zero $f$ on $V^*=V\setminus\{0\}$ by $g(0)=f(t_0)$ for one fixed $t_0\in F$. The full variance is at least $\sum_{a\ne0}|f(a)|^2$, by expanding the mean. Edges not touching zero are unchanged. Each removed edge contributes $|f(t)-f(t_0)|^2$ for some $t\in F$ by symmetry. For $t\ne-t_0$ join $t_0\to t_0+t\to t$ in $V^*$ by allowed $F$ steps (the case $t=t_0$ has zero cost). For $t=-t_0$ insert a fixed $u\in F$ distinct from $\pm t_0$ and route through $t_0+u,u,u-t_0$. Each path has length at most four; bounding possible repeated edge use conservatively by $O(|F|)$ proves the assertion.

Next replace an arbitrary legal unweighted edge $(a,b=a+v)$ in $V^*$, $v\in F$, by a bounded-cost weighted path using $S$. If $\|[v,a]/N\|\ge1/80$, keep the edge. Otherwise apply (1) to $a,b,v$. The path
$$a\longrightarrow a+w\longrightarrow a+w+v=b+w\longrightarrow b$$
uses $w,v,-w\in S$ and each step has weight at least $\sin^2(\pi/80)$. For the middle step use $\|[v,a+w]/N\|\ge \|[v,w]/N\|-\|[v,a]/N\|\ge1/80$; the endpoints use (1) for $a,b$. Nonzero weights ensure no intermediate vertex is zero. There is no $N$-size congestion: fix any oriented edge $(c,c+z)$ used by these paths. At the first position $a=c,w=z$ and there are at most $|F|$ choices for $v$; at the last position $b=c+z,w=-z$ and again at most $|F|$; at the middle $v=z,a=c-w$ and there are at most $|S|$ choices for $w$. The retained edge contributes at most once. Choose one valid bypass per $a,v$ to avoid extra multiplicities. Triangle/Cauchy on each path, followed by (3), gives
$$ \sum_{a\in V^*}|f(a)|^2\le C |F|\,|S|\sum_{v\in S}\|\mathcal L_v X\|_2^2 . \tag{4}$$
No unweighted step to zero has been estimated by a strictly positive weight. No semiclassical or independent-particle approximation is present.

## 5. Conclusion and scope

Combining (2),(4), orthogonal block costs, $|F|=O(\log N)$ and $|S|=O((\log N)^9)$ yields, for every $X$ orthogonal to the two permutations,
$$ \boxed{\quad |S|^{-1}\sum_{v\in S}\|[T_v\otimes I+I\otimes T_v,X]\|_2^2\ \ge\ c(\log(2N))^{-19}\|X\|_2^2 .\quad} $$
In particular the estimate covers all high two-copy components. All constants are independent of $N$. The same construction works for a fixed two-dimensional hyperbolic integral symplectic matrix and odd moduli without a prime factor at most three, with the detector constants adjusted to that matrix. It uses no prime-power exponential-sum estimate or density hypothesis. If a target physical construction delivered these **additive** observations with only bounded or polylogarithmic overhead, the polylog lower bound would be useful; ordinary genuine loops, collective Weyl *conjugations*, or a broad total cutoff alone are not these observations. No such extraction is included.

Finite checks: using the genuine $A$, $N=41$, $L=6$, the symmetric base family reduced to $20$ directions. Among all $1,680$ nonzero dual labels, the minimum over the maximum detector sine was $0.57531866$ (double precision). All $780$ legal directed $F$-edges with phase distance less than $1/80$ admitted a bypass satisfying the three $1/40$ tests even with a witness drawn from $F$, verified by the exact modulus. This last finite strengthening is not asserted throughout the tower. Auditors should additionally check the sign in (3), union margin $3(1+3/50)<4\cos^2(\pi/10)$, both time signs for hyperbolic detection, and the zero-vertex extension before the bypass comparison.
