# Growing-order Haar moments for a widened Weyl aperture

Registered scope: **BGS-TRACE-973**.

**Scope.** This note gives a quantitative bound for the compression of the Haar adjoint representation to a prescribed trace-free Weyl aperture. Its fixed-map application concerns the invariant orthogonal sector of the **linear** native close marker. Haar integration evaluates that finite-dimensional orthogonal projection; the physical Floquet map is not averaged. No estimate for the projected Boolean marker or for the physical noninvariant form-factor remainder follows.

## 1. Moment theorem

Let \(N\) be odd, let \(\mathcal E\subset(\mathbb Z/N\mathbb Z)^2\setminus\{0\}\) have \(d\) elements, and let \(P_{\mathcal E}\) project onto their normalized Weyl operators in Hilbert–Schmidt space. For \(V\) Haar in \(U(N)\), put \(X=P_{\mathcal E}\operatorname{Ad}(V)P_{\mathcal E}\), with \(\operatorname{Ad}(V)Z=VZV^*\).

**Theorem.** There is an absolute \(C\) such that, if \(q=2k\), \(2q^2/N<1/2\), and \(q^2\le\ell\le N\) with \(d\le N^2/\ell\), then
\[
 \mathbb E\,\operatorname{Tr}(X^*X)^k
 \le C^k q^{2k}N^2\ell^{-k-1}. \tag{1}
\]
The trace is not normalized. No arithmetic condition on odd \(N\), beyond the original Weyl conventions, is imposed.

### The inverse Gram matrix

At Haar order \(q\), the permutation Gram matrix is \(G_{\sigma,\pi}=N^{q-|\sigma^{-1}\pi|}\), where \(|\omega|=q-\#\operatorname{cyc}(\omega)\) is transposition length. Since \(N\ge q\), its inverse gives the unitary Weingarten matrix. After factoring out \(N^q\), expand \((I+H)^{-1}\), where \(H\) has zero diagonal and off-diagonal entries \(N^{-|\sigma^{-1}\pi|}\).

At most \(q^{2h}\) permutations have length \(h\) by counting ordered transposition decompositions. A path in the Neumann expansion of total length \(h\ge1\) has at most \(2^h q^{2h}\) possibilities, by first choosing a composition of \(h\) and then its steps. A path between permutations at distance \(L\) must have total length at least \(L\). The expansion converges absolutely by the same row-sum bound, and summing the geometric series, including the zero path at identity, gives
\[
 |\mathrm{Wg}_N(\omega)|\le 2N^{-q}(2q^2/N)^{|\omega|}. \tag{2}
\]

### The Weyl forest constraints

Writing \(X_{ab}=N^{-1}\operatorname{Tr}(VD_bV^*D_a^*)\), the \(2k\) slots of the moment consist of \(\overline{X_{a_i b_i}} X_{a_i b_{i+1}}\), with \(i\) cyclic. Denote the two opposite-sign pairings of repeated Weyl labels by \(p_a,p_b\); their join is one alternating cycle. Let \(\sigma,\pi\) be the two permutations in the Haar formula, \(c_\sigma,c_\pi\) their cycle counts, and
\[
 s_b=|\sigma\vee p_b|,\quad s_a=|\pi\vee p_a|,\quad s=s_a+s_b,\quad
 r=c_\sigma+c_\pi-s,\quad L=|\sigma^{-1}\pi|.
\]
Here joins and block counts are for the underlying partitions. A singleton cycle gives zero because all labels are nonzero and the corresponding Weyl trace is zero.

On either list, a permutation-cycle trace is zero unless the signed sum of the Weyl labels vanishes modulo \(N\); its modulus in the remaining case is \(N\). For the \(\sigma\) list, form the incidence graph with one vertex per \(\sigma\)-cycle and a signed edge for each \(b_i\) joining its two occurrence cycles. The graph has \(s_b\) components. Choose a spanning forest with \(c_\sigma-s_b\) edges and fix all other labels. Leaf elimination gives at most one assignment of the forest labels, using only coefficients \(\pm1\). There are therefore at most \(d^{k-c_\sigma+s_b}\) admissible assignments, and similarly \(d^{k-c_\pi+s_a}\) for the other list. This proof includes composite \(N\), since it never divides by a nonunit.

The entry normalization, cycle traces and (2) now give, for a single pair,
\[
 2(2q^2)^L N^{s-L-r}\ell^{-(2k-r)}. \tag{3}
\]

### Two partition inequalities

First, \(s-L\le k+1\). Replacing \(\pi\) by \(\sigma\) in \(s_a\) costs at most \(L\), since a transposition changes the number of blocks after joining a fixed partition by at most one. For \(P=\sigma\vee p_b,\ Q=\sigma\vee p_a\), the intersection graph of the blocks of \(P,Q\) is connected and has at most \(c_\sigma\) edges (one per nonempty intersection). Thus \(|P|+|Q|\le c_\sigma+1\le k+1\).

Second, \(s-L\le r+2\). If \(t=|\sigma\vee\pi|\), the forests from \(p_b,p_a\), of total size \(r\), connect this join into a single block; hence \(t\le r+1\). Also \(L\ge c_\sigma+c_\pi-2t\). To see this, concatenate minimal transposition factorizations of \(\sigma,\sigma^{-1}\pi,\pi^{-1}\) into a word for the identity; its transposition graph has \(t\) components. At least \(q-t\) steps first connect two graph components, and at each such step the two current permutation cycles are distinct. These are cycle merges. The total number of merges equals the number of splits because the product is the identity. Counting all steps gives the claimed inequality. Set
\[
 h=r-(k-1),\qquad \Delta=2-(s-L-r).
\]
The two inequalities imply \(\Delta\ge \max(0,h)\).

### Counting by the two pairings

A factorial bound on all permutations would lose the logarithmic aperture threshold. Instead, for fixed \(p_b\), choose a spanning forest of its edges in the graph on the cycles of \(\sigma\). Right multiply by the selected pair transpositions. The selected graph is a forest, so every step merges two current cycles, in any order. The resulting permutation \(\sigma'\) has the blocks of \(\sigma\vee p_b\) as its cycles. Every such cycle is a union of whole pairs from \(p_b\). The forest subset, at most \(2^k\) possibilities, recovers \(\sigma\) from \(\sigma'\).

If \(s_b=u\), the number of possible \(\sigma'\) is
\[
 \frac{k!}{u!}\sum_{\substack{n_1+\cdots+n_u=k\\ n_i\ge1}}
            \prod_{i=1}^{u}\frac{(2n_i-1)!}{n_i!}
 \le C^k k^{2(k-u)} . \tag{4}
\]
Indeed, order the \(u\) groups of fixed pairs and divide by \(u!\); a group of \(n\) pairs supports \((2n-1)!\) cycles. There are at most \(2^k\) compositions, \(k!/u!\le k^{k-u}\), and each factorial quotient has \(n_i-1\) factors bounded by \(2k\). The same count for \(\pi,p_a\) bounds the number in any \((s_a,s_b,L,r)\) stratum by \(C^k q^{4k-2s}\).

Multiply (3) by this count. After division by \(N^2\ell^{-k-1}\), the stratum bound is at most
\[
 C^k q^{2k-2}(\ell/q^2)^h(q^2/N)^\Delta .
\]
For \(h\ge0\), the last two factors are at most \((\ell/N)^h\le1\), since \(\Delta\ge h\). For \(h<0\), they are at most 1 since \(\ell\ge q^2\) and \(\Delta\ge0\). There are only polynomially many strata in \(k\); absorbing their number into \(C^k\) proves (1).

## 2. Logarithmic aperture threshold

For \(m\ge2k\) and a positive contraction \(C_{\mathcal E}\) supported on the aperture, Schatten Hölder and the singular values of a left contraction give
\[
 |\operatorname{Tr}[(C_{\mathcal E}X)^m]|
 \le\operatorname{Tr}|C_{\mathcal E}X|^m
 \le\operatorname{Tr}|X|^m
 \le\operatorname{Tr}(X^*X)^k.
\]
Take \(k=\lfloor c\sqrt{\ell}\rfloor\) with an absolute sufficiently small \(c>0\). For large \(\ell\), the hypotheses of (1) hold and \(Cq^2/\ell\le1/2\), giving
\[
 \mathbb E\,|\operatorname{Tr}[(C_{\mathcal E}X)^m]|
 \le (N^2/\ell)\exp(-c_1\sqrt{\ell}). \tag{5}
\]
In particular, this is smaller than every inverse power of \(N\) once \(\ell/(\log N)^2\to\infty\), uniformly for \(m\) in a compact positive Heisenberg band. This includes \(\ell\asymp(\log N)^A\) for every \(A>2\). A single fixed constant at \(A=2\) does not give arbitrary inverse powers from (5).

## 3. Application: the widened invariant linear sector

Let \(B_1\) be the exact Gaussian-frame isometry and \(A=B_1UB_1^*\), with the original fixed zero-boundary \(U\). Let \(D_j\) be the raw diagonal mask requiring \(\operatorname{dist}(x_t,y_{t+j})\le\rho_N\) at all dates, and write \(L_m=\sum_jD_j\). Here \(\rho_N\) is **one aperture radius**, not a change of the map or the coupling. Assume
\[
  N\rho_N^2/\log N\longrightarrow\infty,\qquad
  \rho_N\log N\longrightarrow0 .
\]
This covers \(\rho_N=(\log N)^{-a}\) for \(a>1\) and fixed mesoscopic powers \(N^{-1/2+\eta}\) with \(0<\eta<1/2\).

Let \(P^f\) be the Gaussian lift of the exact replica-invariant projector of TRACE-964. For the untracked linear complement use the exact cyclic transfer \(R\) built from \(A\). The following calculation also applies to any prescribed tracked \(R_g\) built from \(A_g\) with \(\|A_g-A\|=O_D(N^{-D})\) for all \(D\); that one-step tracking estimate must come from the physical calculation, not from Haar averaging.

The single-pair compression \(C=B^*P_{\rm close}B\), where \(B=B_1\otimes\overline{B_1}\), is a positive contraction diagonal in the Weyl basis by simultaneous Weyl covariance. A normalized Weyl diagonal entry is
\[
 N^{-3}\sum_{\operatorname{dist}(x,y)\le\rho_N}
       |\langle\phi_x,D_a\phi_y\rangle|^2
\]
in the normalized raw Gaussian convention of TRACE-959. For \(a=0\) the unrestricted sum is 1 by the tight frame identity, so its restricted value is \(1+O_D(N^{-D})\) by the Gaussian overlap tail. If the centered displacement of \(a\) exceeds a sufficiently large fixed multiple of \(N\rho_N\), the overlap on every summand is exponentially small in \(N\rho_N^2\), since \(D_a\) translates the packet center. The polynomial number of mesh summands is harmless. Hence the trace-free part can be truncated, with arbitrary inverse-power norm error, to a Weyl aperture of cardinality \(O(N^2\rho_N^2)\), to which (5) applies with \(\ell\asymp\rho_N^{-2}\).

Insert the Haar integral for \(P^f\), using the same \(V\) at every date on both shores. Rerooting the negative shore takes each \(D_j\) to \(D_0\) without changing the trace. The tensor cyclic-trace identity then reduces the unmarked insertion to \(|\operatorname{Tr}[(VU)^m]|^2\) and each single insertion to \(\operatorname{Tr}[(C\,\operatorname{Ad}(VU))^m]\). If tracking is used, do this reduction before taking norms: the reduced raw dimension is at most \(N^4\), so power telescoping costs at most \(C N^4m\|A_g-A\|\exp(2m\|A_g-A\|)\) per insertion. No temporal dimension or invariant-rank factor enters.

Right translation replaces \(VU\) by Haar in this projector evaluation. The unmarked integral is \(\min(m,N)=N\) on the canonical band; each single insertion has scalar term \(1+O_D(N^{-D})\) and trace-free term bounded by (5) and the Gaussian truncation. Summing \(m\) insertions with power slack proves
\[
 \operatorname{Tr}[R(I-L_m)P^f]=N-m+O_D(N^{-D})
\]
and the same formula for \(R_g\) when the stated tracking estimate holds. With \(w(t)=16(1-4|t-3/2|)_+^2\), the normalized sector tends to
\[
 \int (1-t)w(t)\,dt=8/3-4=-4/3.
\]
This is the widened **linear** invariant sector only. In particular no replacement of the physical tracked Boolean union by its projected linear sum is asserted, and the full unmarked BGS limit remains open.

## 4. Finite checks and dependencies

The analytic moment proof is independent of the finite checks. Direct enumeration of paired-cycle permutations in (4), for \(u=1,\ldots,k\) at \(k=1,2,3,4\), gives respectively \((1)\), \((6,1)\), \((120,18,1)\), and \((5040,588,36,1)\). The two partition bounds were also replayed over every pair of derangements at \(k=1,2,3\): there are \(1\), \(81\), and \(70{,}225\) pairs, respectively (\(70{,}307\) total), and no violations. As a finite scale check, set \(d\lesssim N^{1+2\eta}\) and \(\eta=0.30\); the largest power in the fixed-order forest terms is then \(1.2,0.8,0.4\) for \(k=1,2,3\). These checks concern the combinatorial count and exponent bounds, not the trace limit.

The Weyl-cycle constraints, exact cyclic projector reduction and scalar Haar trace use [TRACE-964](physical_replica_invariant_linear_complement.md). The native tight Gaussian frame, simultaneous translations, hard-close compression and packet overlap are those of [TRACE-959](physical_native_frame_encounter_union.md). The present proof replaces only the fixed-order aperture estimate in the invariant linear-sector evaluation. If a widened tracked version is used, its one-step operator approximation is a separate premise, as indicated above.
