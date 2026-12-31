# Actual coherent Euler-core compression by label memories, exact injectivity, and sublinear dense signed coefficients

**Scope.** Keep the original fixed physical $U_N$ and the positive normalized periodized Gaussian Weyl frame in TRACE556. Put $D=N^2$, $E_x=|g_x\rangle\langle g_x|/N$ for its labels, $Jv=(\langle g_x,v\rangle/\sqrt N)_x$, $T_r=JU_N^rJ^*$. Then $J^*J=I$, $\sum E_x=I$, $E_x^2=E_x/N$ and $T_rT_s=T_{r+s}$. The following is an actual signed coherent estimate; it is **not** a bound on absolute microscopic path variation, an identification of coordinate graph components with true classical primitive orbits, or a full positive ratio deletion at Heisenberg degrees. The algebra applies to any unitary and such an equal-norm tight frame. For the complete directed Eulerian graph determinant factor use the native complete-edge graph algebra and the Gabor transfer of the independent weighted phase-space graph source; no new use of independent phases occurs here.

## 1. Exact signed Euler tour contraction with long chains

Let $G$ be a connected directed Eulerian multigraph with $k$ vertices and $m$ edges, loops and multiplicities allowed, all vertices occupied. At every vertex the common in/out degree is $n_v\ge1$, so $h=m-k=\sum_v(n_v-1)$. Edges may carry arbitrary integer powers $T_{r_e}$ (including zero and negative). Write the unrestricted contraction
\[
 S_G=\sum_{x:V(G)\to[D]}\prod_{e:i\to j}(T_{r_e})_{x_j,x_i}.
\]
All labels in this sum are free, including coincidences. Serialize edges in an Euler circuit (choose any such circuit). The product inside the sum is exactly the physical trace of the chronological product of $U_N^{r_e}$ between rank-one factors $E_{x_v}$, with each vertex visited $n_v$ times. At a vertex visited just once summing its label gives $I$. At a repeated vertex introduce a memory $\mathbb C^D$ for that vertex alone. The opening operator, in the chronological order of its visits, is
\[
 O:\mathbb C^N\longrightarrow\mathbb C^N\otimes\mathbb C^D,\qquad O\psi=\sum_x E_x\psi\otimes |x\rangle.
\]
Since $O^*O=\sum_xE_x^2=I/N$, its norm, and the norm of the closing operator $O^*$, equal $N^{-1/2}$. At intermediate visits apply the controlled operator $\sum_x E_x\otimes |x\rangle\langle x|$, of norm $N^{-1}$. Tensor every operator with identity on the other currently open memories; reorder memory factors by unitary swaps if necessary. Expand the openings, controlled operations and closings in their orthonormal memory labels: every permitted equality of a vertex's visits is imposed exactly, even if the intervals of two memories cross. All memories close by the end, producing a physical $N\times N$ operator. The unitary propagations have norm one; a vertex of multiplicity $n_v\ge2$ costs $N^{-(n_v-1)}$. Therefore the resulting physical operator has norm at most $N^{-h}$, and
\[
                         |S_G|\le N^{1-h}.                         \tag{1}
\]
No long-time approximation or phase locality is needed for (1). It improves the absolute spanning-tree bound for arbitrary long compressed chains, which only gives $N^{(b+1)/2-h}$ for $b$ branch vertices of an Eulerian core. It is the modulus **after** coherent summation of all unrestricted labels. It does not bound the sum of moduli of the label summands. For multiple directed Euler circuits, the same construction on a physical tensor product, with independent registers for their propagations and shared memory for equality blocks crossing the circuits, gives $N^{r-h}$ for $r$ circuits before tracing over the $r$ registers.

## 2. Exact global injectivity and chain exclusions

Let $S_G^{\mathrm{inj}}$ restrict the graph label map to be injective. For a partition $\pi$ of its $k$ vertices write $G/\pi$ for the quotient identifying all vertices in a block. This remains connected Eulerian, retains every edge and has excess $h+k-|\pi|$. The partition-lattice identity gives exactly
\[
 S_G^{\mathrm{inj}}=\sum_{\pi}\mu(\pi)S_{G/\pi},\qquad
 \mu(\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)! .                  \tag{2}
\]
For verification at any fixed label map, let $\rho$ be its equality partition. The total factor is $\sum_{\pi\le\rho}\mu(\pi)$; on each block of $\rho$ this is the signed count of permutations by their cycle partitions, hence equals one for a singleton and zero for size greater than one (pair permutations by multiplication by a fixed transposition). Thus (2) is exact, with no truncation by collision number. Likewise $\sum_{\pi}|\mu(\pi)|t^{k-|\pi|}=\prod_{j=0}^{k-1}(1+jt)$: a permutation of $k$ elements is obtained by adding the last element as singleton or inserting it after any of the other $k-1$ elements in its cycle, multiplying the respective excess weight by 1 or t. Equations (1)–(2) imply
\[
 |S_G^{\mathrm{inj}}|\le N^{1-h}\prod_{j<k}(1+j/N),\qquad
 |S_G^{\mathrm{inj}}-S_G|\le N^{1-h}\big(e^{k(k-1)/(2N)}-1\big).
                                                                    \tag{3}
\]
The error is small relative to the **upper scale** $N^{1-h}$ when $k=o(\sqrt N)$, not relative to potentially vanishing $S_G$. In particular it handles intersecting, nested or crossed exclusion pairs; no disjointness of merger intervals is assumed.

For an open chain with $L$ internal contacts, the same proof without taking a trace gives the physical operator-norm error at most $\exp(L(L-1)/(2N))-1$ between its injective sum and the unrestricted chain, and the latter is exactly the product of the physical powers (equivalently $T_{r_1+\cdots+r_{L+1}}$ at frame endpoints). Excluding a fixed label set $S$ in addition is exact by replacing singleton $I$ with $I-B_S$, $B_S=\sum_{x\in S}E_x$ and restricting memory labels to the complement. All memory norm bounds remain valid because $0\le I-B_S\le I$. The unrestricted excluded-chain product differs from the original unitary product by at most $L\|B_S\|\le L|S|/N$ by telescoping contractions. Thus an open chain with internal distinct labels avoiding S differs from its unmarked unrestricted physical power in norm by at most
\[
             e^{L(L-1)/(2N)}-1+L|S|/N.                            \tag{4}
\]
The same memory serialization gives global injectivity across different chains; exclusion of each chain independently is not global injectivity. At linear $L\asymp N$ the first error in (4) is exponential and supplies no useful Heisenberg compression. This is the precise point at which the formal identity $T_rT_s=T_{r+s}$ cannot simply be used for a fixed simple-chain core.

## 3. Exact determinant compression to the branch core

For the original complete graph degree $m$ use its empirical stochastic matrix $P_M(i,j)=m_{ij}/n_i$, and set $v=C/A=e^{2a/N}$, $A=e^{-(b+a)/N}$, $C=e^{-(b-a)/N}$ with fixed $b>a>0$. The exact complete coefficient is $c(M)\det(I-vP_M)$, $c(M)=\prod_i n_i!/\prod_{ij}m_{ij}!$. If $h=0$ the connected graph is one directed simple cycle with determinant $1-v^m$. Otherwise choose the $q\le h$ branch vertices $n_i\ge2$. Every degree-one internal vertex lies on a unique maximal directed degree-one chain ending at another (possibly the same) branch vertex: a closed isolated degree-one cycle would contradict connectedness. There are $q+h$ directed core arcs, with positive integer lengths $\ell_e$ summing to m. Partition $I-vP_M$ into branch and internal blocks; the internal part has acyclic adjacency and determinant one. Its nilpotent inverse finite geometric expansion transports every maximal chain to one arc, so exactly
\[
 \det(I-vP_M)=\det(I-Q(v)),\qquad
 Q(v)_{ij}=\frac1{n_i}\sum_{e:i\to j}v^{\ell_e}.                  \tag{5}
\]
Parallel arcs are counted with multiplicity. This is a true Schur complement, not a phase replacement for the chain amplitudes. $Q(1)$ is row stochastic. For $m\le B N$ with fixed $B>0$, all row L1 norms of $Q(v)$ are at most $e^{2aB}$, and those of $Q(v)-Q(1)$ are at most $v^m-1\le C_{a,B}m/N$. Apply determinant multilinearity in rows to telescope $I-Q(v)$ to singular $I-Q(1)$ and Hadamard to each replaced-row term. For fixed $a,B$ there is $C_0$ with
\[
                       |\det(I-vP_M)|\le (m/N) C_0^{h+1}.         \tag{6}
\]
Indeed $q$ row replacements each cost at most $C_{a,B}m/N$ with remaining rows bounded by $1+e^{2aB}$, and $q\le h$; the h=0 formula satisfies the same estimate. The power $v^{\ell_e}$ is exact and cannot be replaced by a single-step $v$ after compression.

## 4. All-label summed dense connected signed coefficients at sublinear total clocks

Let $B_{m,h}$ be the sum of the actual complete graph weights $A^m c(M)\det(I-vP_M)\prod_{ij}(T_1)_{j,i}^{m_{ij}}$ over connected directed Eulerian labelled graphs of total degree m and excess h, on the full Gabor label set (no external support factor). The formal graph expansion is finite at fixed m. We bound this **signed sum**, not the sum over supportwise absolute component activities.

For a fixed actual labelled graph $M$, let $L(M)$ count all length-m cyclic rooted vertex sequences with that directed edge multiplicity. Then
\[
 L(M)\ge m\frac{\prod_i(n_i-1)!}{\prod_{ij}m_{ij}!},\qquad
 \frac{c(M)}{L(M)}\le\frac{2^h}{m}.                                \tag{7}
\]
To see the first bound, distinguish parallel edges temporarily. For a chosen root r choose any directed last-exit arborescence towards r (exists because a connected Eulerian graph is strongly connected: the directed source component in its strongly-connected condensation could have no outgoing without incoming by balance). Place its selected edge last in the outgoing order at every nonroot vertex; put all others in arbitrary order, and any order at r. Starting at r and always taking the next unused outgoing edge traverses all edges. Indeed balance means a premature stop must occur at r; any vertex with unused outgoing edges has its last tree edge unused, and following that edge towards r forces a successor with unused outgoing edges by balance of the already closed walk, contradiction. Thus there are at least $n_r!\prod_{i\ne r}(n_i-1)!$ distinct edge-labelled tours from r. Divide by $\prod m_{ij}!$ (each vertex sequence has exactly that many possible distinguished-edge assignments), sum over r, use $\sum n_r=m$ and $n_i\le2^{n_i-1}$, proving (7). No exact Euler circuit counting theorem is needed.

Replace each labelled graph sum by the sum over its rooted sequences weighted by $c(M)/L(M)$; this weight and the determinant are invariant under label bijections. Partition the m chronological positions of a rooted sequence by their equal labels. Each one of the $S(m,m-h)$ set partitions determines a connected abstract multigraph with injective assignments of its block labels. Thus (3), (6), and (7), with $A^m\le1$, give
\[
 |B_{m,h}|\le C_0 (2C_0)^h N^{-h} e^{m(m-1)/(2N)}S(m,m-h)
        \le C_0 e^{m(m-1)/(2N)}\frac{(C_0m^2/N)^h}{h!}.           \tag{8}
\]
The last bound follows by encoding each block as a star from its least chronological position: the encoding is an injective forest of h unordered edges on m vertices, so $S(m,m-h)\le\binom{\binom m2}{h}\le(m^2/2)^h/h!$. In particular if $M_N=o(N)$ and fixed $\eta>0$, then
\[
 \sum_{1\le m\le M_N}\ \sum_{h\ge\eta m}|B_{m,h}|=o(1).           \tag{9}
\]
For $h\ge\eta m$ use $h!\ge(h/e)^h$, obtaining $(C_0e M_N/(\eta N))^h$ and $\exp(mM_N/(2N))$. For large N the base is less than one; sum the bound over at most m choices of h and then all positive m as a geometric sum tending to zero. This removes every geometrically arbitrary dense connected coherent **coefficient sum** at sublinear clock, without a support-size restriction or a local spread bound. It can coexist with the independent local Gabor weighted-spanning-tree estimate, which is an absolute supportwise activity bound and has an actual completing-ratio deletion at larger total clocks. Neither implies the other.

At $m\asymp N$, the factor $S(m,m-h)$ and the injectivity bound in (8) can overwhelm the saved powers. Moreover (9) is not a ratio norm estimate after polymer completion: the complement ratio $F_{U_{\widehat S}}$ depends on the exact support S, so cannot be factored out of a coherent sum in which phases cancel between distinct supports. No Heisenberg-scale unmatched evaluation, density theorem, or local law follows from (1)–(9). Repeated-label graph branches are not identical with primitive orbital encounters without a separate geometric argument.
