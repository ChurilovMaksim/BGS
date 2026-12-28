# Dimension-free repair of arbitrary soft measurements and the native two-sided entropy-production floor

Let $\mathcal H=\mathbb C^N$. A finite POVM $E=(E_i)$ is any finite list of positive semidefinite effects with $\sum_i E_i=I$; zero effects are allowed. For two unrestricted POVMs $E,F$ and a unitary $W$, put
$$ p_{ij}(W)=N^{-1}\operatorname{Tr}(F_j W E_iW^*),\qquad r_i=N^{-1}\operatorname{Tr}E_i,\quad s_j=N^{-1}\operatorname{Tr}F_j. $$
This is a nonnegative joint probability law with row and column marginals $r,s$. Define the bidirectional collision deficit by
$$g(E,F;W)=1-\frac12\sum_{i,j}p_{ij}(W)^2(1/r_i+1/s_j),$$
where zero-mass row/column terms are zero. No commutation, projectivity, bounded number of outcomes, or regularity of their eigenvalues is assumed. The law is from the maximally mixed input, not a simultaneous quantum joint measurement of two incompatible effects.

**General repair theorem.** For any finite unweighted ensemble $\mathcal W$, write $d=\mathbb E_W g(E,F;W)$. There exist projective measurements $P=(P_i),Q=(Q_j)$ on the *same* $N$-dimensional Hilbert space, with the same outcome labels (including zero projections), independent of $W$, such that
$$\frac1N\sum_i\|E_i-P_i\|_1+\frac1N\sum_j\|F_j-Q_j\|_1\le 4d+4\sqrt{2d},\tag{1}$$
$$\sup_{W\in U(N)}\|p(E,F;W)-p(P,Q;W)\|_{\ell^1}\le4d+4\sqrt{2d},\tag{2}$$
and
$$g(P,Q;W)\le C_0 g(E,F;W)\quad\text{for every }W\in U(N),\tag{3}$$
with an absolute constant $C_0$ (one may take 72). This is a linear, not square-root, loss in the collision deficit.
In particular, arbitrarily many noncommuting soft outcomes cannot make the mean deficit tend to zero without simultaneous dimension-free proximity to genuine fixed projective measurements. This is an outcome-uniform quantitative statement; the projective measurements may depend on the input effects but do not depend on the unitary label. The upper bound need not be sharp for large d.

**Native corollary (dependent on independently audited ragged projective routing theorem).** For the precise ensemble, tower, base and broad box of `native_ragged_bidirectional_block_collision.md` (source SHA256 `be02e65ee9952ae0f8c3d3fc01c7461e7d0fef53c70b708e4466bb8878ce841d`, subject to independent review), every fixed $\epsilon>0$ admits $c_\epsilon>0$, finite $B,P$, and $N_0(\epsilon)$ such that if either POVM has $\max_i\operatorname{Tr}E_i/N\le 1-\epsilon$ or the corresponding $F$ bound, then
$$\mathbb E_l g(E,F;W_l)\ge c_\epsilon (\log N)^{-P}.$$
The same is true for each larger rectangle covered in a fixed positive proportion by disjoint sufficiently inflated native broad boxes. In addition the mean of the sum of the two conditional Shannon entropies in nats is at least twice the mean collision deficit, hence enjoys this lower bound. Labels and effects may vary with N and the chosen box; no assertion of a higher-tensor gap, canonical trace cancellation, zero-character spectral law or BGS universality follows. The general repair theorem does not depend on the native subgroup analysis and holds on arbitrary finite-dimensional Hilbert spaces.

## 1. Both measurement impurities are directly detected by the two conditional collision deficits

For positive $F_j$ and Hermitian $A$, Hilbert--Schmidt Cauchy--Schwarz on $F_j^{1/2}$ and $AF_j^{1/2}$ gives
$$ |\operatorname{Tr}(F_j A)|^2\le \operatorname{Tr}(F_j)\operatorname{Tr}(F_j A^2).$$
Thus, taking $A=W E_i W^*$ and summing j (ignore zero effects),
$$\sum_j \frac{p_{ij}^2}{s_j}\le N^{-1}\operatorname{Tr}(E_i^2).$$
Sum over i to get $C_{I|J}:=\sum_{ij}p_{ij}^2/s_j\le N^{-1}\sum_i\operatorname{Tr}E_i^2\le1$. Similarly $C_{J|I}\le N^{-1}\sum_j\operatorname{Tr}F_j^2\le1$. Define $\alpha_E=1-N^{-1}\sum_i\operatorname{Tr}E_i^2$, $\alpha_F$ likewise. They are nonnegative, independent of W and
$$\alpha_E+\alpha_F\le2g(E,F;W)$$
pointwise. In particular individually they are at most $2d$ even after averaging. This elementary implication uses both collision directions; one-sided deficit does not detect both impurities.

## 2. Self-contained finite-dimensional eigenvalue-selection/polar orthogonalization in total trace norm

This is a tracial matrix version of the established POVM orthogonalization problem; see M. de la Salle, *Orthogonalization of Positive Operator Valued Measures*, C. R. Math. 360 (2022), 549–560, DOI [10.5802/crmath.326](https://doi.org/10.5802/crmath.326), Theorem 2 and its finite proof, and arXiv:2103.14126v2, Theorem 1.2. We give the needed finite trace-norm inequality directly, without invoking an infinite-dimensional theorem. We do not claim priority for general POVM orthogonalization.

For one such $E$, list all positive eigenvalues $\lambda_a\in[0,1]$ of all the effects with multiplicities, each carrying its own outcome label and a chosen unit eigenvector $v_a$. If needed, append zero eigenvalues with arbitrary within-effect vectors; there are at least N nonzero slots counted with multiplicity because $\sum_a\lambda_a=N$ and each $\lambda_a\le1$. Choose the largest N eigenvalues, with any tie breaking, and denote their total $S$. Since the vector of weights $(\lambda_a)$ is a fractional choice of total weight N and entries in [0,1],
$$\sum_a\lambda_a^2\le S.$$
Indeed for the cutoff $t=\lambda_{(N)}$, subtract t from every coefficient and compare any fractional selection to the top-N characteristic vector; for each sign of $\lambda_a-t$ the termwise inequality has the correct direction. Since weights sum to N, the t terms cancel. Let $L=N-S\le N\alpha_E$.

Build the square $N\times N$ matrix $T$ of selected columns $\sqrt{\lambda_a}v_a$. Its $TT^*$ is the sum of the selected positive parts of all effects and is at most I. Therefore all singular values $\sigma_k\in[0,1]$, and $\|T\|_{HS}^2=S$. Take a full unitary polar completion $V$ of $T$, including arbitrary orthogonal completion on the null spaces. Then
$$\|T-V\|_{HS}^2=\sum_k(1-\sigma_k)^2\le\sum_k(1-\sigma_k^2)=L.$$
Group its orthonormal columns by the selected labels. If $T_i,V_i$ denote the corresponding rectangular column blocks, $P_i=V_iV_i^*$ are genuine orthogonal projectors summing to I. The rejected positive parts $R_i=E_i-T_iT_i^*$ satisfy $\sum_i\operatorname{Tr}R_i=L$. By Schatten Hölder,
$$\begin{aligned}
\sum_i\|E_i-P_i\|_1&\le L+\sum_i(\|T_i\|_{HS}+\|V_i\|_{HS})\|T_i-V_i\|_{HS}\\
&\le L+(\sqrt S+\sqrt N)\sqrt L\le L+2\sqrt{NL}.
\end{aligned}$$
This construction does not use a dilation, extra Hilbert space, rank lower bound, or number-of-effects factor. Thus $N^{-1}\sum_i\|E_i-P_i\|_1\le\alpha_E+2\sqrt{\alpha_E}$, and similarly for F. Adding and using $\alpha_E+\alpha_F\le2d$ gives an even stronger $2d+4\sqrt d$ bound; (1) is the stated looser convenient bound.

## 3. Total variation transfers without any minimum outcome mass

For any POVM $G=(G_j)$ and any Hermitian A, its Jordan decomposition gives $\sum_j|\operatorname{Tr}(G_j A)|\le\operatorname{Tr}|A|$. Apply first to the output POVM for each difference $W(E_i-P_i)W^*$, and then to the input PVM for the output effect differences $F_j-Q_j$. The resulting telescoping inequality is exactly (2); in particular marginal $\ell^1$ distances are bounded by the corresponding effect distances.

For any finite nonnegative row vector x, set $R(x)=\sum_j x_j^2/\sum_jx_j$, with value zero at a zero row. If totals $X=\sum x_j\ge Y=\sum y_j>0$, then
$$|R(x)-R(y)|\le \frac{\sum_j|x_j^2-y_j^2|}{X}+\sum_jy_j^2\,|1/X-1/Y|\le2\|x-y\|_1+|X-Y|\le3\|x-y\|_1.$$
The bound is automatic when Y=0, and otherwise swap x,y if needed. Summing rows and then columns gives the same 3-Lipschitz constant for g on the probability simplex in total $\ell^1$, zero masses included. Combining with (2) gives the weaker absolute difference bound $12d+12\sqrt{2d}$. It would be invalid to invoke ordinary uniform continuity of Shannon entropy for an unbounded outcome alphabet: no such entropy-continuity step is used.


## 3a. Linear collision transfer by amplitude-space deletion

The matching of good outcome cells makes it possible to avoid the square-root loss from total variation. In the construction of $P_i$, the selected $T_i$ columns obey
$$\sum_i\|(I-P_i)T_i\|_{HS}^2\le\sum_i\|T_i-V_i\|_{HS}^2\le L.$$
Since $E_i\ge T_iT_i^*$, we have $\sum_i\operatorname{Tr}(P_i E_i)\ge S-L=N-2L$. And since $\sqrt{E_i}\ge E_i$, the true square-root amplitudes satisfy the stronger near-orthogonality estimate
$$\sum_i\|\sqrt E_i-P_i\|_{HS}^2=2N-2\sum_i\operatorname{Tr}(P_i\sqrt E_i)\le4L\le4N\alpha_E.$$
There is a corresponding output estimate for $F,Q$.

For fixed W, work in the Hilbert space direct sum of Hilbert--Schmidt matrices indexed by outcome pairs, with squared norm divided by N. Its two unit vectors
$$A_{ij}=\sqrt{F_j}W\sqrt{E_i},\qquad B_{ij}=Q_j W P_i$$
have squared coordinate norms $p_{ij}(E,F;W)$ and $p_{ij}(P,Q;W)$. The exact identity
$$A_{ij}-B_{ij}=(\sqrt{F_j}-Q_j)W\sqrt{E_i}+Q_jW(\sqrt{E_i}-P_i)$$
and the POVM/PVM unity sums imply
$$\|A-B\|_{\oplus HS/N}\le2\sqrt{\alpha_F}+2\sqrt{\alpha_E}\le4\sqrt{g(E,F;W)}.$$
The last step uses $\alpha_E+\alpha_F\le2g$ from §1 and Cauchy--Schwarz. This is a joint-amplitude statement, not an estimate of individual entries divided by their possibly tiny marginals.

Mark a cell of the original soft probability table if $p_{ij}>r_i/2$ and $p_{ij}>s_j/2$. Such cells form a partial matching $M$: each row and column has at most one strict majority. Every unmarked cell pays at least $p_{ij}/2$ in $p_{ij}[(1-p_{ij}/r_i)+(1-p_{ij}/s_j)]$. Their total mass is consequently at most $4g$. Project the ambient direct-sum amplitude vectors onto the complement of this same matching. The projected $A$ norm is at most $2\sqrt g$, so the projected $B$ norm is at most $6\sqrt g$. Thus the mass of the rounded table outside $M$ is at most $36g$.

For any probability table of total one, not necessarily the original table, and any partial matching, write its unselected mass as u. For each matched row with mass R and selected entry b, the conditional collision loss on that row is at most $R-b^2/R\le2(R-b)$ (with zero rows contributing zero); for unmatched rows it is at most R. Summing rows gives $1-C_{J|I}\le2u$, and summing columns gives $1-C_{I|J}\le2u$. Since the rounded marginal ranks may change, it is essential that this works for arbitrary masses, not just for the original table. Hence $g(P,Q;W)\le2u\le72g(E,F;W)$. This proves (3) pointwise for the fixed, label-independent rounded PVMs. No change of ranks with W, or lower bound on outcome probabilities, was used.

## 4. Native corollary and sharp scope

Let the ragged projective theorem give $k_N=c_\epsilon(\log N)^{-P}$ at balance parameter $\epsilon/2$. Suppose the input E is balanced with parameter $\epsilon$; the argument for the other chart is identical. If $d$ is smaller than a fixed positive constant in terms of $\epsilon$, (1) implies every rounded $\operatorname{Tr}P_i/N\le1-\epsilon/2$, simultaneously even for unbounded list length. Zero projections may be discarded, leaving an actual projective measurement. Apply the ragged theorem. By (3), $k_N\le72d$. Hence $d\ge k_N/72$; no squaring of the logarithmic exponent is needed. If d was not small enough for balance transfer, its fixed lower bound already implies the same conclusion for all sufficiently large N. Finally $-\log u\ge1-u$ for $0<u\le1$ implies $H(I|J)+H(J|I)\ge 2g$ pointwise, with zero-probability summands omitted. No uniform entropy bound from a TV estimate has been assumed.

Both balance and two-sidedness matter: if the target has exactly one effect I, its forward conditional outcome is deterministic for every source; and genuinely projective near-giant $(N-1,1)$ partitions provide an $O(N^{-1})$ two-sided deficit even with arbitrary unitaries. Conversely a single soft uniform outcome split (e.g. effects I/2 and I/2) has constant impurity, hence cannot evade the two-sided floor. This is a general measurement-repair and actual native coarse-routing exclusion, not an estimate of the full two-copy operator or an evaluation of the canonical form factor.
