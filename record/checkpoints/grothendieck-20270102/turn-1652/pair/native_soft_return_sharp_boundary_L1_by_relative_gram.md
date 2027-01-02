# Natural square-root full boundary L¹ trace bound for the actual soft return

**Native scope.** The unchanged soft moving-ball return S(z) of 08984e0f, fa1479c6, 9cb55550 and fef07bd1, with one common uniform Θ and actual C=AW(g), $a=\operatorname{Tr}C/N$, $r=Na$, $\bar b=\operatorname{Tr}(C(I-C))/N\asymp a$. This removes the remaining logarithmic factor in the full boundary L¹ trace bound by using relative quantum time-average concentration in a mesoscopic reciprocal window. It does not bound the full L² form factor or assert Sine₂.

## 1. Relative Gram surgery on high-Cayley Schur vectors

Put $B=C(I-C)$. Use the actual estimates of 9cb55550 §2 for both C and B, with one T=c log N:
$$\sigma^2=a^{-2}(\|K_T(C)-aI\|_{2,N}^2+\|K_T(B)-\bar b I\|_{2,N}^2)\le(\log N)^{-1+o(1)},$$
where $K_T$ is conjugation averaging by U. In particular $\bar b/a$ has a uniform positive lower bound. Let t≫1 and R≫1 with $TR/t=o(1)$ (eventual range below). For each Θ take near original U eigenphases of principal distance at most R/t (small eventually), let Ψ be their orthonormal columns, and write $\mathcal M=\operatorname{Ran}M$, $M=a^{-1/2}C^{1/2}\Psi$. The Gram matrices on this list are
$$G=a^{-1}\Psi^* C\Psi,\qquad G_B=a^{-1}\Psi^*B\Psi.$$
The exact time-average multiplier in U's eigenbasis is $1+o(1)$ uniformly between these near phases (difference ≤2R/t). Uniform origin inclusion probability for any two entries is at most C R/t. Therefore, exactly as the Gram estimate of 08984e0f §2,
$$E_\Theta(\|G-I\|_{\rm HS}^2+\|G_B-(\bar b/a)I\|_{\rm HS}^2)\le C(NR/t)\sigma^2.\tag{1}$$
No count-rate assumption on the original eigenangles is used; only their exact uniform-origin first intensity. Let P_good be the intersection of the good eigenspaces of G and G_B, taking for G the spectral interval [1/2,3/2], and for G_B the centered interval of radius $\bar b/(2a)$ about $\bar b/a$. Its codimension b_bad within the near list is bounded by the squared Frobenius quantities in (1) times a fixed constant. On the good intersection, M has a lower and upper norm bound, and
$$\langle Mv,(I-C)Mv\rangle=v^*G_Bv\ge c\|Mv\|^2.$$
Thus on the good image $\mathcal M_g=M\operatorname{Ran}P_{\rm good}$ the positive loss I−C has a uniform lower quadratic bound. This image has full good dimension; $\mathcal M\ominus\mathcal M_g$ has dimension at most b_bad even if G has a nontrivial nullspace.

Now use **unitary Schur vectors of the exact nonnormal Cayley** $K_C=I-C+iH_C$ at this Θ. Write the upper triangular representation R and its eigenvalues $\kappa_j=x_j+i y_j$ in any order. If v_j is the j-th orthonormal Schur vector, then
$$\|(K_C-\kappa_j)v_j\|\le2,\qquad x_j=\langle v_j,(I-C)v_j\rangle\in[0,1].\tag{2}$$
Indeed in the Schur basis the residual is the strictly upper part of its column, whose entries are twice the corresponding off-diagonal entries of $\Re R$; $\|\Re K_C\|\le1$. In particular $\|(H_C-y_j)v_j\|\le3$.

Split the exact Hermitian H_C into near original phases and far phases. The near part has range in $\mathcal M$ regardless of possible Gram degeneracy; the far part has norm at most C t/R by the cotangent bound on the complementary arcs and C≤I. For any Schur vector with $|\kappa_j|\ge t\ge2$ (hence $|y_j|\ge t/2$), project the residual inequality onto $\mathcal M^\perp$ to obtain
$$\|P_{\mathcal M^\perp}v_j\|\le C/R+C/t.$$
This is a norm estimate for each **orthonormal** Schur vector, not a claim that nonnormal eigenvectors are orthogonal. Choose a fixed small η>0. For R,t sufficiently large, if such a vector has projection norm ≤η onto $\mathcal M\ominus\mathcal M_g$, then it is within O(η)+o(1) of the good image and its loss $x_j=\|(I-C)^{1/2}v_j\|^2$ is at least a fixed c_*>0 by the good quadratic bound and triangle inequality. Hence every high κ with $x_j<c_*$ must have projection norm >η onto a subspace of rank ≤b_bad. Since the Schur vectors are orthonormal, their number is at most $b_{\rm bad}/\eta^2$. Taking expectations in (1),
$$E_\Theta\#\{|\kappa_j|\ge t,\ \Re\kappa_j<c_*\}\le C(r/t)\,R\sigma^2/a.\tag{3}$$
This is a mesoscopic averaged exceptional-loss count, not the false assertion that each original eigenvector has uniform phase-space mass.

## 2. Remove the logarithmic cusp excess in the averaged boundary skin

By fef07bd1 the actual uniform cusp is $1-|\xi|\ge c\sin^2(\arg\xi/2)/J$ for J=O(log N). In the skin $|\xi|\ge1-\varepsilon$ with $0<\varepsilon\le A\log N/r$ (fixed A), each Cayley eigenvalue has $|\kappa|\ge t_0=c/\sqrt{J\varepsilon}$ for large N. This threshold tends to infinity polynomially uniformly on the stated range. Take $R=(\log N)^{1/10}$ in §1; then $TR/t_0=o(1)$ uniformly and $R\sigma^2\sqrt J/a=o(1)$.

Separate the skin into κ with $x=\Re\kappa\ge c_*$ and the others. For the former the exact Cayley identity
$$1-|\xi|^2=4x/|\kappa+1|^2$$
and $1-|\xi|^2\le2\varepsilon$ imply $|\kappa|\ge c'/\sqrt\varepsilon$. The universal dimension-free weak count fef07bd1 (1) bounds their expected number by $C r\sqrt\varepsilon$. The exceptional small-x subset has count bounded by (3) at t=t0, giving $C r\sqrt{J\varepsilon}\, R\sigma^2/a=o(r\sqrt\varepsilon)$. Thus
$$E_\Theta\#\{|\xi|\ge1-\varepsilon\}\le C r\sqrt\varepsilon\qquad (0<\varepsilon\le A\log N/r).\tag{4}$$
All constants uniform for the actual moving aperture center and proportional induced scales. This is an averaged skin improvement; it does not assert that every eigenvalue has the improved cusp, and it does not impose local pair count UI.

Finally for $k\asymp r$, use the layer-cake triangle inequality of fef07bd1. In the range of (4), integration of $k(1-\varepsilon)^{k-1} Cr\sqrt\varepsilon$ is at most $Cr/\sqrt{k}$. Beyond that range use the trivial N count and choose A larger than the fixed inverse lower proportional ratio k/r to make $N(1-A\log N/r)^k=o(1)$. This proves the natural full-boundary cap
$$\boxed{\quad E_\Theta|\operatorname{Tr}S(e^{-i\Theta})^k|\le E_\Theta\sum_\xi|\xi|^k\le C\sqrt r,\qquad k\asymp r.\quad}\tag{5}$$
The same bound for the sum of $|\xi|^{2k}$ follows by taking 2k. However an L² bound for the signed trace does not follow from a bound on either of those first moments: the cross terms of the skin count and phase oscillations are exactly the missing native statistic. The canonical J2 and common-origin Sine₂ remain open.
