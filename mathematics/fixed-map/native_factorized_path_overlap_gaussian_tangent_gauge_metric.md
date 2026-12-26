# Gaussian factorized path overlap and unitary tangent gauge metric

**Registry:** BGS-TRACE-1383.

## Gaussian overlap and the gauge metric on factorized paths

Let $M=M_N$ be the unitary bare step in the actual generator basis, $P_{ij}=|M_{ij}|^2$, and $\|P|_{\mathbf1^\perp}\|\le\rho<1$. For a cyclic rooted word $\mathbf i$ of length $m$, put $W(M)_{\mathbf i}=\prod_{r\bmod m}M_{i_r i_{r+1}}$. We use the normalized Hilbert--Schmidt matrix norm $\|\cdot\|_{2,N}$ and the diagonal inner product $\langle a,b\rangle_\pi=N^{-1}\sum_i\overline{a_i}b_i$. This subsection concerns overlap of the full *factorized path tensors*; their coherent scalar sum is a different observable.

Let $B=B^*$ satisfy $\|B\|_{\rm op}\le B_0$, with fixed $B_0$, and $V_s=e^{isB}M$. Define $$\mu=\operatorname{tr}_N B,\quad B_c=B-\mu I,\quad
 a=\operatorname{diag}B_c,\qquad b=\operatorname{diag}(M^*B_cM),\qquad
 h=(I-P|_{\mathbf1^\perp})^{-1}a.$$ Here the diagonal of a matrix is read as a vector, and $D_h=\operatorname{diag}(h)$ denotes the associated matrix. All $a,b,h$ are real and centered.

::: proposition
There exist fixed $s_0>0$ and $q<1$ such that, uniformly for real $|s|\le s_0$, bounded $B$ as above, and $m\asymp N$, $$\begin{gathered}
 \langle W(V_s),W(M)\rangle=
 \exp\!\left(-im\mu s-\frac12m v_N(B)s^2+O(m|s|^3)\right)+O(Nq^m),\\
 v_N(B)=\|B_c-D_h+MD_hM^*\|_{2,N}^2 .
 \end{gathered}$$ The tangent variance is comparable to the quotient metric $$\operatorname{dist}_{2,N}(B_c,\mathfrak G_M)^2
 \le v_N(B)\le C_\rho
       \operatorname{dist}_{2,N}(B_c,\mathfrak G_M)^2,
 \quad
 \mathfrak G_M=\{D-MDM^*:D\text{ real diagonal}\}.$$ In particular it vanishes exactly on scalar and diagonal-conjugation tangent directions. For bounded real $u$ and $s=u/\sqrt m$, $$\inf_{|\omega|=1}\|W(M)-\omega W(V_s)\|_{\ell^2}^2
 =2(1-e^{-v_N(B)u^2/2})+o(1).$$
:::

::: proof
*Proof.* The mixed transfer $K(s)=M\odot\overline{V_s}$ has analytic extension $K(s)_{ij}=M_{ij}(e^{-is\bar B}\bar M)_{ij}$. Row and column Cauchy--Schwarz followed by Schur's test gives $\|K(s)-P\|\le C|s|$ uniformly on a fixed small complex disc. On fixed disjoint contours isolating the scalar eigenvalue $1$ of $P$ and its centered spectrum, the resolvent is uniformly bounded by the centered norm gap. Hence $K(s)$ has one simple analytic eigenvalue $\lambda(s)$ near one and all remaining eigenvalues in a fixed disc $|z|<q<1$. Its principal logarithm is uniformly bounded on a fixed smaller disc. Exact cyclic expansion gives $$\langle W(V_s),W(M)\rangle=\operatorname{Tr}K(s)^m
 =\lambda(s)^m+O(Nq^m).$$ This is an algebraic trace identity, with no normality requirement. For the derivatives, the entrywise formulas are $K'_{ij}(0)=-iM_{ij}\overline{(BM)_{ij}}$ and $K''_{ij}(0)=-M_{ij}\overline{(B^2M)_{ij}}$. The first derivative row sums are $-iB_{ii}$, and column sums $-i(M^*BM)_{jj}$. The second derivative total sum divided by $N$ equals $-\operatorname{tr}_N B^2$. For $e=N^{-1/2}\mathbf1$, the normalized right eigenvector derivative is $-iD_he$, and the left eigenvector at zero is $e^*$. Consequently $$\lambda'(0)=-i\mu,\qquad
 \lambda''(0)=-\operatorname{tr}_NB^2-2\langle b,h\rangle_\pi,
 \qquad
 -(\log\lambda)''(0)=\|B_c\|_{2,N}^2+2\langle b,h\rangle_\pi .$$ Because $(I-P)h=a$, the squared norm of $D_h-MD_hM^*$ is $2\langle a,h\rangle_\pi$, and its inner product with $B_c$ is $\langle a-b,h\rangle_\pi$. This gives the stated squared residual expression for $v_N(B)$. Cauchy's estimate gives the uniform cubic remainder for $\log\lambda$.

For any other real centered $d$, the matrix residual $G=B_c-D_d+MD_dM^*$ has diagonal $a-(I-P)d$. The gap therefore gives $\|h-d\|_\pi\le(1-\rho)^{-1}\|G\|_{2,N}$. The residual at $h$ has norm at most $\|G\|_{2,N}+2\|h-d\|_\pi$, which proves the upper metric bound after taking the infimum; the lower bound is immediate. Scalar diagonal gauges make no difference, and $\mathfrak G_M$ is closed.

For real small $s$, $P_s=|V_s|^2$ is bistochastic and $\|P_s-P\|\le2\|V_s-M\|_{\rm op}$, by the same row/column argument. Its centered gap persists uniformly, so $\|W(V_s)\|_{\ell^2}^2=\operatorname{Tr}P_s^m=1+O(Nq_1^m)$ for a fixed $q_1<1$. Apply the exact phase-optimized distance formula and the Taylor law at $s=u/\sqrt m$. ◻
:::

An actual spectral phase perturbation is a distinguished direction in the quotient. For $Z=e^{iNtA_N}$, let $H=H^*$ commute with $U=ZM$, and put $B=Z^*HZ$. Then $ZV_s=e^{isH}U$ shifts the actual eigenangles in a common joint eigenbasis, and $M^*BM=H$. Thus $a=b$, so $B_c$ is orthogonal to every $D-MDM^*$; its quotient distance equals $\|H-\operatorname{tr}_N(H)I\|_{2,N}$. Nontrivial bounded spectral directions with nonvanishing centered variance yield a nondegenerate path-overlap crossover at $m^{-1/2}$. For diagonal $B$, the same tangent formula reduces to the stationary Markov integrated covariance: $b=P^Ta$ and the residual equals $MD_hM^*-\operatorname{diag}(Ph)$, of squared norm $\|h\|_\pi^2-\|Ph\|_\pi^2$. Neither conclusion evaluates the unmarked coherent trace sum.
