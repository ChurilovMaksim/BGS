# Complete angular-band recurrence of the literal adjoint forced by a vanishing unit void

Let $U=U_N$ be the actual zero-characteristic unitary on the fixed 41-power tower at the literal coupling, $Q=\operatorname{Ad}U$ acting unitarily on $M_N(\mathbb C)$ with normalized matrix HS inner product, and $p_m=\operatorname{Tr}U^m$ (signed powers). Write the eigenphases as $e^{2\pi i u_i/N}$ on the unfolded circle of length $N$, with cyclic gaps $d_i$. Put
$$
H=N^{-1}\sum_i(d_i-1)_+,\qquad M=NH=\tfrac12\sum_i|d_i-1|.
$$
All statements below are exact finite implications for this spectrum, without randomized Hamiltonians or a substitute spectrum. The unit-origin randomness only enters the exact identity defining $H$.

For a real width $2\le R\le N/4$, let $\Pi_R$ be the complete spectral projector of $Q$ onto eigenphases of shortest unfolded angular distance at most $R$ from zero. It includes the diagonal with multiplicity and all genuinely close off-diagonal pairs. Write $D_R=\operatorname{Tr}_{M_N}\Pi_R$, where the superoperator trace and HS norm are unnormalized.

**Theorem.** For all integers $q$, set $L=\lceil R\rceil+2$. Then
$$
\begin{split}
|D_R-2NR|&\le 5N+8ML+M^2,\\
\|(Q^{qN}-I)\Pi_R\|_{\mathrm{HS}(M_N)}^2
 &\le 12\pi |q| M L(L+1)+8M(2L+1)+4M^2.
\end{split}\tag{1}
$$
In particular, on any subsequence with $H=o(N^{-1/3})$ choose
$$
R\to\infty,\quad R=o(N),\quad NH^2/R\to0,\quad RH\to0
$$
(which is possible by $NH^3\to0$). Then
$$
D_R=(2+o(1))NR,\quad
D_R^{-1}\|(Q^{qN}-I)\Pi_R\|_{\mathrm{HS}(M_N)}^2=o(1),\quad
D_R^{-1}\operatorname{Tr}_{M_N}(Q^{qN}\Pi_R)\to1.           \tag{2}
$$
The bounds hold uniformly for $|q|\le Q_N$ if also $Q_N RH\to0$. At the canonical critical void $H=O(N^{-1/2})$, the choice $R=N^{1/4}$ gives relative squared recurrence error $O_q(N^{-1/4})$. More generally, an order-one relative angular recurrence defect at a chosen $R$ implies a lower bound through all three terms $RH,H,NH^2/R$; at $R=N^{1/3}$ it forces $H\gg N^{-1/3}$. This is an actual necessary condition for a small true void, not a proof of such a defect.

**1. Complete band rank.** Partition the unfolded circle into $N$ half-open unit cells with a common shift. Averaging the number of empty cells over a uniformly shifted partition gives $NH=M$ by the unit-void identity, so there is a partition with $h\le M$ holes. Retain one point from each occupied cell, calling these the good points. The other $h$ points are bad because the total point count is $N$. Multiplicities are allowed: repeated labels in one cell are treated in the same way. All pair counts below are ordered.

Associate the original $N$ unit cells with the $N$ reference grid sites at their left endpoints. For an ordered pair of good points its circular distance differs from that of the corresponding sites by less than one (the signed displacement difference of their within-cell coordinates is less than one). With at most $h$ missing sites, removing these sites from the reference band count at radius $R-1$ deletes at most $2h(2L+1)$ pairs. The full reference site count at either radius $R\pm1$, in the stipulated range, differs from $2NR$ by at most $3N$. The good-good count thus lies between $2NR-3N-2h(2L+1)$ and $2NR+3N$. Each bad point has at most $2L+1$ good partners within circular distance $R$ (one per intersecting cell), hence bad-good and good-bad pairs contribute at most $2h(2L+1)$, and bad-bad at most $h^2$. These bounds imply the first inequality in (1), with slack: $2h(2L+1)\le8ML$.

**2. Uniform recurrence budget on all close pairs.** The cyclic good list $v_a$, of length $N-h$, has gaps $g_a=v_{a+1}-v_a$ with the full circle lift. Removing one label of the original cyclic list replaces two adjacent gaps $x,y$ by $x+y$; its increase of $\sum |d_i-1|$ is at most one by the triangle inequality. Repeating (all retained lists are nonempty) gives
$$
G:=\sum_a|g_a-1|\le2M+h\le3M.                         \tag{3}
$$
For $1\le k\le L$, let $S_{a,k}=\sum_{j=0}^{k-1}(g_{a+j}-1)$ with cyclic indices. When $k$ is at most the length of the list, use the cyclic lift, including the full wrap if necessary; for larger $k$ the same sum is defined by repetition and is only an overcount in the inequality below. Since $qk$ is integral,
$$
|e^{2\pi i q(v_{a+k}-v_a)}-1|^2
 \le 4\pi |q|\,|S_{a,k}|
 \le 4\pi |q|\sum_{j=0}^{k-1}|g_{a+j}-1|.
$$
Here $|e^{ix}-1|^2\le2|x|$ for all real $x$, by the two bounds $|e^{ix}-1|\le\min(2,|x|)$. Summing over $a$ gives $4\pi |q|kG$. A good-good pair at circular distance at most $R$ is either diagonal (zero recurrence defect) or lies in a directed arc of length at most $R$ in one of the two orientations. The arc meets at most $\lceil R\rceil+2=L$ cells, hence traverses at most $L$ good labels. Summing both orientations over $k=1,\ldots,L$, allowing overcount, gives at most $4\pi |q|G L(L+1)$. The remaining bad pairs each cost at most four, giving the second inequality in (1).

In an eigenbasis of $U$, the normalized matrix units diagonalize $Q$ with eigenvalues $e^{2\pi i(u_i-u_j)/N}$, so the angular selection and squared recurrence sums above are precisely the superoperator rank and HS quantity stated. There is no assumption on the associated eigenvectors. Taking the trace and applying Cauchy--Schwarz on the projector range bounds the absolute relative trace discrepancy by the square root of the relative squared recurrence error. In fact the projector is adjoint-symmetric in the pair indices, and the trace is real, so the exact relative trace discrepancy is **half** the relative squared recurrence error. This proves (2). All errors are deterministic; the common shift used to select a partition is not an ensemble average of the quantum map.

**3. The actual chronological, physical Weyl readout.** Let $\{W_l:l\bmod N\}$ denote the literal ordinary orthonormal Weyl basis, not winding holonomies or independent Weyl marks. The following identity is exact in that basis:
$$
\frac{\sum_l\|(Q^{qN}-I)\Pi_R W_l\|_{2,N}^2}
{\sum_l\|\Pi_R W_l\|_{2,N}^2}
=D_R^{-1}\|(Q^{qN}-I)\Pi_R\|_{\mathrm{HS}(M_N)}^2.     \tag{4}
$$
Thus (2) is actual relative recurrence of the entire physically filtered Weyl ensemble, at integer Heisenberg clocks. It is not a bound for unfiltered $W_l$, nor for any selected individual $l$.

For the equivalent fully chronological scalar readout, fix an even nonnegative Lipschitz function $f$ supported in $[-1,1]$, not identically zero, and set $F_R(Q)=f(N\arg Q/(2\pi R))$ by signed principal angles (the support avoids the branch cut). In addition to (1), the same partition comparison yields
$$
\operatorname{Tr}_{M_N}F_R(Q)=NR\int_{\mathbb R} f(x)\,dx
                +O_f(N+ML+M^2).                       \tag{5}
$$
Indeed the reference grid sum is $N\sum_{k\in\mathbb Z} f(k/R)$, whose Riemann error is $O_f(N)$. Good-good arguments differ from the signed reference arguments by at most $1/R$ on their shared support (or its $1/R$ enlargement). At most $N(2L+1)$ reference pairs can occur in that union. The Lipschitz error is $O_f(N)$; removing missing reference sites and adding bad pairs costs $O_f(ML+M^2)$. The same proof includes multiplicities. In particular (2) gives the chronological recurrence
$$
\frac{\operatorname{Tr}_{M_N}(Q^{qN}F_R(Q))}
{\operatorname{Tr}_{M_N} F_R(Q)}\longrightarrow1 ,
$$
with absolute error at most a constant times $|q|RH+H+NH^2/R$ in this corridor. This follows by even pair symmetry and the bound $\|f\|_\infty$ times the squared recurrence error (1), divided by twice (5).

When $f$ is smooth, use $\widehat f(\xi)=\int f(x)e^{-2\pi i\xi x}dx$. Its exact periodic Fourier coefficients in the physical angle are $(R/N)\widehat f(mR/N)$. Since $\operatorname{Tr}_{M_N} Q^s=|p_s|^2$ for signed integer $s$, the recurrence is equivalently
$$
\frac{\sum_{m\in\mathbb Z}\widehat f(mR/N)|p_{qN+m}|^2}
{\sum_{m\in\mathbb Z}\widehat f(mR/N)|p_m|^2}\to1.      \tag{6}
$$
All series are absolutely convergent at each $N$, with the original physical traces at the indicated clocks. The bandwidth is $N/R$. For $f=\varphi*\widetilde\varphi$ with a fixed even nonnegative smooth $\varphi$ supported in $[-1/2,1/2]$, $\widehat f=|\widehat\varphi|^2$ is nonnegative, so both sides are positive weighted complete integer-carrier energies. This is a relative recurrence of the *whole angularly filtered adjoint*, stronger at the physical operator level than a lower bound on one absolute carrier trace. It exploits the additional pair-rank asymptotic and measures a positive squared operator defect.

**4. Actual remaining premise.** TRACE2284 supplies unit-void Bragg prediction; the multi-carrier convolution companion gives the hard-band complex phase algebra at the same $o(N^{-1/3})$ threshold. Equations (1)–(6) distinguish the operator angular recurrence from the latter scalar constraints. Neither the established native pressure-prefix bounds nor the finite winding holonomy identities bound (4) away from zero at a Heisenberg clock. The genuine winding covariance transforms a fixed label by exponentially growing $B^{qN}$, outside the known polynomial-winding comparison corridor. A proven positive defect for (4) or (6) at $R=N^{1/3}$ would exclude $H=o(N^{-1/3})$ and, in particular, critical-sized void $O(N^{-1/2})$; no such defect, positive dimension-independent void, complete canonical plateau, or Sine law is asserted.
