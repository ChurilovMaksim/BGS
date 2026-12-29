# A dimension-free inverse from the ordered two-jet of one class function, and an actual Heisenberg separation

**Statement.** Let $U,V\in U(d)$, $d\ge2$. Let $F,F'$ be arbitrary real twice continuously differentiable conjugation-invariant functions near their respective orbits. Use the same calibrated Hermitian controls (in a common ambient Hilbert space) and the ordinary, unnormalized trace. Define
\[
  \partial_s F(e^{isB}U)|_0=\operatorname{Tr}(B G),\qquad
  \partial_s\partial_r F(e^{irA}e^{isB}U)|_0=\operatorname{Tr}(A L(B)).
\]
Write $G',L'$ for the analogous data at $V$, extending the real-linear Hermitian maps $L,L'$ complex-linearly to all matrices. Set $\Gamma=\lambda_{\max}(G)-\lambda_{\min}(G)$ and $\delta=\|G-G'\|_{\mathrm{op}}+\|L-L'\|_{2\to2}$, where $2$ is the Hilbert--Schmidt norm (its overall normalization does not change the induced norm). **Whenever $\Gamma>0$,**
\[
       \inf_{|c|=1}\|V-cU\|_{\mathrm{op}}\ \le\ 48\delta/\Gamma.                 \tag{1}
\]
In particular a single scalar class function's ordered two-jet with nonscalar gradient determines the *entire labeled operator* up to phase, globally among all unitary competitors, even if the gradients or the physical operators have repeated eigenvalues. The estimate does not depend on dimension, individual eigengaps, or the smallest gradient spacing. The pulses are left multiplications of the one-step operator, not angle derivatives in a secretly supplied eigenbasis. The ordering is essential to the definition of $L$, and all the directions, not just one chosen scalar curvature, are used in (1). Constant functions preclude dropping the nonscalarity assumption universally.

**Ward identities and constructive inverse.** Put $T=\operatorname{Ad} U$ and $J(B)=i[B,G]$. Covariance of the gradient gives $G_{Q U Q^*}=QG_UQ^*$; hence $U$ commutes with $G$, and $G$ is scalar on each repeated $U$-eigenspace. Covariance at $Q=U$ gives $TL=LT$. Differentiating the conjugacy path $e^{isB}Ue^{-isB}$, with left velocity $B-TB$, gives the exact identity
\[
                        L(I-T)=(I-T)L=J.                              \tag{2}
\]
For explicit reconstruction one may use distinct $G$-eigenspaces $E_a,E_b$ with values $g_a\ne g_b$. Both reduce $U$, and their two unitary spectra are disjoint by the preceding scalar property. On $\operatorname{Hom}(E_b,E_a)$, $I-T$ is invertible, $J$ is the scalar $i(g_b-g_a)$, and (2) shows $L=J(I-T)^{-1}$ on that block, hence invertible there. Obtain $T=I-L^{-1}J$ there. Products of cross-block matrix units through a fixed unit vector in some other gradient space give all within-block matrix units; multiplicativity of $T$ supplies its remaining values. Inner automorphisms agree precisely up to a scalar unitary. This reconstruction is algebraic on the cross-blocks and does not assume each gradient eigenspace is a line.

**Gap-free stability.** Put $T'=\operatorname{Ad} V$. Subtract (2) for the two records:
\[
 L(T-T')=(L-L')(I-T')+J'-J,\quad
 \|L(T-T')\|_{2\to2}\le2\delta,\quad \|J(T-T')\|_{2\to2}\le4\delta.
\]
The two factors $2$ arise respectively from $I-T'$ and the commutator with $G'-G$, then from $I-T$. With $W=VU^*$ this proves $\|J(I-\operatorname{Ad} W)\|_{2\to2}\le4\delta$. Taking Hilbert--Schmidt adjoints gives $\|(I-\operatorname{Ad} W^*)[G,\cdot]\|_{2\to2}\le4\delta$. Use unnormalized Hilbert--Schmidt norm for the following rank-one calculation.

Split the $G$ spectrum at its midpoint, assigning equality to its lower half. Choose unit extreme eigenvectors $v_+,v_-$. For unit $u$ in the lower half, $|u\rangle\langle v_+|$ is a commutator with $G$ of a rank-one matrix of norm at most $2/\Gamma$: invert $G-g_+I$ only on the lower half. The upper half uses $v_-$ instead. Thus with $\epsilon=8\delta/\Gamma$ one has
\[
 \big\||W^*u\rangle\langle W^*v_+|-|u\rangle\langle v_+|\big\|_2
 \le\epsilon
\]
for every lower $u$, and the analogous upper estimate with $v_-$. If $\epsilon\ge1$, the trivial projective bound $2$ suffices. Otherwise put $\alpha=v_+^*W^*v_+$ and $c=\alpha/|\alpha|$. Acting on $v_+$ gives $\|\bar\alpha W^*u-u\|\le\epsilon$, so $|\alpha|\ge1-\epsilon$ and $\|W^*u-cu\|\le2\epsilon$ for all lower $u$. Put $\beta=v_-^*W^*v_-$, $c'=\beta/|\beta|$ for the upper estimate. Then $|\beta|\ge1-\epsilon$ and, by the lower estimate at $v_-$, $|\beta-c|\le2\epsilon$. Thus $|c'-c|\le3\epsilon$, and the upper error with the same $c$ is at most $5\epsilon$. Orthogonal splitting of the input and Cauchy--Schwarz give $\|W^*-cI\|_{\mathrm{op}}\le\sqrt{2^2+5^2}\epsilon<6\epsilon$, proving (1).

**Lean-sized adaptive exact reconstruction when the gradient is simple.** For a rotation-invariant class function the trace of $G$ vanishes. Its $d^2-1$ directional readings in a real traceless Hermitian basis therefore determine $G$. Diagonalize it, obtaining its now calibrated eigenlines. On a spanning tree of these lines use $A_{ij}=|u_i\rangle\langle u_j|+|u_j\rangle\langle u_i|$. If $x_i=e^{i\theta_i}$, the corresponding single-direction second derivative is
\[
   \left.\frac{d^2}{ds^2}F(e^{isA_{ij}}U)\right|_0
       =(g_i-g_j)\cot\big((\theta_i-\theta_j)/2\big).                 \tag{3}
\]
Indeed on the two-by-two block its determinant stays fixed and its trace is $(x_i+x_j)\cos s$. With $\alpha=(\theta_i-\theta_j)/2$, choose the smooth continued half-difference via $\cos\alpha_s=\cos s\cos\alpha$; its first derivative at zero vanishes, and its second is $\cot\alpha$. The angles are distinct because $g_i\ne g_j$. This proof includes antipodal angles. Divide (3) by $g_i-g_j$ to obtain $h=\cot\alpha$, then $x_i/x_j=(h+i)/(h-i)$, recovering all relative phases along the tree. The arbitrary unit lifts of the projective eigenlines do not affect (3). These $d-1$ adaptive additional real curvatures replace a full Hessian for exact recovery; unlike (1), this economical construction is **not** claimed uniformly well-conditioned. This is the unitary multiplicative analogue of the familiar divided-difference structure of Hessians of additive Hermitian spectral functions; (2) is proved here directly.

**Literal native implementation, including the canonical energy.** For $N=41^n$, zero twist and $\tau=10^{-80}$, use $U=U_N=e^{iN\tau A_N}M_N$. For any nontrivial finite real algebraic filter $F(X)=\sum_{m>0} c_m|\operatorname{Tr}X^m|^2$, the native intensity tangent theorem (native_unmarked_intensity_tangent_code.md, (1) with $k=1$ and angle vector $e_i-e_j$) makes all $g_i-g_j$ nonzero. This includes the actual normalized canonical window. The unmeasured *scalar value* alone does not determine $U$: the conclusion concerns its calibrated controls at the same pin. A single-date row also implies $p_m=\operatorname{Tr}U^m\ne0$ for every $m>0$, since a squared-modulus derivative vanishes at a zero.

**Positive density-one genuine Heisenberg separation from the bare propagator.** For each integer $m>0$ take the real scalar
\[
           F_m(X)=|\operatorname{Tr}X^m|/m .
\]
It is smooth wherever its trace is nonzero, including the actual pin and the bare reference: the exact TRACE1458/1867 decomposition of $M_N$ consists of eight copies of each full $T_j$-root grid ($T_j=5\cdot41^{j-1}$, $1\le j\le n$) and one singleton, all at the same rotation. Its power trace is that rotation to the $m$th power times $1+8\sum_{j:T_j\mid m}T_j$. At $U$, the gradient eigenvalues are
\[
       g_i=-\operatorname{Im}\{e^{-i\arg p_m}x_i^m\}.
\]
The previously established native Heisenberg-stride tracial arc discrepancy theorem (native_heisenberg_stride_folded_discrepancy_and_global_capacity.md) gives, uniformly over intervals of $B\ge L=\lfloor a\log N\rfloor$ consecutive positive integers, for all but $o(B)$ dates, discrepancy $D_*\le L^{-1/2+2/q}$ of the actual $x_i^m$, with its $q=\lfloor\sqrt{\log\log L}\rfloor$. Around each extremum of the rotated sine take a circle arc of radius $D_*+1/N$ in turns. Each contains at least one phase, so
\[
         2\ \ge\ \Gamma_m\ \ge\
           2\cos(2\pi(D_*+1/N))=2-O((D_*+1/N)^2)
\]
for large $N$. This bound is uniform even though $\arg p_m$ depends on the physical spectrum. The projective one-step distance of the actual and bare maps is $2-o(1)$: the fixed-word free-Haar limit (TRACE993, native_fixed_word_free_haar.md, already proved) gives the Haar spectral marginal of $K_N=U_NM_N^*$ by its fixed nonzero Fourier moments. Every fixed-length arc then contains a $K_N$ phase eventually, uniformly over arc centers by a fixed finite covering. A phase close to the antipode of every scalar gives the claimed operator distance. Applying (1) in the common physical basis to the unchanged $U_N$ and exact $M_N$ yields
\[
 \boxed{\quad
   \|G_m(U_N)-G_m(M_N)\|_{\mathrm{op}}
   +\|L_m(U_N)-L_m(M_N)\|_{2\to2}
           \ \ge\ 1/12-o(1) .\quad}                                \tag{4}
\]
The error and exception fraction are uniform over those intervals, in particular on *any fixed positive-width Heisenberg band* $[a_0N,b_0N]$. The same good dates have a globally stable inverse with constant $48/\Gamma_m=24+o(1)$. Neither assertion needs a lower bound on $|p_m|$ to bound this inverse **in terms of the specified derivative errors**. They do not give a dimension-free conversion from noisy intensity samples or finite pulse steps to those derivatives. No conclusion that the bare and true scalar intensities themselves differ by a fixed amount follows from (4). Nor do these operator jets alone prove the signed canonical remainder, a pointwise Heisenberg trace bound, or a sine-kernel limit.

**Precision scale for common-origin laws.** If the joint jet error on such a date is $o(1/N)$ for a unitary comparison, (1) gives projective operator error $o(1/N)$. Its full spectrum then matches the true spectrum with maximal angular error $o(1/N)$ after a common rotation: join the close unitaries by the unitary exponential of their relative principal logarithm; along the path eigenangle branches can be ordered continuously and have a.e. speed at most the operator norm of that logarithm (at degeneracy diagonalize the compressed Hermitian generator). Equivalently use analytic selfadjoint eigenbranches in local unitary charts. Couple the two origins by the same rotation. For a compactly supported Lipschitz observation on unfolded points the expected sum of the absolute changes is $o(1)$, since the uniform origin gives expected count equal to the fixed length of a slightly enlarged support. Thus subsequential common-origin weak point-process laws agree. This assertion alone concerns bounded weak convergence, not convergence of unbounded canonical energies.
