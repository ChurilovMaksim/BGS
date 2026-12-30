# Full actual lifted Kraus-word Choi frame bound at logarithmic time

Use the original actual lossless square-partition family of fixed Gevrey apertures from the synchronized scalar calibration theorem: $T_a=\mathcal M_a E_N$ are the original finite-Fourier base multiplier steps on the unchanged corrected packet lift, with its fixed adapted Hilbert norm, and $S=\sum_a T_a\otimes\bar T_a$. Regard the Hilbert tensor as the Hilbert--Schmidt operator space on the actual adapted one-copy packet Hilbert space $H$, so $S$ is the completely positive map $X\mapsto\sum_a T_a X T_a^*$, with adjoints on that Hilbert space. The just-established exact scalar calibration gives a simple dominant eigenvalue $\lambda_N=1+O(e^{-cN})>0$, a rank-one projector $P_\lambda$, bounded projector norm, and complementary power estimate $C N^{.3}\rho_0^s$ for a fixed $\rho_0<1$. Its exact physical outer-band compression differs from the rank-one depolarizing projection by $O(h\log N)$ in Hilbert--Schmidt induced operator norm, $h=N^{-1}$. The original sector and all optional nontrivial graded sectors retain their exact definitions.

**Theorem.** For every sufficiently large fixed $C_1$, uniformly at integer word lengths $C_1\log N\le r\le 2N$, let
$$
   T_w=T_{a_{r-1}}\cdots T_{a_0},\qquad
   V_r:\ell^2(\mathcal A^r)\longrightarrow {\rm HS}(H),\quad
                    V_r e_w=\operatorname{vec}(T_w).
$$
Here $\operatorname{vec}$ is the Hilbert--Schmidt vectorization and all operators $T_w$ are nuclear. Then
$$
                         \|V_r V_r^*\|\le C/N .               \tag{1}
$$
The same bound holds for every fixed nontrivial graded sector word family from the exact grading, with its corresponding adapted one-copy Hilbert space. This is a bound on the **full original lifted Choi frame**, not just the physical guiding channel or a finite-dimensional compression of it. It is not a bound on a coherent sum of the $T_w$'s.

## 1. Positive scalar eigenvectors and their physical compressions

Since $S/\lambda_N$ is a positive CP map on the Hilbert--Schmidt space and its powers converge in operator norm to $P_\lambda$, that projector is positive (the cone of positive Hilbert--Schmidt operators is closed). Its adjoint is positive as well, either by the adjoint Kraus maps or by duality. There exist positive nonzero Hilbert--Schmidt operators $R,L$ on $H$ such that
$$
    P_\lambda(X)=\langle L,X\rangle_{\rm HS}R,\quad
      \langle L,R\rangle_{\rm HS}=1,\qquad
       S(R)=\lambda_N R,\quad S^*(L)=\lambda_N L .            \tag{2}
$$
Indeed choose a positive Hilbert--Schmidt input with nonzero image under the nonzero positive rank-one projector (positive inputs linearly span the Hilbert--Schmidt space), giving a positive range vector; the remaining bounded linear functional is positive by the output positivity and has a positive Hilbert--Schmidt Riesz representative, by testing all positive rank-one operators. The normalization follows from idempotency. No trace-class assumption on these eigenvectors is needed for the argument below.

Let $\Pi$ be the original actual unmarked one-copy outer projector, $J_\Pi:\mathbb C^N\to\operatorname{ran}\Pi$ its uniformly bounded inverse identification and $C|_{\operatorname{ran}\Pi}$ its identification, with $C J_\Pi=I$ and $J_\Pi C\Pi=\Pi$. The exact tensor outer projector acts on $X$ as $\Pi X\Pi^*$. Under the physical identification, the outer compression of $P_\lambda$ is the rank-one map
$$
             Y\longmapsto \operatorname{Tr}(L_oY)R_o,\qquad
                L_o=J_\Pi^*LJ_\Pi,\quad R_o=C\Pi R\Pi^*C^* .
$$
Both matrices are positive. This map is within $\delta=C h\log N$ of physical depolarization $D_N(Y)=\operatorname{Tr}(Y)I/N$ in Hilbert--Schmidt induced norm by the actual scalar calibration. In particular it is nonzero. Rescale $L,R$ reciprocally, preserving (2), so that $\operatorname{Tr}(L_o)=N$. Applying the compressed map comparison to $I/\sqrt N$ gives
$$
            \|R_o-I/N\|_{\rm HS}\le\delta/\sqrt N,\qquad
            |\operatorname{Tr}R_o-1|\le\delta.
$$
Applying the adjoint comparison to $I/\sqrt N$ gives
$\|(\operatorname{Tr}R_o)L_o-I\|_{\rm HS}\le\delta\sqrt N$.
As $\delta\sqrt N=o(1)$, we obtain
$$
            \|R_o\|_{\rm op}\le C/N,\quad
            \|L_o\|_{\rm op}\le C,\quad
            \|\Pi R\Pi^*\|_{\rm op}\le C/N,\quad
            \|\Pi^*L\Pi\|_{\rm op}\le C.                      \tag{3}
$$
The last two inequalities follow by the bounded physical identification and its inverse, e.g. $\Pi R\Pi^*=J_\Pi R_o J_\Pi^*$ and $\Pi^*L\Pi=(C\Pi)^*L_o C\Pi$.

## 2. Positivity on the bare orthogonal blocks extends the operator bounds to the full packet space

Let $P_b=JC$ be the bare vacuum projector, orthogonal in the original adapted norm, and $Q_b=I-P_b$. It commutes with the central $B_a\otimes I$. The exact original unmarked operator is a tiny fixed perturbation of its bare tensor operator; the latter has zero cross blocks and complementary norm at most .3. By the fixed contour and bare perturbation estimate the difference $\|\Pi-P_b\|$ is tiny uniformly for large $N$ (the same margin as in the actual graded/marked adapted-space proofs). For clarity the actual marked one-step estimate on the fixed spare output radius gives
$$
                 T_a=(B_a\otimes I)E_N+O(N^{-1/2})
$$
in the adapted same-space norm. The square partition and coherent comparison give $\sum_a B_a^*B_a,\sum_a B_a B_a^*\le(1+Ch)I$. It follows that the row and column norms of the inner family $\{Q_b T_a Q_b\}_a$ are both $\le .4$ for all sufficiently large $N$, and the row and column norms of either cross family $\{Q_b T_a P_b\}_a,\{P_b T_a Q_b\}_a$ are bounded by a fixed small constant (in fact tiny plus $O(N^{-1/2})$). To see this without an aperture-count loss in the bare comparison, for any fixed central commuting bare projections write the corresponding common block of $E_N$ first. Its products with the guiding matrices have either column norm bounded by $\|E_{\rm block}\|\sqrt{\|\sum B_a^* B_a\|}$ or row norm bounded by $\|E_{\rm block}\|\sqrt{\|\sum B_a B_a^*\|}$, using the positive order inequality. The fixed-family difference contributes $O(\sqrt{|\mathcal A|}N^{-1/2})$, negligible for the fixed alphabet. Identical reasoning applies to the adjoint family.

Write $r_{00}=\|P_bRP_b\|$, $r_{11}=\|Q_bRQ_b\|$. Positivity of $R$ gives $\|P_b R Q_b\|\le\sqrt{r_{00}r_{11}}$ by Cauchy--Schwarz in the positive quadratic form; equivalently the positive square-root factors give the same bound. Set $a$ equal to the row norm of $\{Q_bT_aP_b\}$, $b$ equal to that of $\{Q_bT_aQ_b\}$ (so $b\le.4$). Compress the positive eigen-equation in (2) to $Q_b$, expand $P_b+Q_b$ on both sides of $R$, and apply the row/column inequality to each cross term. Its operator norm gives
$$
 \lambda_N r_{11}\le a^2 r_{00}
             +2ab\sqrt{r_{00}r_{11}}+b^2r_{11}
                   =(a\sqrt{r_{00}}+b\sqrt{r_{11}})^2 .
$$
This follows, for example, by expressing each sum as the block row of the first factor, then the block diagonal with the common block of $R$, then the adjoint row of the second factor. Since $\sqrt{\lambda_N}>.9$ for large $N$, we have $r_{11}\le (a/(.9-.4))^2 r_{00}$, a fixed multiple (indeed very small multiple) of $r_{00}$. The full positive block matrix satisfies $\|R\|\le r_{00}+r_{11}+2\sqrt{r_{00}r_{11}}$, hence $\|R\|\le C r_{00}$, with a constant that may be taken close to one since $a$ is tiny. By (3) and $\|\Pi-P_b\|$ tiny,
$$
 r_{00}\le\|\Pi R\Pi^*\|+
         \|P_b R P_b-\Pi R\Pi^*\|
      \le C/N + C'\|\Pi-P_b\|\|R\|.
$$
The comparison uses only bounded projections. Absorb the last term using the preceding full-block bound and the original fixed small perturbation margin. This proves $\|R\|\le C/N$. The same proof for the positive adjoint equation $\sum T_a^* L T_a=\lambda_N L$ uses the column norms of the original cross/inner families, the second comparison in (3), and gives $\|L\|\le C$. Thus the potentially infinite-dimensional lifted stationary matrix and functional satisfy the full operator bounds
$$
                            \|R\|\|L\|\le C/N .              \tag{4}
$$
No trace of these operators, or unproved upper bound on the number of transverse modes, was used.

## 3. Exact Hilbert--Schmidt reshuffling, including the negligible complementary sector

The unnormalized Choi frame of $S^r$ is precisely $V_rV_r^*=\sum_w|\operatorname{vec}T_w\rangle\langle\operatorname{vec}T_w|$. For the actual infinite-dimensional separable adapted packet space, the required reshuffling is an isometry of Hilbert--Schmidt operator space on $H\otimes\bar H$: in a fixed orthonormal basis merely permute the two middle indices of the square-summable four-index matrix (with the specified conjugate-space convention). In particular it turns the superoperator tensor $T\otimes\bar T$ into $|\operatorname{vec}T\rangle\langle\operatorname{vec}T|$ for each Hilbert--Schmidt $T$, and turns the rank-one superoperator $X\mapsto\operatorname{Tr}(LX)R$ into $R\otimes\bar L$ in the Choi index convention. Both identities follow by matching matrix entries on finite basis truncations and then by Hilbert--Schmidt convergence. Each word step is nuclear, so $S^r$ for finite $r\ge1$ is nuclear and therefore HS on the doubled packet Hilbert space. The stationary rank-one superoperator is also HS. These reshuffles are thus well-defined even before knowing whether the positive eigenvectors $R,L$ themselves are trace class. Their tensor has operator norm (4).

The actual spectral calibration and nuclear bound for one synchronized step show
$$
 \|S^r-\lambda_N^rP_\lambda\|_1
 \le \|S\|_1\,\|S^{r-1}(I-P_\lambda)\|
                  \le C N^{2.3}\rho_0^{r}
$$
after adjusting a fixed $\rho_0^{-1}$ factor. Take $r\ge C_1\log N$ so large that this is $O(N^{-2})$. Its HS reshuffle then has operator norm at most $O(N^{-2})$. For $r\le2N$, the exact exponential scalar calibration gives $|\lambda_N|^r\le2$. The stationary reshuffle bound (4) plus the negligible remainder proves (1).

In a nontrivial graded sector the complete partition marked column norm is at most .25, as in the exact graded trace theorem (the proof uses the square partition and not its ordinary sum). One step's total squared HS norms are $O(N)$ since the alphabet is fixed, each step has nuclear norm $O(N)$, and bounded operator norm. Propagating the whole HS stack by the actual column gives $\sum_w\|T_{w,e}\|_{\rm HS}^2\le C N(.25)^{2(r-1)}$. Its Choi frame operator norm is at most this total, yielding (1) on sufficiently large logarithmic blocks in these sectors as well.

The result controls simultaneous tensor products of arbitrary many independent lifted word frames by their operator norm rather than the sum of individual word operator norms. It is an estimate on measured histories only: it neither controls their unmarked coherent sum nor identifies the full pair-form factor, and no new physical averaging is introduced.
