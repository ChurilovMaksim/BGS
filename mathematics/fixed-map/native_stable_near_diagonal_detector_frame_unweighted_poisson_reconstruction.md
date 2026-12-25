# Stable near-diagonal detector frame and exact unweighted Poisson reconstruction

**Registry:** BGS-TRACE-1381.

## Stable near-diagonal probes for exact unweighted Poisson reconstruction {#sec:stable-detector-poisson-reconstruction}

The weight in the compressed Poisson measure of Section [\[sec:all-frequency-unmarked-poisson\]](#sec:all-frequency-unmarked-poisson){reference-type="ref" reference="sec:all-frequency-unmarked-poisson"} can be removed in an exact reconstruction using small rotations of a gapped diagonal detector. This removes the need for lower bounds on individual Floquet-eigenvector overlap weights without changing the original physical unitary. It uses compressed dephased resolvents, not just scalar dephased traces.

::: theorem
[]{#thm:stable-near-diagonal-detector-frame label="thm:stable-near-diagonal-detector-frame"} Let $Q=\operatorname{Ad}U$ on normalized Hilbert--Schmidt space $\mathcal H=\operatorname{End}(\mathbb C^N)$, $N\geq2$, and $D$ be diagonal projection in one orthonormal basis, with $\|DQD|_0\|\leq\rho<1$ on traceless space $\mathcal H_0$. Put $D_0=D-\Pi_{\rm sc}$, where $\Pi_{\rm sc}$ projects onto scalars, and $E=I-D$. Choose $0<\theta_0<(1-\rho)/32$. Let $H=V H_*V^*$, with $V$ Haar unitary and $H_*$ a diagonal sign involution having sign multiplicities as equal as possible and trace $q\in\{0,1\}$. Independently let $s=\pm1$ be symmetric and define $$R=\cos\theta_0 I+i s\sin\theta_0 H,\qquad
 D_R=\operatorname{Ad}R\,D\,\operatorname{Ad}R^*,
 \qquad D_{R,0}=D_R-\Pi_{\rm sc}.$$ Every detector has $\|D_R QD_R|_0\|\leq\rho'<1$ with a uniform constant depending only on $\rho$. There are $a_N,b_N\geq0$ with $$\mathbb E_R D_{R,0}=a_ND_0+b_NE,\qquad a_N+Nb_N=1,\qquad
       \frac{2\sin^2\theta_0\cos^2\theta_0}{N}\leq b_N\leq\frac1N .
 \label{eq:near-diagonal-isotropic-detector-average}$$ In particular a mixture with the original detector gives a lower frame bound $c_\rho I_{\mathcal H_0}/N$.
:::

::: proof
*Proof.* Since $H^2=I$, $R$ is unitary and $\|R-I\|\leq\theta_0$. On Hilbert--Schmidt space $\|\operatorname{Ad}R-I\|\leq2\theta_0$, hence $\|D_R-D\|\leq4\theta_0$ and $\|D_R QD_R-DQD\|\leq8\theta_0$. This proves stability of the centered gap.

The distribution of $R$ is invariant under unitary conjugation, and the normalizer of the diagonal algebra preserves $D$. Hence the averaged projection on traceless space commutes with the diagonal torus and permutations. The off-diagonal matrix units have distinct nontrivial torus characters and permutations are transitive on them, so the average is scalar $b_N$ there; on the centered diagonal space the permutation commutant acts as a scalar $a_N$. The two subspaces have no cross terms by their distinct torus characters. Positivity and the trace $N-1$ of the averaged projection give $a_N,b_N\geq0$ and $a_N+Nb_N=1$.

For an off-diagonal matrix $X$, use the exact expansion $$R^*XR=\cos^2\theta_0 X+\sin^2\theta_0 H XH+
              i s\sin\theta_0\cos\theta_0[X,H].$$ Averaging the squared norm of its diagonal projection in the sign $s$ removes the even/odd cross term, giving $$\mathbb E_R\|D_RX\|_{2,N}^2
 \geq\sin^2\theta_0\cos^2\theta_0\,
                         \mathbb E_H\|D[X,H]\|_{2,N}^2 .$$ The Haar-conjugate traceless matrix $H-(q/N)I$ has ordinary Hilbert--Schmidt square $N-q^2/N$. Its covariance commutes with the irreducible conjugation representation on traceless complex matrices, hence is scalar there. One can see irreducibility directly: torus averaging extracts a nonzero off-diagonal matrix unit from any invariant subspace containing an off-diagonal entry; if it contains only diagonals, a two-coordinate rotation of a nonconstant diagonal member produces an off-diagonal entry. Permutations and a further two-coordinate rotation and averaging supply all off-diagonal units and all diagonal differences. The covariance therefore has scalar $(N-q^2/N)/(N^2-1)=c_N\geq1/N$, so in particular $\mathbb E|H_{ij}|^2=c_N$ for $i\ne j$.

In the entry $[X,H]_{ii}=\sum_{j\ne i}(X_{ij}H_{ji}-H_{ij}X_{ji})$, the $2(N-1)$ terms have distinct diagonal-torus characters for fixed $i$; hence their distinct cross covariances vanish. Summing their mean squares gives $\mathbb E\|D[X,H]\|_{2,N}^2=2c_N\|X\|_{2,N}^2$. Since $\mathbb E_R\|D_RX\|_{2,N}^2=b_N\|X\|_{2,N}^2$, the claimed lower bound on $b_N$ follows. Its upper bound follows from $a_N\geq0$. ◻
:::

::: theorem
[]{#thm:stable-detector-unweighted-reconstruction label="thm:stable-detector-unweighted-reconstruction"} In the hypotheses of Theorem [\[thm:stable-near-diagonal-detector-frame\]](#thm:stable-near-diagonal-detector-frame){reference-type="ref" reference="thm:stable-near-diagonal-detector-frame"}, put $$\begin{gathered}
 F_R=(D_R+w(I-D_R))Q,\qquad
 \epsilon=1-w,\quad 0\leq w<1,\quad |z|=1,\\
 G_R=D_{R,0}(I-zF_R|_0)^{-1}D_{R,0}.
 \end{gathered}$$ The ordinary response $G_R$ is viewed on the centered diagonal range, and unrotated $G_D$ is defined likewise. From $G_R$ one obtains the true compressed unmarked Poisson operator by $$\begin{split}
 K_R&=I-(\epsilon G_R+wI)^{-1},\\
 C_R&=I+(w/\epsilon)(K_R+K_R^*)
       =D_{R,0}\mathcal P_w(zQ)D_{R,0},\\
 \mathcal P_w(zQ)&=(1-w^2)(I-wzQ)^{-*}(I-wzQ)^{-1}.
 \end{split}
 \label{eq:stable-compressed-poisson-readout}$$ The compressed readout $G_R\mapsto C_R$ is Lipschitz in operator norm with a constant independent of $R,w,z,N$, whenever the input error multiplied by $\epsilon$ is sufficiently small (depending only on $\rho$). Let $T_R=\operatorname{Tr}C_R$, $T_D$ the unrotated readout and $T_{\rm full}=\operatorname{Tr}_{\mathcal H_0}\mathcal P_w(zQ)$. Then $$T_{\rm full}(z,w)=T_D(z,w)+
           b_N^{-1}\big[\mathbb E_R T_R(z,w)-a_NT_D(z,w)\big].
 \label{eq:stable-full-poisson-trace-reconstruction}$$
:::

::: proof
*Proof.* The all-frequency comparison theorem applies to each detector with uniform constants by stability. In particular $K_R=\epsilon zD_{R,0}Q(I-wzQ)^{-1}D_{R,0}$ on the centered diagonal range has norm at most $\rho_1<1$. The exact Abel factorization gives $$G_R=(I+(w/\epsilon)K_R)(I-K_R)^{-1},$$ equivalently $\epsilon G_R+wI=(I-K_R)^{-1}$. The first formula of [\[eq:stable-compressed-poisson-readout\]](#eq:stable-compressed-poisson-readout){reference-type="eqref" reference="eq:stable-compressed-poisson-readout"} follows, and the inverse involved has norm at most $1+\rho_1$. Moreover the scalar Poisson formula $(1-wzu)^{-1}+(1-w\overline{zu})^{-1}-1$ for unit $u$, applied to $Q$ and compressed, proves the second formula. These formulas remain valid at $w=0$.

For two sufficiently close compressed replies $G_R,G_R'$, the inverse bounds persist by the usual resolvent inequality when $\epsilon\|G_R-G_R'\|$ is smaller than a fixed constant. The inverse identity gives a difference in $K_R$ bounded by $C_\rho\epsilon\|G_R-G_R'\|$, whence the corresponding error in $C_R$ is bounded by $C_\rho\|G_R-G_R'\|$. In particular the apparent $1/\epsilon$ factor in [\[eq:stable-compressed-poisson-readout\]](#eq:stable-compressed-poisson-readout){reference-type="eqref" reference="eq:stable-compressed-poisson-readout"} causes no additional power loss in this readout.

Finally take the trace against the averaged detector projection in [\[eq:near-diagonal-isotropic-detector-average\]](#eq:near-diagonal-isotropic-detector-average){reference-type="eqref" reference="eq:near-diagonal-isotropic-detector-average"}. It gives $\mathbb E_R T_R=a_NT_D+b_N(T_{\rm full}-T_D)$, exactly [\[eq:stable-full-poisson-trace-reconstruction\]](#eq:stable-full-poisson-trace-reconstruction){reference-type="eqref" reference="eq:stable-full-poisson-trace-reconstruction"}. ◻
:::

The full unweighted trace is obtained by adding the scalar Poisson term $P_w(\arg z)$; on centered Hilbert--Schmidt space, for $z=e^{i\theta}$, $$T_{\rm full}(e^{i\theta},w)=N^2-1+
            2\sum_{m\geq1}w^m(|\operatorname{Tr}U^m|^2-1)\cos(m\theta).$$ For $w=e^{-c/N}$, fixed $c>0$, division of these Fourier coefficients by $w^m$ is uniformly bounded in a compact positive Heisenberg band. Thus the unweighted canonical statistic can be reconstructed from the actual compressed-resolvent responses of these uniformly gapped diagnostic bases, without assuming a lower bound on generator-basis pair overlaps. However the factor $b_N^{-1}\asymp_\rho N$ requires appropriately precise response data. In particular, an $o(1/N)$ uniform operator-norm error in each compressed resolvent is sufficient for an $o(1)$ error in the canonically normalized statistic: the error in its compressed trace is $o(1)$, the trace reconstruction multiplies it by $O(N)$, extracting each Fourier coefficient does not increase a uniform error, and the $O(N)$ canonical clock weights are normalized by $N^2$. There is no evaluation here of the microscopic compressed responses to that accuracy. Averaging the detector's Abel traces alone already contains the unknown unweighted trace and cannot be assumed small. The random probes change no physical eigenangles; they are solely a readout, not an auxiliary randomized spectral ensemble.
