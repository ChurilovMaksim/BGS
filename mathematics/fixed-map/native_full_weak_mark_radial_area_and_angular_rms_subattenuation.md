# Actual full weak-mark radial attenuation law and subattenuation angular transport

**Registry:** BGS-TRACE-1337.

## Global angular--radial law of the vanishing weak mark

The compression result yields a radial law for the entire algebraic spectrum of the actual weak exterior mark, despite the nonnormality of the marked operator.

::: theorem
[]{#thm:native-full-weak-mark-radial-law label="thm:native-full-weak-mark-radial-law"} Let $P=P_G^{(1)}-P_{\rm sc}$ on the traceless matrix space of dimension $n_N=N^2-1$, with fixed physical aperture area $p_\Omega$. For every positive sequence $s_N\to0$, put $w_N=1-s_N$ and $T_N=(I-s_N P)Q_N$. For each eigenvalue $z_i$, counted with algebraic multiplicity, set $$e^{it_i}=z_i/|z_i|,\qquad
 \nu_i=\frac{1-|z_i|^2}{1-w_N^2}\in[0,1].$$ Then the complete empirical angular--radial measure obeys $$\frac1{n_N}\sum_i\delta_{(e^{it_i},\nu_i)}
          \ \Longrightarrow\
                 m_{\mathbb S^1}\otimes\delta_{p_\Omega}.$$ There is no restriction $s_N=O(N^{-1})$ or $s_N\log N\to0$. At the natural weak attenuation $s_N\asymp N^{-1}$, uniformly in arcs of fixed microscopic radius $L_0/N$, $$\#\{i:t_i\in I,\ |\nu_i-p_\Omega|\ge\delta\}
          \le C_{L_0,\delta,\tau}
                         N^2\frac{\log\log N}{(\log N)^2}$$ for every fixed $\delta>0$. Moreover, with $d_N=1-w_N^2$ and $p_N=\operatorname{rank}P/n_N$, the strict upper part $\mathcal N_N$ of a full orthonormal Schur form satisfies $$\frac{n_N^{-1}\sum_i\nu_i-p_N}{d_N}\longrightarrow
 \frac{p_\Omega(1-p_\Omega)}2,\qquad
 \frac{\|\mathcal N_N\|_{\rm HS}^2}{n_N d_N^2}
                     \longrightarrow\frac{p_\Omega(1-p_\Omega)}2 .$$
:::

::: proof
*Proof.* *True-phase leakage and selected attenuation.* The least singular value of $T=T_N$ is at least $w=1-s$; its norm is at most one. Let $E$ be any selected complete generalized invariant subspace, of dimension $M$. In its orthonormal Schur basis $x_i$, $T_E=\operatorname{diag}(z_i)+\mathcal N$ with strict upper $\mathcal N$. The exact inverse-adjoint identity established for the weak exterior mark, applied to $H_E=I_E-T_ET_E^*$, gives $$0\le H_E\le (1-w^2)I_E,\qquad
 \|\mathcal N\|_{\rm HS}^2\le
       w^{-2}\operatorname{Tr}H_E^2\le Cs^2M .$$ As $\|Q-T\|\le s$ and $1-|z_i|\le s$, with $\zeta_i=z_i/|z_i|$ we obtain $$\sum_i\|(Q-\zeta_i)x_i\|^2\le Cs^2M .
 \label{eq:native-global-weak-radial-3}$$ The exact loss satisfies $$\sum_i(1-|z_i|^2)-\|\mathcal N\|_{\rm HS}^2
           =M-\|T_E\|_{\rm HS}^2
           =(1-w^2)\|P Q E\|_{\rm HS}^2 .$$ Here $E$ on the right denotes the orthogonal range projection. By [\[eq:native-global-weak-radial-3\]](#eq:native-global-weak-radial-3){reference-type="eqref" reference="eq:native-global-weak-radial-3"}, the projected column families $P Qx_i$ and $P\zeta_i x_i$ differ by $O(s\sqrt M)$ in column norm. Their squared norms differ by $O(sM)$. Dividing the loss by $1-w^2$ therefore gives $$\left|\sum_i\nu_i-\operatorname{Tr}(EP)\right|
                                             \le CsM . \label{eq:native-global-weak-radial-4}$$ This identity concerns any selected algebraic subfamily, not only a fixed-N analytic eigenvalue derivative.

If the selected marked angles lie in an arc $I$ and its enlargement $J$ leaves angular buffer $b$, the true $Q$ spectral theorem applied to [\[eq:native-global-weak-radial-3\]](#eq:native-global-weak-radial-3){reference-type="eqref" reference="eq:native-global-weak-radial-3"} gives $$\operatorname{Tr}(E(I-\Pi_J))\le C(s/b)^2M .$$ For any contraction $C$ on this space, expanding the two products of the column maps of $E$ and $\Pi_J E$ bounds the trace difference by $$|\operatorname{Tr}(EC)-\operatorname{Tr}(E\Pi_JC\Pi_J)|
       \le 2\sqrt M\,\|(I-\Pi_J)E\|_{\rm HS}
       \le C(s/b)M .                                    \label{eq:native-global-weak-radial-5}$$

*Selected upper and lower anomalies.* Fix $\delta>0$. Choose the fixed smooth ordinary multipliers $C_-\le P_G\le C_+$ from the physical sandwich, taking their respective means $c_\pm$ within $\delta/8$ of $p_\Omega$. On the traceless space they sandwich $P$. For a generalized subspace $E$ selected by all marked roots in $I$ with $\nu_i\ge p_\Omega+\delta$, equation [\[eq:native-global-weak-radial-4\]](#eq:native-global-weak-radial-4){reference-type="eqref" reference="eq:native-global-weak-radial-4"} implies $\operatorname{Tr}(EP)\ge(p_\Omega+\delta-Cs)M$. Use $P\le C_+$ and [\[eq:native-global-weak-radial-5\]](#eq:native-global-weak-radial-5){reference-type="eqref" reference="eq:native-global-weak-radial-5"}, taking $s/b$ sufficiently small in terms of $\delta$. Subtracting $c_+\operatorname{Tr}(E\Pi_J)$ leaves a trace at least $\delta M/2$. The analogous lower anomaly set $\nu_i\le p_\Omega-\delta$ satisfies the opposite trace bound with $C_-$: use [\[eq:native-global-weak-radial-4\]](#eq:native-global-weak-radial-4){reference-type="eqref" reference="eq:native-global-weak-radial-4"}, [\[eq:native-global-weak-radial-5\]](#eq:native-global-weak-radial-5){reference-type="eqref" reference="eq:native-global-weak-radial-5"}, $C_-\le P$, and $\operatorname{Tr}(E\Pi_J)\ge(1-C(s/b)^2)M$. Thus Cauchy--Schwarz in either case yields $$M\le C_\delta
             \|\Pi_J C_\pm\Pi_J-c_\pm I_{\Pi_J}\|_{\rm HS}^2.
 \label{eq:native-global-weak-radial-6}$$ The estimate tracks individual anomalies by selecting the entire corresponding algebraic subfamily before taking its mean, and uses no eigenvector conditioning. For $s_N\asymp N^{-1}$ and a fixed microscopic arc radius $L_0/N$, choose $b=R_\delta/N$ with fixed sufficiently large $R_\delta$. The coherent microscopic gap-compression bound in Theorem [\[thm:native-coherent-gap-compression\]](#thm:native-coherent-gap-compression){reference-type="ref" reference="thm:native-coherent-gap-compression"}, with this enlarged fixed radius, proves the asserted local exceptional count.

*All vanishing strengths.* Take $$H_N=\min\{\lfloor c_*\log N\rfloor,
                              \lfloor s_N^{-1/2}\rfloor\}.$$ Then $H_N\to\infty$ and $s_NH_N\to0$. Partition the angle circle into $O(H_N)$ equal bins with length comparable to $1/(1000H_N)$. Their threefold enlargements have diameter at most $1/(100H_N)$, buffer $b\asymp H_N^{-1}$, and bounded overlap. In particular $s_N/b\to0$. For each bin and each of its two anomaly sets, [\[eq:native-global-weak-radial-6\]](#eq:native-global-weak-radial-6){reference-type="eqref" reference="eq:native-global-weak-radial-6"} and the variable-clock relative compression bound in Theorem [\[thm:native-coherent-gap-compression\]](#thm:native-coherent-gap-compression){reference-type="ref" reference="thm:native-coherent-gap-compression"} give $$\#\{\text{anomalies}\}\le
 C_\delta\{\kappa\operatorname{rank}\Pi_J+
                           C_\kappa N^2e^{-c_\kappa H_N}\}.$$ The enlarged projection ranks sum to $O(N^2)$ by bounded overlap, while the summed remainder is $O_\kappa(N^2H_Ne^{-c_\kappa H_N})=o(N^2)$. The upper limit of the anomalous fraction is therefore at most $C_\delta\kappa$ for every fixed $\kappa>0$. Let $\kappa$ tend to zero.

For the joint angular statement apply [\[eq:native-global-weak-radial-3\]](#eq:native-global-weak-radial-3){reference-type="eqref" reference="eq:native-global-weak-radial-3"} to the full orthonormal Schur basis $x_i$. If $e_j$ is an orthonormal eigenbasis of the true unitary $Q$, with eigenvalues $\lambda_j$, the doubly stochastic overlap matrix supplies the exact coupling of the marked and unmarked empirical angular measures with squared chord cost $$\frac1{n_N}\sum_{i,j}|\langle e_j,x_i\rangle|^2
                      |\lambda_j-\zeta_i|^2
       =\frac1{n_N}\sum_i\|(Q-\zeta_i)x_i\|^2
                                      \le Cs_N^2 .$$ The true angular empirical measure has Haar weak limit: at each fixed nonzero integer clock $m$ its moment is $(|\operatorname{Tr}U_N^m|^2-1)/n_N$, which tends to zero by the established native fixed-clock trace cap. Trigonometric polynomial approximation therefore gives angular Haar. The radial marginal converges to a single point, so uniform continuity of joint tests proves the asserted product weak limit.

*Second-order nonnormality.* The exact determinant modulus of $T_N$ is $w_N^{\operatorname{rank}P}$. Since all eigenvalues are nonzero, taking logarithms gives $$n_N^{-1}\sum_i\log(1-d_N\nu_i)
                                      =p_N\log(1-d_N).$$ Use the uniform second-order Taylor formula on $\nu_i\in[0,1]$. With bars denoting empirical means, $$\frac{\overline\nu-p_N}{d_N}
                 =\tfrac12(p_N-\overline{\nu^2})+O(d_N).$$ The proved radial law implies $\overline{\nu^2}\to p_\Omega^2$, and lattice rank convergence gives $p_N\to p_\Omega$. This proves the first second-order limit with the exact finite rank retained even at very small $s_N$. Finally the Schur Frobenius identity is $$\|\mathcal N_N\|_{\rm HS}^2
          =\|T_N\|_{\rm HS}^2-\sum_i|z_i|^2
          =n_N d_N(\overline\nu-p_N).$$ The second limit follows. ◻
:::

The convergence is a global actual weak-mark spectral law and the local estimate is an absolute exceptional-rank bound. Neither determines an $O(N)$ microscopic unmarked pair count or its signed Heisenberg-scale form factor.

## Angular displacement smaller than the weak attenuation

The global angular coupling in the weak-mark theorem admits a strictly smaller mean-square error at natural Heisenberg attenuation.

::: theorem
[]{#thm:native-weak-mark-angular-rms label="thm:native-weak-mark-angular-rms"} Under the preceding full weak-mark hypotheses, suppose $s_N(\log N)^3\to0$. There is a probability coupling between all actual marked eigenangles $\zeta_i=z_i/|z_i|$, counted with algebraic multiplicity, and the empirical unitary $Q_N$-eigenangle measure on the traceless space, with mean squared chord cost $o(s_N^2)$. In particular at $s_N\asymp N^{-1}$ the global root-mean-square displacement is $o(N^{-1})$.
:::

::: proof
*Proof.* Work in a full orthonormal Schur basis of $T_N$; write its upper triangular form as $R=Z_{\rm rad}+\mathcal N$, $Z=\operatorname{diag}(\zeta_i)$, $Q'=V^*Q_NV$, $P'=V^*PV$, $n=N^2-1$. Exactly $R=(I-sP')Q'$. The preceding Schur residual estimate gives $\|Q'-Z\|_{\rm HS}\le Cs\sqrt n$. The inverse-adjoint defect satisfies $\|R^{-1}-R^*\|\le Cs$ and its strict lower triangle equals $-\mathcal N^*$. Strict triangular truncation has operator norm $O(\log(2n))$: express it by conjugation with diagonal phase matrices and integration against the appropriate one-sided Dirichlet sum, whose $L^1$ norm is $O(\log(2n))$ by the bound $\min(n,C/|t|)$. Using $Q'=(I-sP')^{-1}R$ and $\|Z_{\rm rad}-Z\|\le s$ we have, for $K=Q'-Z$, $$\|K\|\le Cs\log N,\qquad
            \|K\|_{\rm HS}\le Cs\sqrt n .$$ Unitarity gives $KZ^*+ZK^*=-KK^*$. Consequently for the skew-adjoint $L=(KZ^*-ZK^*)/2$, $$Q'=Z+LZ+O_{\rm HS}(s^2\log N\sqrt n).
 \label{eq:native-angular-rms-1}$$

Choose $H=\lfloor c\log N\rfloor$ and $w=1/(10000H)$. Partition the Schur angles into bins of width comparable to $w$. All pairs with circular phase difference at most $2w$ lie within a bounded-overlap family of orthogonal Schur-column subspaces $E_b$ formed by a fixed number of adjacent bins. Enlarge their associated angle arcs to $J_b$ with buffer comparable to $w$ and diameter at most $1/(100H)$. The full genuine Schur residual bound and true unitary spectral theorem give $$\sum_b\|(I-\Pi_{J_b})E_b\|_{\rm HS}^2
                             \le C(s/w)^2 n=o(n);$$ individual Schur-column unions need not be invariant. For a fixed smooth physical multiplier $C$ of scalar mean $c_0$, $$\|E_b(C-c_0I)E_b\|_{\rm HS}
 \le\|\Pi_{J_b}C\Pi_{J_b}-c_0 I_{\Pi_{J_b}}\|_{\rm HS}
                         +C\|(I-\Pi_{J_b})E_b\|_{\rm HS}.$$ Sum squares and use the relative coherent compression bound of Theorem [\[thm:native-coherent-gap-compression\]](#thm:native-coherent-gap-compression){reference-type="ref" reference="thm:native-coherent-gap-compression"} with arbitrary fixed tolerance, together with bounded overlap. The normalized sum tends to zero. The smooth positive sandwich for the hard $P$, with means arbitrarily close to $p_\Omega$, gives the corresponding hard-compression conclusion by minmax on each $E_b$: its squared deviation is bounded by twice both smooth squared deviations plus the squared mean discrepancy times dimension. Let this fixed discrepancy tend to zero after the large-$N$ limit. We conclude that $$\sum_{|\arg(\zeta_i/\zeta_j)|\le2w}
                |(P'-p_\Omega I)_{ij}|^2=o(n).
 \label{eq:native-angular-rms-2}$$

For strict lower indices, triangularity of $R$ gives the exact identity $(KZ^*)_{ij}=sP'_{ij}+s(P'KZ^*)_{ij}$. The last term has Hilbert--Schmidt norm $O(s^2\sqrt n)$. On the diagonal, $(KZ^*)_{ii}=|z_i|-1+sP'_{ii}+s(P'KZ^*)_{ii}$; the first two terms are real, so only the last contributes to its imaginary diagonal. Use [\[eq:native-angular-rms-2\]](#eq:native-angular-rms-2){reference-type="eqref" reference="eq:native-angular-rms-2"} for strict lower near-angle entries and the skew-adjoint identity $L=KZ^*+KK^*/2$ to handle the upper entries. The correction has Hilbert--Schmidt size $O(s^2\log N\sqrt n)$. Hence the Hilbert--Schmidt norm of the entries of $L$ at circular angle difference at most $2w$ is $o(s\sqrt n)$.

Take a real even smooth periodic cutoff $\chi_w$, zero at angle differences of size at most $w$, one at sizes at least $2w$, with derivative $O(w^{-1})$, and define the skew-adjoint matrix $$A_{ij}=-\frac{\chi_w(\arg(\zeta_i/\zeta_j))L_{ij}}
                         {e^{i\arg(\zeta_i/\zeta_j)}-1},$$ with diagonal zero. The smooth periodic quotient has Fourier coefficient $\ell^1$ norm at most its $H^1$ norm times a fixed constant, hence $O(w^{-2})$. Its entrywise action is the corresponding absolutely summable combination of unitary conjugations by powers of $Z$. Thus $$\|A\|\le Cw^{-2}\|L\|=O(s(\log N)^3)=o(1).$$ The exact commutator is $[Z,A]=-L_{\rm far}Z$, where $L_{\rm far}$ is the entrywise cutoff; its Hilbert--Schmidt norm is $O(s\sqrt n)$. The near complement has norm $o(s\sqrt n)$ by the preceding estimate.

Duhamel applied to exact unitary conjugation gives $$e^{-A}Q'e^A=Q'+[Z,A]+
 O_{\rm HS}\big(\|A\|\|K\|_{\rm HS}
                      +\|A\|\|[Z,A]\|_{\rm HS}\big).$$ Indeed integrate $e^{-tA}[Q',A]e^{tA}$, separate $[K,A]$, and estimate the conjugation difference of $[Z,A]$ by a second commutator. The error is $o(s\sqrt n)$. Combining with [\[eq:native-angular-rms-1\]](#eq:native-angular-rms-1){reference-type="eqref" reference="eq:native-angular-rms-1"} yields $\|e^{-A}Q'e^A-Z\|_{\rm HS}=o(s\sqrt n)$. Both these matrices are unitary, so their orthonormal eigenbasis overlap matrix gives a doubly stochastic coupling of their eigenangle measures of squared chord cost exactly the squared Hilbert--Schmidt difference divided by $n$. ◻
:::

The transport metric in this theorem is normalized by the full dimension $N^2-1$. A small exceptional population may still dominate an $N$-normalized microscopic gap count. No such local count or signed canonical limit follows from the theorem alone.
