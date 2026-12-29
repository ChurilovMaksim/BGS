# Physical two-Weyl gradient at the coherent scale is necessary for native nonzero-index near-commutants

**Actual theorem.** Retain the literal fixed native odd-dimensional $U_N$, its two exact ordinary primitive Weyl matrices $W_{1,N},W_{2,N}$, and integer principal trace-log Bott orientation of the preceding ordered-shift and sub-Planck-symbol results. Let $Q_N$ be any unitaries satisfying
\[
 \|[Q_N,U_N]\|_{\rm op}\to0,\qquad
 \epsilon_N=\max_{i=1,2}\|[Q_N,W_{i,N}]\|_{\rm op}=o(N^{-1/2}).
\]
Then $\operatorname{Bott}(Q_N,U_N)=0$ for all sufficiently large $N$. Consequently along any subsequence where the native near-commutator index is nonzero,
\[
 \boxed{\liminf_{N\to\infty}\sqrt N\,\max_{i=1,2}
                       \|[Q_N,W_{i,N}]\|_{\rm op}>0.}
\]
This is a physical, basis-fixed coherent-scale obstruction, not an assumption that $Q_N$ has an ordinary smooth principal symbol. In particular it applies to any realizing unitary for a vanishing centered scalar-shift trace-norm residual with fixed nonzero integer $p$, or to the actual unconditional ordered spectral shift (which has index $p$ without assuming weak periodicity). It substantially extends the preceding fixed $S_\delta$ symbol exclusion, allowing adaptive subcoherent regularity and deducing the relevant regularity from just the two measured operator commutators. It does not assert sharpness by a saturating example or exclude arbitrary rough near-commutants.

## 1. Recover an actual subcoherent symbol from the two physical gradients

Use the exact periodized coherent Gaussian packets of TRACE2218/2249, grid $X_N=(N^{-1}\mathbb Z/\mathbb Z)^2$, and the tight frame
\[
 \mathcal A_N(b)=N^{-1}\sum_{z\in X_N}b(z)|G_z\rangle\langle G_z|,quad
 a_l=\langle G_0,W_lG_0\rangle.
\]
Here $\mathcal A_N$ is the frame map, not the physical generator. Exact covariance gives $\langle G_z,W_lG_z\rangle=a_l\chi_l(z)$, in the same orientation as the ordinary integer-lift Weyl symbols, and $\mathcal A_N(\chi_l)=\bar a_l W_l$. All finite representatives retain their Weyl phases. For $R_0=|G_0\rangle\langle G_0|$ the normalized HS Weyl coefficient at $l$ equals $\bar a_l/N$. Therefore Parseval gives $\sum_{l\bmod N}|a_l|^2=N$. Moreover
\[
 |a_k|^2=\operatorname{Tr}(R_0W_kR_0W_k^*)
     =N^{-1}\sum_{l\bmod N}|a_l|^2 e^{2\pi i\sigma(k,l)/N}
\]
with the consistent symplectic sign, by the same orthogonality identity. The weights $|a_l|^2$ are symmetric under $l\mapsto-l$; hence either conjugation sign gives that real Fourier multiplier. It follows by testing every Weyl basis element that the complete Berezin frame channel is exactly
\[
 \mathcal B_N(Q):=\mathcal A_N(z\mapsto\langle G_z,QG_z\rangle)
       =\sum_{l\bmod N} p_l W_lQW_l^*,\qquad
          p_l=|a_l|^2/N,\quad \sum_l p_l=1.                 \tag{1}
\]
This is the exact finite Weyl twirl of the actual pure fiducial frame.

For centered lattice representatives, the exact all-deck Gaussian bound of TRACE2249 (5) gives $|a_l|\le C e^{-c|l|^2/N}$. Consequently
$\sum_l p_l (|l_1|+|l_2|)\le C\sqrt N$, by the two-dimensional Gaussian lattice sum. Each $W_l$ is, up to scalar, a product of the two primitive Weyl powers of lengths $|l_1|$ and $|l_2|$. Thus
\[
 \|\mathcal B_N(Q_N)-Q_N\|_{\rm op}
          \le C\sqrt N\,\epsilon_N=o(1).                   \tag{2}
\]
The adjacent physical grid values $c_N(z)=\langle G_z,Q_N G_z\rangle$ differ by at most $\epsilon_N$, because changing a grid coordinate by one site translates the coherent packet by one of the two primitive Weyls or its inverse, up to phase (an exchange or sign of coordinates does not change the estimate). Periodic bilinear interpolation of these complex samples gives a continuous symbol $c_N$ with $\|c_N\|_\infty\le1$ and Lipschitz seminorm $L_N\le C N\epsilon_N=o(\sqrt N)$. Its values on the entire grid are unchanged, so (2) says exactly $Q_N-\mathcal A_N(c_N)\to0$ in op norm. No smoothness of the starting matrix was assumed.

## 2. Adaptive Lipschitz Egorov for the actual coherent frame

We prove the following separate useful statement: for any complex periodic Lipschitz symbols $b_N$ with seminorm $L_N=o(\sqrt N)$, even with a growing amplitude, the actual fixed one-step Egorov comparison
\[
 \|U_N^*\mathcal A_N(b_N)U_N-\mathcal A_N(b_N\circ F)\|_{\rm op}
                         \longrightarrow0                  \tag{3}
\]
holds for the true Egorov map $F$ of FM016. Constants in $b_N$ cancel exactly; after subtracting one value its sup is $O(L_N)$, so there is no restriction on the original constant. This is stronger at the variable coherent threshold than the fixed-exponent proof in native_subplanck_symbol_bott_exclusion.md.

**Band cutoff and actual frame/Weyl equivalence.** Choose smooth real even compactly supported $\psi$ on $\mathbb R^2$, equal to one around zero, and let $J_R$ be the periodic Fourier multiplier $\psi(k/R)$ for real $R\ge1$. Its convolution kernel, by Poisson summation, is the periodization of $R^2\check\psi(Rx)$, with uniformly bounded $L^1$ norm and first distance moment $O(R^{-1})$. Thus $\|J_R b-b\|_\infty\le C\operatorname{Lip}(b)/R$, and $\operatorname{Lip}(J_R b)\le C\operatorname{Lip}(b)$. For a symbol $v$ supported on an ordinary Fourier ball $|k|\le C_0R$ use a second fixed smooth compact cutoff identically one on the support. Its derivative convolution kernels have $L^1$ bounds $O(R^{|\alpha|})$; in particular $\|\Delta v\|_\infty\le C R\operatorname{Lip}(v)$ by applying one differentiated cutoff kernel to each first derivative.

Suppose $R=o(\sqrt N)$ and define $v^{\rm inv}$ on the same finite Fourier support by $\widehat v^{\rm inv}(k)=e^{\pi|k|^2/(2N)}\widehat v(k)$. This inverse Gaussian multiplier, with the auxiliary smooth cutoff, has uniformly bounded convolution $L^1$ norm: after scaling $k/R$, the smooth multiplier $\psi_1(\xi)e^{\pi (R^2/N)|\xi|^2/2}$ lies in a fixed bounded Schwartz set, so its periodized kernel satisfies the same bound as above. In particular $\|v^{\rm inv}\|_\infty\le C\|v\|_\infty$. The difference multiplier factors as
\[
 e^{\pi|k|^2/(2N)}-1
   ={\pi|k|^2\over 2N}\,\Theta(\pi|k|^2/(2N)),
 \qquad \Theta(x)=(e^x-1)/x,\quad\Theta(0)=1.
\]
The same compactly cut off multiplier $\Theta$ has uniformly bounded convolution $L^1$ norm, so
\[
 \|v^{\rm inv}-v\|_\infty
 \le C N^{-1}\|\Delta v\|_\infty
 \le C (R/N)\operatorname{Lip}(v).                         \tag{4}
\]
The exact low-label Gaussian multiplier of TRACE2249, now on $|k|\le C_0R=o(\sqrt N)$, gives
\[
 \|\mathcal A_N(v^{\rm inv})-\operatorname{Op}_N(v)\|_{\rm op}
       \le C e^{-cN}\sum_k|\widehat v^{\rm inv}(k)|
       \le C e^{-cN} R\|v\|_\infty.                        \tag{5}
\]
The last step is finite Fourier Cauchy–Schwarz and the preceding multiplier bound; there are $O(R^2)$ ordinary labels and no alias at this support. Consequently, by frame contraction, for such bandlimited $v$,
\[
 \begin{split}
 \|\operatorname{Op}_N(v)\|_{\rm op}&\le C\|v\|_\infty,\\
 \|\operatorname{Op}_N(v)-\mathcal A_N(v)\|_{\rm op}
  &\le C(R/N)\operatorname{Lip}(v)+ C e^{-cN}R\|v\|_\infty. \tag{6}
 \end{split}
\]
This is a variable-bandwidth exact inverse-heat multiplier estimate; unlike an absolute Fourier triangle bound for the naive first multiplier defect, it has no extra growing $R$ loss. No general Weyl sup-norm inequality is claimed.

**Transport without assuming high derivatives of $b_N$.** Set
$R=\max(1,N^{1/4}(\max(1,L_N))^{1/2})$, so $L_N/R\to0$ and $R/\sqrt N\to0$. For a smooth Lipschitz $b=b_N$ let $u_s$ denote its exact classical pullback at a partial positive or negative physical Hamiltonian time $s$ in the fixed interval, and put $v_s=J_R u_s$. The velocity field $X$ is a fixed finite trigonometric polynomial (the actual classical Hamiltonian derivative, with the sign and $2\pi$ factor for the chosen orientation). The equation is $\partial_su_s=X\cdot\nabla u_s$. The finite smooth flow gives $\operatorname{Lip}(u_s)\le C L_N$ uniformly, hence $\|v_s-u_s\|_\infty\le C L_N/R$. The residual in the classical equation for $v_s$ is
\[
 r_s=J_R(X\cdot\nabla u_s)-X\cdot\nabla J_Ru_s.
\]
In its convolution formula, the difference of the smooth vector field at two points is bounded by $C$ times their torus distance. The kernel first-distance moment therefore yields $\|r_s\|_\infty\le C L_N/R$. Because $X$ has fixed finite Fourier support, $r_s$ is supported in a ball of radius $C_0R+$ fixed constant, to which (6) applies. Thus $\|\operatorname{Op}_N(r_s)\|_{\rm op}\to0$ uniformly.

The true finite ordinary Weyl sine approximation at the actual fixed Fourier kick gives a quantum residual $O(N^{-2}M_3^\circ(v_s))$, where $M_3^\circ(v)=\sum_{k\ne0}|k|^3|\hat v(k)|$ is homogeneous. The constant component cancels exactly in the commutator. For the bandlimited $v_s$,
\[
 M_3^\circ(v_s)\le
     \Big(\sum_{0<|k|\le C_0R}|k|^4\Big)^{1/2}
     \Big(\sum_k |k|^2|\widehat v_s(k)|^2\Big)^{1/2}
     \le C R^3 L_N .
\]
Here the second factor is bounded by the Lipschitz seminorm via Parseval; no higher derivatives of $b_N$ are required. The quantum residual is $O(N^{-2}R^3 L_N)=o(1)$ because both $R,L_N=o(\sqrt N)$. Hence unitary Duhamel over the fixed kick interval shows that propagating $\operatorname{Op}_N(v_0)$ differs in op norm by $o(1)$ from $\operatorname{Op}_N(v_s)$. By (6), the frame difference at both ends is $O(L_N R/N)+o(1)=o(1)$, and frame contraction absorbs the approximation $v_s-u_s$ in sup norm. We have therefore proved (3) for the actual positive or negative Hamiltonian kick. Lipschitz rather than smooth $b$ follows by smoothing at each fixed $N$, preserving Lipschitz bounds, and taking the uniform limits in these estimates; all constants depended only on $L_N$, the fixed flow and $R$.

For the bare cat the exact ordinary metaplectic covariance applies directly to the approximating bandlimited $v_0=J_Rb$. A fixed linear toral pullback multiplies its Fourier radius and Lipschitz seminorm by system-only constants, so (6) applies identically before and after the cat, and frame contraction handles the uniform approximation to $b$. Compose the correct kick/cat directions of FM016 to get (3). All partial steps are actual fixed classical maps; no Ehrenfest or Heisenberg propagation is used.

## 3. Topological conclusion without a prescribed symbol class

The preceding sub-Planck theorem's elementary frame estimates hold for arbitrary Lipschitz symbols: for $b,c$ the multiplicativity error is bounded by $C\operatorname{Lip}(b)\operatorname{Lip}(c)/N$, and the extraction estimate is
\[
 \|b\|_\infty\le\|\mathcal A_N(b)\|_{\rm op}
        +C\operatorname{Lip}(b)/\sqrt N+C\operatorname{Lip}(b)/N.
\]
They follow from the exact coherent Gaussian overlap and the projection-kernel Schur estimate, with no derivative orders above one.

Now (2), unitarity of $Q_N$, and these two inequalities applied to $c_N$ show $\||c_N|^2-1\|_\infty\to0$. Normalize $q_N=c_N/|c_N|$ eventually; it is circle valued, Lipschitz $o(\sqrt N)$ and differs from $c_N$ by $o(1)$ uniformly, so $Q_N-\mathcal A_N(q_N)\to0$ in op norm. By (3), the near-commutator with $U_N$ implies $\|\mathcal A_N(q_N\circ F-q_N)\|_{\rm op}\to0$; extraction gives $\|q_N\circ F-q_N\|_\infty\to0$. Hence the integer winding vector of $q_N$ is fixed by the actual homological action $F^*$, which has no eigenvalue one. Its winding is exactly zero eventually. A global continuous real lift $f_N$ with $q_N=e^{if_N}$ therefore exists, is Lipschitz with seminorm at most a fixed multiple of $\operatorname{Lip}(q_N)$ (use local arguments along bounded-length shortest paths), and can be normalized to have sup $O(1+\operatorname{Lip}(q_N))$. The adaptive version (3) therefore applies to this lift as well. Connectedness and volume preservation again give $\|f_N\circ F-f_N\|_\infty\to0$: the difference lies in a small interval around an integer multiple of $2\pi$ since its exponential approaches one, and has exactly zero mean.

Set $H_N=\mathcal A_N(f_N)$, selfadjoint. By (3) and frame contraction, $\|[U_N,H_N]\|_{\rm op}\to0$. For $s\in[0,1]$ the Lip seminorm of $e^{isf_N}$ is at most that of $f_N$, so the frame product estimate and differentiation of its finite sum give
\[
 \|\mathcal A_N(q_N)-e^{iH_N}\|_{\rm op}\le
       C\operatorname{Lip}(f_N)^2/N=o(1)
\]
by unitary Duhamel, independent of the possibly growing sup of $f_N$. The entire unitary path $e^{isH_N}$ commutes with $U_N$ to $o(1)$ in op norm uniformly, by another unitary Duhamel bound. Its integer Bott index stays zero starting from $I$. Connect $e^{iH_N}$ to $Q_N$ by their small Hermitian relative-log path, which again has uniformly vanishing commutator residual. Hence their Bott indices agree and are zero. Contraposition along any subsequence yields the displayed coherent-scale liminf bound. This establishes a physically measurable necessary roughness of all actual nonzero-index near-commutants; it is not proof of a positive unmarked centered self-translation W1 residual, since that spectral optimization permits arbitrarily rough physical intertwiners.
