# Complete native signed deletion of frequent relative-displacement innovations by compact marked-edge spectral transfer

**Stable claim:** BGS-TRACE-1185

Original literal \(N=41^n\), \(U_N=K_NM_N\) at fixed \(\tau=10^{-80}\), exact split state basis of TRACE-1168. Let \(d_j=x_j-y_j\bmod N\) be the relative state-label displacement of a rooted ordered pair of cyclic length-\(m\) state paths. Let \(\mu_N\) denote the induced multiplication on the split quotient \(\mathbb Z_N^2/L_N\simeq\mathbb Z_N\) of the **bare forward Weyl-label map** \(C=L_{\rm phys}^{-T}\) (unit modulo \(N\)). Thus \(d_{j+1}=\mu_N d_j\) is precisely the relative displacement evolution under the bare split state permutation, not its inverse. Define the arithmetic innovation \(b_j=d_{j+1}-\mu_N d_j\). For every fixed \(\epsilon>0\) and compact positive Heisenberg clock band, the full signed subtotal of all pairs having **some** innovation \(b\) occurring at least \(\epsilon m\) times is
\[
     1+O_\epsilon(e^{-c_\epsilon N}).
\]
This includes genuine diffuse displacement patterns (e.g. long modular rotations, forced affine drift), arbitrary equality dates, and *all intersections* between repeated innovation events. Subtracting the actual equal-root subtotal leaves exponentially small nonidentical contribution. More generally the theorem holds for any partition of directed displacement edges into \(N\) permutation graphs (a Latin square), with constants uniform over the partition. This is not the earlier repeated-vertex result, not a restriction of a small signed sum, and not a full canonical BGS limit. The remaining zero/low-contact sector can have both diffuse vertices and diffuse innovations.

## 1. Marked edges and uniform Fourier compactness of sparse displacement-graph masks

Work in normalized Hilbert-Schmidt space, \(Q_N=\operatorname{Ad}U_N=U'_N\otimes\overline{U'_N}\), and its exactly invariant traceless subspace \(H_N'\) (orthogonal to normalized scalar \(I\)). Matrix units \(\sqrt N E_{xy}\) in the split basis have unit norm. \(P_s\) projects onto the span of units with \(x-y=s\bmod N\), \(P'_0=P_0-P_{\rm scalar}\), other \(P'_s=P_s\). The traceless projections partition identity. In physical ordinary Weyl labels \(W_u\), the \(P_s\) are exactly the affine cosets of the split isotropic lattice modulo \(N\), and \(P'_0\) removes its zero label. By exact bare covariance, \(Q_{0,N}=\operatorname{Ad}M_N\) sends \(P_s\) to \(P_{\mu_N s}\): it sends the corresponding physical labels by \(u\mapsto Cu\), and therefore its quotient map is multiplication by \(\mu_N\). This definition fixes the orientation without choosing an eigenline-coordinate sign convention.

Allow any \(J\le K\) disjoint directed edge graphs \(G_{N,j}\) on the color set \(\mathbb Z_N\), each with indegree and outdegree at most one (partial permutations). Let
\[
   A_{N,j}=\sum_{(s,s')\in G_{N,j}}P'_{s'}Q_NP'_s .
\]
Every mask preserves the traceless subspace and is an exact block partial permutation, with \(\|A_{N,j}\|\le1\). We identify \(H_N'\) with its physical centered nonzero Weyl labels, isometrically embedded in \(\mathcal H=\ell^2(\mathbb Z^2\setminus\{0\})\). Extend \(Q_N,A_{N,j}\) by zero on the orthogonal complement; no finite wrap-around remains in these embeddings. Denote by \(F_R\) the fixed orthogonal coordinate projection onto nonzero integer \(|u|_\infty\le R\).

We use the uniform high-input affine-coset FIO theorem proved and independently audited in \(\texttt{the preceding repeated-displacement theorem}\), §1 (the all-fixed-power FIO proof extended to arbitrary affine translates). In particular for every sequence of affine input/output cosets and every input cutoff \(|u|\ge R_N\to\infty\), the resulting compressed block of \(Q_N\) has norm \(o(1)\); no rate in \(R_N\) needed. Because each \(A_{N,j}\) has at most one nonzero block per block row and column, its norm is the maximum block norm. Consequently
\[
 \lim_{R\to\infty}\limsup_{N\to\infty}
    \sup_{G_{N,j}}\|A_{N,j}(I-F_R)\|=0. \tag{1}
\]
Otherwise one could select \(R_i\to\infty,N_i\to\infty\) and one offending coset block, contradicting that theorem. This is a genuine two-stage uniform limit.

For a fixed input Weyl label \(u\), ordinary Egorov gives convergence in embedded \(\ell^2\) of \(Q_N W_u\) to the Fourier expansion of \(e_u\circ F^{-1}\), by fixed smooth-symbol normalized-HS Egorov and absolute Fourier-tail truncation, with ordinary alias signs unit. As the output of \(A_{N,j}\) on each such column is an orthogonal coordinate subset of \(Q_N W_u\), its high output tail is bounded by the corresponding tail of \(Q_N W_u\). Hence, for any fixed \(R_0\), uniformly in the masks,
\[
  \lim_{R\to\infty}\limsup_{N\to\infty}
    \|(I-F_R)A_{N,j}F_{R_0}\|=0,
\]
by a finite sum of column tail bounds. Combining this with (1), first choosing \(R_0\) large, gives
\[
 \lim_{R\to\infty}\limsup_{N\to\infty}
   \sup_{G_{N,j}}\|A_{N,j}-F_RA_{N,j}F_R\|=0. \tag{2}
\]
This argument does not require an inverse-map high-input FIO theorem.

Given any sequence of \(N\) and at most \(K\) masks, extract a subsequence of fixed \(J\), then diagonalize over the countable fixed integer pairs \((v,u)\): each of the finitely many graph membership bits for that pair is eventually constant on the subsequence. The matrix entry of \(A_{N,j}\) is exactly the entry of \(Q_N\) times this zero/one bit, since every Weyl label lies in a single displacement coset. The bits remain mutually disjoint in the limit. Fixed-mode Egorov therefore identifies the finite block limits as disjoint entrywise masks \(A_j\) of the classical inverse Koopman \(T^{-1}\), where \(T f=f\circ F\) on zero-mean \(L^2(\mathbb T^2)\). By (2), the finite block limits give operator-norm convergence \(A_{N,j}\to A_j\) on the embedded \(\mathcal H\), simultaneously for \(j\le J\), and each \(A_j\) is compact. More explicitly, (2) implies the sequence is norm Cauchy after its finite-block extraction, and its norm limit has just those coefficients. For fixed \(k\ge0\), \(Q_N^k\to T^{-k}\) strongly on \(\mathcal H\): fixed columns by Egorov and Fourier-tail truncation, then arbitrary vectors by density and norm-one bounds. For \(k=0\), regard \(Q_N^0\) as identity when using the extended operator on \(\mathcal H\); alternatively the increasing finite coordinate projections tend strongly to identity. The same argument for fixed smooth inverse propagation gives strong \(Q_N^*\to T\); it is also automatic from strong convergence to a unitary and the embedded contractions. Strong convergence of adjoints is not needed for the compact resolvent transfer below.

In the special one-graph case \(G_N=\{(s,\mu_Ns)\}\), the mask \(A\) is exactly the classical inverse Koopman matrix restricted to its bare Fourier shift \(v=Cu\). Indeed for two fixed labels the graph condition is \(v-Cu\in L_N\bmod N\); its nonzero fixed difference cannot lie in that lattice for arbitrarily large \(N\) by the \(c\sqrt N\) minimum lift length. This special identification is not necessary for the general theorem.

## 2. A compact spectral comparison between the ordinary and anisotropic Fourier spaces

From the already audited anisotropic theorem in \(the all-fixed-power chord theorem\), §1, the classical forward Koopman \(T_F\) is conjugate to \(T_G\) for \(G=L_{\rm phys}\Phi_\tau\) by the bare Fourier permutation \(U_L:f\mapsto f\circ L_{\rm phys}\), since \(F=L_{\rm phys}^{-1} G L_{\rm phys}\). Transfer the positive weights \(w\) of that note by this permutation, and use the corresponding weighted zero-mean Fourier \(\ell^1_w\) space \(\mathcal W\). On it
\[
       \|T\|_{\mathcal W}\le e^{-0.3\alpha}+D=:q<1,
       \quad \alpha=10^{-3},\quad D=10^{-66}.
\]
In addition, \(T\) is **compact** on \(\mathcal W\): in the original \(G\) weights the bare column ratio is \(\le e^{-0.3\alpha|u|_1}\), and the perturbation weighted column sum is bounded there by
\[
  e^{-0.3\alpha |u|_1}\,2\pi |u|_1\delta
  e^{2\pi\delta |u|_1}
  \sum_{k\in\mathbb Z^2}e^{-(2\pi\cdot .001-\alpha)|k|_1},
  \qquad \delta=1000\tau.
\]
Both tend to zero as \(|u|\to\infty\). Conjugating by the fixed bare integer permutation preserves this vanishing of the weighted column tail. Thus \(\|T(I-F_R)\|_{\mathcal W}\to0\), and truncating columns gives finite-rank approximations in norm. Weighted norm here is the actual absolute Fourier column sum, so every entrywise zero/one mask of the classical \(T\) also has vanishing column tail and defines a compact bounded operator on \(\mathcal W\) via those coefficients.

Let \(A_j^*\) denote the ordinary \(\mathcal H\)-adjoint masks from §1; their coefficients are disjoint entrywise masks of \(T\) since \(T\) is unitary on unweighted \(L^2\) by area preservation. Let \(R_*=1+10^{-4}\); then \(R_*q<1\). For any complex marks \(|t_j|\le R_*\), put
\[
     L_{\boldsymbol t}=T+\sum_{j=1}^J(t_j-1)A_j^* .
\]
Its coefficient at each entry is that of \(T\) multiplied by \(1\) or by exactly one \(t_j\), since masks are disjoint. Consequently
\[
       \|L_{\boldsymbol t}\|_{\mathcal W}\le R_*q<1. \tag{3}
\]
This is valid for all translated affine graphs, not just graph of the bare shift; no estimate on operator norm of a mask of an arbitrary unitary in \(\mathcal H\) is being substituted for (3).

We claim the ordinary \(\mathcal H\)-spectrum of \(L_{\boldsymbol t}\) is contained in the closed unit disk. Fix \(|\zeta|>1\) and \(B_{\boldsymbol t}=\sum_j(t_j-1)A_j^*\). In \(\mathcal H\), \(T\) is unitary and \(B_{\boldsymbol t}\) compact by §1. In \(\mathcal W\), it is also compact by the column-tail bound just given. The compact operators
\[
      K_{\boldsymbol t}=(\zeta I-T)^{-1}B_{\boldsymbol t}
\]
are thus well-defined in both spaces, with the indicated resolvent given by the absolutely norm-convergent Neumann series in both (ordinary norm of \(T\) one, weighted norm \(q<1\)). Claim that their **nonzero spectra coincide** despite the different Banach spaces.

To verify it, approximate \(B_{\boldsymbol t}\) by \(B_{\boldsymbol t} F_R\) in both norms. For \(\mathcal W\) this is the weighted column-tail statement; for \(\mathcal H\) it follows from compactness and increasing coordinate projections (equivalently the two-sided finite-rank approximations of §1). The corresponding \(K_{\boldsymbol t,R}=(\zeta-T)^{-1}B_{\boldsymbol t}F_R\) are finite rank, converging in norm in each space. For any fixed \(R\), their nonzero eigenvalues including multiplicity agree, because the nonzero spectrum of a finite factorization \(X F_R\) equals that of the finite matrix \(F_R X|_{F_R}\); this follows by applying the coordinate projection to eigenvectors, or the finite determinant identity for nonzero eigenvalues. Here that finite matrix is identical in both spaces. In detail, on a fixed Fourier basis vector \(B_{\boldsymbol t}\) has coefficients obtained by selecting entries of \(T e_u\); these are absolutely summable unweighted (smooth analytic Fourier tail), hence represent a continuous function, and membership in \(\mathcal W\) follows from the same column bound. For every fixed power of \(T\), the coefficients computed in \(\mathcal W\) agree with actual Koopman composition on this smooth input, by Fourier truncation convergence in both ordinary uniform norm and \(\mathcal W\) at each finite step; application of \(T\) preserves smoothness. Equivalently use the same coefficient consistency argument as in the audited anisotropic theorem. Thus each term of the resolvent Neumann series has the same coordinate entries, and each series converges in its respective norm. Coordinate functionals are continuous in both, so their finite matrix entries are identical.

For compact operators, nonzero spectral points are isolated eigenvalues of finite algebraic multiplicity, and norm-convergent compact approximations preserve any isolated nonzero spectral cluster (Riesz spectral projections on a contour converge in norm); conversely any nonzero limit of eigenvalues of the approximations belongs to the limiting spectrum by openness of resolvent set. Applying this in each space to the identical finite nonzero spectra proves the claim. This argument avoids any unsupported assertion that arbitrary ordinary eigenfunctions belong to an analytic anisotropic space.

By (3), \(\zeta I-L_{\boldsymbol t}\) is invertible in \(\mathcal W\) for \(|\zeta|>1\), equivalently \(I-K_{\boldsymbol t}\) is invertible there; in particular 1 is not in its nonzero spectrum. The just-proved comparison implies \(I-K_{\boldsymbol t}\) invertible in \(\mathcal H\), hence \(\zeta I-L_{\boldsymbol t}\) invertible there. Taking ordinary adjoints and conjugating the marks yields the same spectral enclosure for
\[
      \mathcal L_{\boldsymbol t}=T^{-1}+\sum_j(t_j-1) A_j.
      \tag{4}
\]
No norm contraction for \(T^{-1}\) on the forward anisotropic space was assumed, and no quantitative large-time Egorov is used.

## 3. Uniform native spectral radius bound at every fixed outer radius

Return to the actual finite-dimensional marked operator
\[
     M_{N,\boldsymbol t}=Q_N+\sum_j(t_j-1)A_{N,j}
\]
on \(H'_N\), extended by zero to \(\mathcal H\) if needed. For every fixed \(b>1\), there is \(C_{b,K}<\infty\) such that eventually, uniformly over \(J\le K\), all such disjoint partial permutation masks, all marks \(|t_j|\le R_*\), and all nonnegative integers \(m\),
\[
     \|M_{N,\boldsymbol t}^m\|_{H'_N}\le C_{b,K}\, b^m. \tag{5}
\]
Here \(b\) need not be bounded away from 1 by any fixed universal constant; it is chosen before \(N\to\infty\).

Indeed argue by contradiction of uniform resolvent on \(\{b\le|\zeta|\le 3+3K\}\) (a compact annulus larger than every possible \(\|M_N\|\), by \(\|Q_N\|\le1,\|A_{N,j}\|\le1\)). Extract a subsequence as in §1 and convergent mark vectors and resolvent arguments. The \(\mathcal H\)-resolvents \((\zeta-\widetilde Q_N)^{-1}\), with tilde denoting zero extension, converge strongly to \((\zeta-T^{-1})^{-1}\), uniformly over that annulus: use the norm-convergent Neumann series, truncate its geometric tail uniformly for \(|\zeta|\ge b>1\), and use strong fixed-power convergence for finitely many terms on every fixed vector. They are uniformly bounded by \((b-1)^{-1}\). A uniformly bounded strongly convergent family composed on the right with a fixed compact operator converges in norm (approximate compact range by finite-dimensional subspace). Together with norm convergence of \(A_{N,j}\to A_j\) and the same finite-dimensional approximation argument uniform in \(\zeta\), this yields
\[
 (\zeta-\widetilde Q_N)^{-1}\sum_j(t_j-1)A_{N,j}
   \ \longrightarrow\
 (\zeta-T^{-1})^{-1}\sum_j(t_j-1)A_j
\]
in norm uniformly over bounded marks and \(\zeta\) along the chosen subsequence. The limiting \(I\) minus this compact operator is invertible by (4), and inversion is continuous locally. Hence all large-\(N\) resolvents of the selected exceptional subsequence exist with uniformly bounded norms, a contradiction. This proves uniform invertibility and boundedness on the stated annulus; beyond its outer radius invertibility is automatic by the norm bound. Thus the complete finite spectrum lies inside \(|\zeta|<b\). Cauchy's operator integral on \(|\zeta|=b\) gives (5), absorbing the contour-length factor \(b\) in \(C_{b,K}\). This is an exact spectral argument; there is no replacement of \(Q_N^m\) by classical propagation for growing \(m\).

## 4. Signed edge-count coefficient bound and exact union over arithmetic innovations

In the full, uncentered operator space, define the masks using \(P_s\) rather than \(P'_s\). Every full mask reduces the exact scalar channel and its orthogonal complement because \(Q_NI=Q_N^*I=I\) and only \(P_0\) contains this scalar. Its scalar coefficient is 1 precisely if its graph contains \((0,0)\), otherwise zero. Since the graphs are disjoint, at most one contains that edge. Thus the full marked operator has scalar eigenvalue \(t_j\) if graph \(j\) contains \((0,0)\), or 1 if none does, in addition to \(M_{N,\boldsymbol t}\) on \(H'_N\).

In the original state-unit basis, the full marked operator has the exact matrix element
\[
 U'_{x',x}\,\overline{U'_{y',y}}
 \quad \text{times }t_j\ \text{if}\ (x-y,x'-y')\in G_{N,j},
 \quad\text{and times }1\ \text{otherwise}.
\]
Its \(m\)-th trace therefore counts all rooted ordered path pairs with complete signed weight, including the cyclic closing edge. In particular the coefficient of \(\prod_j t_j^{p_j}\) records the exact counts \(p_j\) of the indicated graph edges, with no multiplicity factor or approximate path restriction. The traceless part is that polynomial minus its one scalar monomial. By multivariate Cauchy on all \(|t_j|=R_*\), (5), and rank at most \(N^2-1\), each traceless coefficient has modulus at most
\[
     (N^2-1)\, C_{b,K}\,b^m R_*^{-\sum_jp_j}. \tag{6}
\]
For any fixed \(\epsilon>0\), choose \(b=R_*^{\epsilon/2}>1\). For the intersection event \(p_j\ge\lceil\epsilon m\rceil\) for all \(j=1,\dots,J\) (nonempty \(J\)), summing over at most \((m+1)^K\) count vectors bounds its traceless signed weight by
\[
    N^2 C_{b,K}(m+1)^K R_*^{-\epsilon m/2}
      =O_{\epsilon,K}(e^{-c_{\epsilon,K}N})
\]
uniformly \(m/N\) in any fixed compact positive interval. All scalar contributions are exact as stated above: if \(J=1\) and its graph contains \((0,0)\), that intersection contributes scalar 1 (for \(0<\epsilon\le1\)); every other nonempty intersection contributes scalar 0.

Now partition all directed edges \((s,s')\) into \(N\) disjoint permutation graphs \(\mathcal G_b\), \(b\in\mathbb Z_N\). In the native arithmetic application \(\mathcal G_b=\{(s,\mu_N s+b):s\in\mathbb Z_N\}\). These are permutation graphs because \(\mu_N\) is a unit, and partition because each edge has unique innovation \(b=s'-\mu_N s\). For any fixed pair of paths at most \(K=\lfloor1/\epsilon\rfloor\) graph colors can each occur at least \(\lceil\epsilon m\rceil\) times. Apply exact finite inclusion-exclusion over graph-color sets of size 1 through \(K\). There are at most \(K N^K\) such sets, so (6) summed over the intersections remains exponentially small, uniformly. Exactly one graph contains \((0,0)\) (arithmetic innovation \(b=0\)), and only its singleton contributes scalar 1. Thus the **once-counted** complete signed subtotal of all path pairs with any repeated innovation of positive density is \(1+O(e^{-cN})\). The actual equal-root subtotal is \(\operatorname{Tr}(|U'_N|^2)^m=1+O(e^{-c'N})\) by centered split rank-one mixing; such pairs have all innovations zero (all edges \((0,0)\)). Hence their removal leaves exponentially small signed nonidentical contribution in this union. For \(\epsilon>1\) the union is empty instead. No assumption about how often \(d_j=0\), or how many distinct \(d_j\) occur, is required.

The theorem controls an exact union among genuine diffuse-offset histories, including arbitrarily long affine modular displacement trajectories. It also covers any one preassigned Latin-square partition of the displacement edges, uniformly over that partition. It does **not** control a union over all possible partitions, or a union over different cyclic alignments. Intersections between the new edge-recurrence event and the previous vertex-recurrence event are not inferred merely from separate signed estimates; one could handle joint marks separately if their graph boundaries are exactly encoded. The full diffuse-vertex/diffuse-innovation canonical remainder remains open.
