# A one-step resonant gauge and a crossing-count bound extend the literal prefix to level 28

For the unmodified positive-coupling tower and $P_N=\sum_{1\le m<N/4}|\operatorname{Tr}U^m|^2/m$, the following are rigorous finite bounds in addition to the earlier bounds through level 25:
$$
\begin{array}{c|c}
 n& P_N/N\\ \hline
25& (13.3389305,13.3389307)\\
26& (13.33890,13.33896)\\
27& (13.324,13.354)\\
28& (5.45,24.69).
\end{array}
$$
In particular this does **not** rely on a maximum displacement $O(1/N)$: already at $n=26$ the direct operator-norm transport budget is over $8500$ in unfolded radians. We compare in root-mean-square after an explicit unitary gauge and control the logarithmic energy by a cumulative crossing count. The scaled perturbative budget still grows with dimension at fixed coupling, so the argument is not an all-level theorem. Using a different continuum or a bare answer in place of the literal $U_N$ is not justified.

**Native one-step comparison, including the scalar sector.** Put $a=117/100$, $\epsilon=N\tau$, $T=5N/41$, and $\mathcal T X=M_N X M_N^*$. Normalize Hilbert--Schmidt norm by $\|X\|_{2,N}^2=N^{-1}\operatorname{Tr}X^*X$. The native centered $A=\sum g_vD_v$ has $\sum_{v\ne0}|g_v|\le a$, $\|v\|_\infty\le9$, in raw Weyls $D_v$ after the ordinary midpoint signs, so every label is nonzero modulo 41. This is precisely TRACE-522/1609's original finite score. If a scalar were added to $A$ it would rotate both energies trivially and is to be removed before the following argument. The exact bare Clifford action is a permutation of the normalized-HS orthonormal Weyls (TRACE-1513/1792). Every such primitive $v$ has orbit length $T$: away from multiples of 5 the integer cat minus identity is invertible modulo 41 (both eigenvalues have order five there); at $5j$, its difference from identity has exact factor $41^{1+v_{41}(j)}$ times an invertible matrix at 41. These are precisely the already established native arithmetic inputs in TRACE-1513/1458, not new arithmetic assumptions.

Define the selfadjoint average and solution of the centered cohomological equation
$$ A_0=T^{-1}\sum_{l<T}\mathcal T^l A,\qquad
 G=\sum_{l=0}^{T-1}{T-1-2l\over2T}\mathcal T^l A,\qquad
 (I-\mathcal T)G=A-A_0=B. $$
The identity follows by cyclic first differences. Each single raw-label orbit is orthonormal in this norm; triangle across the fixed labels, without any independence of different orbits, gives
$$ \|A_0\|_{2,N}\le a/\sqrt T,\qquad \|G\|_{2,N}\le a\sqrt{(T^2-1)/(12T)}\le a\sqrt{T/12},\quad \|B\|_{op}\le 2a. $$
Compare to $M'=e^{i\epsilon G}M_N e^{-i\epsilon G}$. For Hermitian $X,Y$, the elementary unitary Duhamel/commutator estimate in normalized HS is $\|e^{it(X+Y)}-e^{itX}e^{itY}\|_{2,N}\le t^2\|[X,Y]\|_{2,N}/2$: differentiate the product, compare its time-dependent generator to $X+Y$, and integrate the exact conjugation derivative. Take $X=G$, $Y=-\mathcal T G$, whose commutator is $[G,B]$, with $\|[G,B]\|_{2,N}\le2\|B\|_{op}\|G\|_{2,N}$. The first unitary Duhamel replacement $A\mapsto B$ costs $\epsilon\|A_0\|_{2,N}$. Therefore
$$ \|U-M'\|_{2,N}\le a\epsilon/\sqrt T+2a^2\epsilon^2\sqrt{T/12}.\tag{1} $$
This uses no smallness of $\epsilon\|G\|_{op}$ and no Taylor expansion of a Heisenberg-time trace.

For completeness, diagonalizing the two unitaries shows that their Hilbert--Schmidt distance squared is $\sum_{ab}|z_a-w_b|^2|\langle f_a,h_b\rangle|^2/N$. The nonnegative overlap matrix is doubly stochastic, so a permutation matching has mean squared chord cost no larger (Birkhoff, or minimum matching and convexity). Match the eigenvalues of $U,M_N$ in this manner, as $M'$ is conjugate to $M_N$. A shortest circular arc in unfolded units of circumference $N$ has length at most $N/4$ times its chord. If $s_i$ are the resulting nonnegative arc lengths and $W_2=(N^{-1}\sum s_i^2)^{1/2}$, (1) gives at **every** $N$
$$ W_2\le w:=\tfrac N4\left(a\epsilon/\sqrt T+2a^2\epsilon^2\sqrt{T/12}\right).\tag{2} $$

**A spectral transport estimate with only RMS control.** The distinct bare teeth are $D=41/5$ unfolded units apart; each has at most $B_*=8n+1$ labels by TRACE-1458. Run each matched arc from its bare origin to its true destination at unit speed. On the unfolded circle define $F$ to be the sum of their oriented indicator functions (zero-length arcs give zero). If $p$ unsigned arcs cross $x$, sort their traveled distances $d_i$ from origin to $x$ increasingly. Shortest arcs have length at most $N/2$. All of the first $i$ origins lie within circular distance $d_i$ of $x$ and come from at most $1+2d_i/D$ distinct teeth (an interval at most one circumference), hence $i\le B_*(1+2d_i/D)$. Therefore $|F(x)|^2\le p^2\le2B_*p+(4B_*/D)\sum_{i\,\mathrm{crosses}\,x} d_i$. Integrate against *normalized* arc length $dx/N$; each arc contributes $s_i$ to the first integral and $s_i^2/2$ to the second before normalizing. This proves
$$ \int |F|^2\,dx/N\le 2 B_*(W_2+W_2^2/D).\tag{3} $$
This proof also permits wrap-around arcs and does not assume the matching is monotone. Oppositely oriented crossings can only lower $|F|$.

For normalized circle Fourier coefficients $\widehat F(m)=N^{-1}\int_0^N F(x)e^{-2\pi i m x/N}\,dx$, integrating on each oriented arc gives $|p_m(U)-p_m(M)|=2\pi m|\widehat F(m)|$ for $m>0$. Parseval and reality of $F$ bound its sum on positive frequencies by half its total squared norm. Hence
$$ |\sqrt{P_N(U)/N}-\sqrt{P_N(M)/N}|
 \le \pi\sqrt{B_*(w+w^2/D)}.\tag{4} $$
For each level in the stated table insert (2); valid upper bounds for the right side are respectively $8.26\,10^{-9},2.88\,10^{-6},0.001945,1.316$. The previous exact bare harmonic series and its certified limiting interval give $13.33893059909153<P_N(M)/N<13.33893059909156$ for all $25\le n\le28$: bound the omitted geometric-affine tail and the separate $H_{\lceil N/4\rceil-1}/N$ directly. Squaring these positive root intervals proves the table. The numerical annex checks every displayed finite interval with rational square-root and logarithm enclosures.

**What blocks the fixed-strength asymptotic.** Even before the commutator estimate, the genuine secular average $\epsilon\sqrt{1/T}$ has an unfolded perturbative upper budget of order $\tau N^{3/2}$; the remaining comparison cost scales as $\tau^2 N^{7/2}$. The average is not an identically cancelling artifact: at $n\ge2$, the native raw/ordinary axis coefficient at $(9,0)$ has magnitude $1/800$. For the physical label cat $T_0=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$, $2a^2-b^2$ is invariant modulo $N$. Among $|a|\le9$, $|b|\le1$, only $(\pm9,0)$ have its value 162 even modulo $N\ge1681$; the two labels are in distinct orbits as the cat order is odd and $9$ is a unit. Thus $\|A_0\|_{2,N}\ge1/(800\sqrt T)$ (in fact two distinct orbit contributions survive). This obstructs a uniformly tiny first-order generator in this particular gauge; it is not a lower bound for exponentials modulo phases or the true spectral transport. These upper bounds ceasing to be small do not prove the actual prefix large; they specifically preclude using (2) to extend this proof indefinitely. TRACE-1513 controls most insertions of a nonzero bare time, not $\operatorname{Tr}U^m$ itself. TRACE-1439's four-date all-clock concentration test concerns commuting *generator*-energy bands and explicitly does not control positive Abel mass of the Floquet angles. TRACE-1600's finite $n=33$ bound is $W_1$ on a special gauge, not $W_2$ as used in (3). A single transported $\sqrt N$-cluster can already retain $W_1=O(1)$ but $P_N\asymp N\log N$ (the earlier sharp comparison, even starting from a clock). These facts do not justify the missing asymptotic fixed-strength weak-prefix bound.
