# Exact unitary Cayley refinement of averaged microscopic spectral-effect stability

Retain the arbitrary unitaries $A_N,B_N$ and common-turn-origin microscopic effects from native_trace_norm_microscopic_projector_intertwining.md (SHA256 a497319ca74b1fa807a3416db1038ceef64e5285322ec857dbdacc6ec5f1e402). Write $\epsilon=\|B_N-A_N\|_1$ in ordinary unnormalized trace norm. For all sufficiently large $N$ and $0<\epsilon\le1$, we improve the preceding effect and interval estimates:
\[
\begin{split}
 \int\|E_B(X;f)-E_A(X;f)\|_1\,dX
  &\le C_f\epsilon &&(f\in C_c^3(\mathbb R)),\\
 \int\|E_B(X;f)-E_A(X;f)\|_1\,dX
  &\le C_f\epsilon^{2/3} &&(f\text{ compactly supported Lipschitz}),\\
 \int\|P_B(X,I)-P_A(X,I)\|_1\,dX
  &\le C_I\sqrt\epsilon &&(I\text{ fixed finite union of bounded intervals}).
\end{split}                                                     \tag{1}
\]
Here complex $f$ is allowed; endpoint conventions are arbitrary, and constants depend on the fixed support and stated norms but not on $N,\epsilon$, or the unitaries. In the actual native near scalar-shift application of that paper, this upgrades (3) to $C_I\sqrt\epsilon$ and (4) to $C_{h,R}((\log N)^{-1}+\sqrt\epsilon)$ without a new dynamical assumption. The result remains an averaged operator-space comparison, not a local count moment, a full physical gradient bound, or a proof of BGS.

## Exact normal resolvent circle becomes a unitary

Fix $z>0$, set $c=N+z$ and $k=c^2-N^2=2Nz+z^2$. The scalar coordinate of the preceding local resolvent is $r_N(t)=[N\zeta-c]^{-1}$ for $\zeta=e^{2\pi it/N}$. Its affine transform
\[
 C_N(t)={k r_N(t)+c\over N}={c\zeta-N\over N\zeta-c}
\]
has modulus one exactly, since numerator and denominator have the same modulus. Its Möbius map of the unit circle is bijective (the fractional linear determinant is $N^2-c^2\ne0$). Hence
$C_A(X)=(kR_A(X,z)+cI)/N$ and $C_B(X)$ are genuine normal unitary matrices with exactly these transformed spectral values. The previous integrated trace-norm resolvent bound gives
\[
 \int\|C_B(X)-C_A(X)\|_1\,dX\le C_z\epsilon,                 \tag{2}
\]
because $k/N=2z+z^2/N$ is bounded. The affine constant cancels.

For a fixed compactly supported smooth $f$, let the scalar function $g_N$ on the ordinary unit circle be $g_N(C_N(t))=f(t)$, with the original unfolded coordinate $t$ in $[-N/2,N/2)$. It is well-defined and smooth across the unfolded seam for large $N$ because the support stays in a fixed bounded interval. On any fixed enlarged interval $[-K-1,K+1]$ around the support its angular inverse chart has derivatives of each fixed order bounded uniformly in $N$. To check this, direct differentiation gives
\[
 |C_N'(t)|=(2\pi k/N)|r_N(t)|^2,
\]
uniformly bounded above and separated below from zero there: both upper and lower bounds on the resolvent denominator are fixed positive constants on a fixed unfolded interval. Successive differentiation of the reciprocal, using $N(e^{2\pi it/N}-1)$ and its derivatives, gives uniformly bounded derivatives of each fixed order, and likewise of the local inverse by the chain rule. The angular derivative of a unit circle-valued curve has magnitude $|C_N'(t)|$, with nonzero fixed orientation on this arc. Choose an angular chart covering the support image, rotating its seam if needed; the original Möbius bijection ensures it is a proper arc. Outside that image $g_N$ is zero and all derivatives vanish for smooth compactly supported f. Thus for $j=1,2,3$ and $q=1,2$,
\[
 \|g_N^{(j)}\|_{L^q(\mathbb T)}\le C_{K,z}
      \sum_{\ell=1}^j \|f^{(\ell)}\|_{L^q(\mathbb R)}.       \tag{3}
\]
Rotation of the circular chart does not affect these norms or Fourier magnitudes. Derivatives here use turns; the constant $2\pi$ factors are absorbed.

For every circular $g$ with $\sum_{m\in\mathbb Z}|m||\widehat g(m)|<\infty$, exact Fourier functional calculus and unitary telescoping yield
\[
 \|g(C_B)-g(C_A)\|_1
    \le \left(\sum_m |m||\widehat g(m)|\right)\|C_B-C_A\|_1.
\]
Negative powers obey the same bound because inverse unitary difference has identical trace norm. With $g=g_N$, the two effects are exactly $E_B(X;f),E_A(X;f)$ by normal functional calculus. Thus
\[
 \int\|E_B(X;f)-E_A(X;f)\|_1\,dX
       \le C_z\epsilon\sum_m |m||\widehat g_N(m)|.            \tag{4}
\]
For fixed $C_c^3$ f, integrate by parts three times and use (3); the sum of $|m|^{-2}$ converges. This proves the first line of (1). No dimension-dependent eigenbasis or operator-Lipschitz theorem is used.

## Sharp-window and Lipschitz refinements

Let $f_\eta=1_I*\phi_\eta$ use a fixed smooth nonnegative compactly supported probability mollifier at scale $0<\eta\le1$, on the unfolded real line. The support stays in a fixed enlargement of I; it differs from the original interval indicator only in $O(\eta)$ endpoint collars and is bounded between zero and one. The distributional derivative of the finite union indicator is a bounded-total-variation finite signed endpoint measure. Hence $\|f_\eta'\|_1\le C_I$, $\|f_\eta''\|_1\le C_I/\eta$, $\|f_\eta'''\|_1\le C_I/\eta^2$. By (3) the corresponding $g_N$ has first and third derivative $L^1$ norms bounded by $C_I$ and $C_I\eta^{-2}$. Fourier integration by parts of orders one and three gives
\[
 \sum_{m\ne0}|m||\widehat g_N(m)|
       \le C_I\sum_{m\ge1}\min(1,\eta^{-2}m^{-2})
       \le C_I/\eta,
\]
by splitting at $m=\lceil1/\eta\rceil$. For each of the two matrices the integrated trace norm of the indicator effect minus the smoothed effect is at most $C_I\eta$, by exact origin intensity as in the preceding lemma. Combining (4) gives $C_I(\eta+\epsilon/\eta)$; choose $\eta=\sqrt\epsilon$. This proves the sharper interval estimate in (1). No sharpness of the exponent itself is asserted.

For compactly supported Lipschitz $f$, take $f_\eta=f*\phi_\eta$, whose sup difference from $f$ is $O_f(\eta)$, with fixed compact support enlargement. Exact intensity gives corresponding integrated trace-norm replacement cost $O_f(\eta)$ for each matrix separately. Its first derivative is bounded in $L^2$ uniformly, and second and third derivative $L^2$ norms are $O_f(\eta^{-1})$ and $O_f(\eta^{-2})$, respectively, by convolution of the weak first derivative against the mollifier derivatives. Formula (3) yields $\|g_N'\|_2=O_f(1)$ and $\|g_N'''\|_2=O_f(\eta^{-2})$. Cauchy–Schwarz and Parseval on frequencies up to $M=\lceil1/\eta\rceil$ and the high tail separately give
\[
 \begin{split}
 \sum_{0<|m|\le M}|m||\hat g_N(m)|&\le C_f\sqrt M,\\
 \sum_{|m|>M}|m||\hat g_N(m)|&\le C_f
           \Big(\sum_{|m|>M}|m|^{-4}\Big)^{1/2}\eta^{-2}
           \le C_f M^{-3/2}\eta^{-2}.
 \end{split}
\]
Thus weighted Fourier sum $O_f(\eta^{-1/2})$. Equation (4) and the two replacement costs give total $O_f(\eta+\epsilon\eta^{-1/2})$; choose $\eta=\epsilon^{2/3}$ to obtain the second line of (1).

The native application of the preceding trace-norm-proximity lemma uses only the integrated projection estimate and the unchanged log-time centered-observable stripe bound, so substituting the sharper projection estimate proves exactly the improved two assertions stated above. No prior occupancy cap, higher order local count, or growth of window lengths was needed.
