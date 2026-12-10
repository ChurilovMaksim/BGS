# Exact coordinate monomial rigidity at every nonzero algebraic kick

**BGS-TRACE-455 (scoped).**

Let \(N>100\) be odd, \(A_N\) the actual frozen kick generator, and \(U_N(\alpha)=e^{i\alpha A_N}M_N\), where \(M_N\) is the repository's bare metaplectic matrix. Write \(P_N(\alpha)_{xy}=|U_N(\alpha)_{xy}|^2\). For every nonzero real algebraic \(\alpha\) (in particular \(\alpha=N10^{-80}\)):

1. The only simultaneous coordinate permutation of rows and columns preserving \(P_N(\alpha)\) is the identity.
2. No pair of independent coordinate permutations can turn \(P_N(\alpha)\) into its transpose. In particular no monomial unitary, with or without complex conjugation, conjugates \(U_N(\alpha)\) to a row-dephased copy of its transpose or adjoint, even up to a scalar of modulus one.
3. Every matrix entry of \(U_N(\alpha)\) is nonzero. If \(V\) is monomial unitary and \(V^*U_N(\alpha)V=D U_N(\alpha)\) for a diagonal unitary \(D\), then \(V\) is scalar and \(D=I\). With an overall scalar allowed on the right the only extra freedom is a scalar \(D\) cancelled by it.

The conclusions concern changes of the physical coordinate basis by permutations and diagonal gauges. They are **not** basis-independent antiunitary symmetry classification, an isospectrality classification under arbitrary unitaries, or a uniform quantitative gap at large \(N\). In particular they prohibit a simple exact coordinate-conjugacy implementation of nontrivial site dephasing; they do not control the coherent high-charge trace.

## Exact algebraic reduction to the first intensity derivative

Each entry of \(A_N\) and \(M_N\) is algebraic. Being Hermitian, \(A_N\) has distinct eigenvalues \(\lambda_j\) listed once and algebraic projectors \(\Pi_j\): they can be written by Lagrange interpolation in \(A_N\), irrespective of multiplicities. Thus every entry of \(U_N(\alpha)\) is a finite linear combination of \(e^{i\alpha\lambda_j}\) with algebraic coefficients. Likewise for real \(\alpha\), \(P_N(\alpha)_{xy}\) is a finite exponential polynomial with frequencies \(\lambda_j-\lambda_k\); collect coincident frequencies before using independence. By [Lindemann–Weierstrass, Theorem 3.2 of the primary proof](https://arxiv.org/pdf/2306.14352), a finite exponential combination of distinct frequencies with algebraic coefficients cannot vanish at a nonzero algebraic \(\alpha\) unless it is the identically zero polynomial. This is the same exact input as in the [frozen algebraic spectral proof](frozen_algebraic_spectral_simplicity.md), but uses none of that result's simplicity or dimension restrictions. Since \(M_{xy}\ne0\) for every \(x,y\), the assertion about nonzero entries follows. Also, an intensity equality at the fixed algebraic kick would hold identically in the real coupling parameter, so it would hold for its derivative at zero. No approximation of the physical kick by zero is made.

## Two distinct Fourier planes for the two coordinate axes

Use \(e_N(v)=e^{2\pi i v/N}\) and bars on **integers** for modular inverses. Let \(\zeta=(-3+4i)/5\), and write complex conjugation using an overline applied to complex expressions. In the raw modular midpoint convention the off-diagonal entries of the actual kick generator are
\[
  (A_N)_{x,x+1}=\frac{\overline\zeta}{200}\,
       r((x+\bar2)/N),\qquad
  (A_N)_{x,x-1}=\frac{\zeta}{200}\,r((x-\bar2)/N),
\]
where \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\); all other off-diagonal entries vanish. The diagonal part is real. Define \(Q_{xy}=\operatorname{Im}[(A_NM_N)_{xy}/(M_N)_{xy}]\), so \(\partial_\alpha P_N(0)=-2Q/N\). Since
\[
 \frac{(M_N)_{x+l,y}}{(M_N)_{xy}}
 =e_N\!\left[\bar4 l(y-3x)-3\bar8 l^2\right],
\]
we have \(Q_{xy}=\operatorname{Im}(W(x)e_N(\bar4 y))\), with
\[
 W(x)=\frac{\overline\zeta}{200}e_N(-3\bar4 x)
        \left[c\,r((x+\bar2)/N)-\overline c\,r((x-\bar2)/N)\right],
 \qquad c=e_N(-3\bar8).
\]
This uses \(\operatorname{Im}(a e^{i\theta}+b e^{-i\theta})
=\operatorname{Im}((a-\bar b)e^{i\theta})\) and does not replace an ordinary-half kick by a modular one.

The support of \(r\) is \(K=\{0,\pm1,\pm6,\pm7,\pm8\}\) with all coefficients \(r_k\) real and nonzero. The \(x\)-frequencies of \(W\) are \(\bar4(4k-3)\), \(k\in K\), with coefficients
\[
 W_k=\frac{\overline\zeta}{200}r_k
             \left[c\,e_N(k\bar2)-\overline c\,e_N(-k\bar2)\right].
\]
The last purely imaginary difference vanishes exactly when \(4k-3=0\bmod N\), impossible for \(N>100\). The support is disjoint from its negative: an equality would give \(4(k+k')-6=0\bmod N\), impossible since its absolute value is below \(N\) and it cannot vanish as an integer. As a consequence \(\sum_x W(x)^2=0\). The real vectors \(\operatorname{Re} W\), \(\operatorname{Im} W\) are orthogonal with equal positive squared norm. Thus \(Q\) has rank two, its row plane is the regular polygon harmonic plane
\[
 S=\operatorname{span}_{\mathbb R}\{\operatorname{Re}e_N(\bar4 y),
                                     \operatorname{Im}e_N(\bar4 y)\},
\]
and its column plane is \(T=\operatorname{span}_{\mathbb R}\{\operatorname{Re}W,\operatorname{Im}W\}\).

The orthogonal projection onto \(S\) has constant diagonal \(2/N\). The projection onto \(T\) has diagonal proportional to \(|W(x)|^2\), which is not constant: its Fourier frequency \(16\) appears uniquely from \(k=8,k'=-8\) and has a nonzero coefficient. There is no aliasing of frequencies in \([-16,16]\) for these moduli. A permutation of coordinates preserves the multiset of projection diagonal entries. Hence no permutation can take \(S\) to \(T\), ruling out \(Q^{\mathsf T}\) obtained even by independent row and column permutations. By the algebraic reduction, the transposition assertion holds at the physical algebraic kick. Taking absolute entries of a monomial conjugacy, and using that transpose and adjoint have the same entry magnitudes, proves the corresponding consequence.

## Common row-column preservers and the chiral obstruction

If a common permutation \(\sigma\) of row and column coordinates preserves \(Q\), it preserves its row plane \(S\). The induced real map on \(S\) is orthogonal, since a permutation preserves the counting inner product and the chosen cosine/sine basis has equal norms and orthogonal vectors. Therefore the regular \(N\)-gon of evaluations is rotated or reflected:
\[
       \sigma(x)=s x+b,\qquad s\in\{1,-1\},\quad b\in\mathbb Z/N .
\]
In the two-dimensional Fourier expansion of \(Q\), the positive-\(y\) modes are
\[
       v_k=\big(\bar4(4k-3),\bar4\big),\qquad k\in K .
\]
Their coefficients \(q_k=W_k/(2i)\) are nonzero real multiples of \(\overline\zeta\). Thus on opposite modes the ratio of positive to conjugate coefficients is the same for all \(k\):
\[
        q_k/\overline q_k=\overline\zeta^{\,2}=(-7+24i)/25 .
\]
For the simultaneous translation \(s=1\), the mode with \(k=0\) requires \(e_N(-\bar2 b)=1\), so \(b=0\). For a reflection \(s=-1\), the same mode is exchanged with its negative and would require \(q_0/\overline q_0\) to be an \(N\)-th root of unity. This is impossible: its sum with its inverse is \(-14/25\), a rational noninteger, whereas the sum of two roots of unity is an algebraic integer. This eliminates every nontrivial common permutation at the derivative level, and then at the fixed algebraic kick.

Finally, if \(V^*U_NV=D U_N\) is a monomial conjugacy, magnitudes force the permutation part of \(V\) to be the identity, so \(V=\operatorname{diag}(v_x)\). The diagonal matrix entries of the identity force \(D_{xx}=1\) because \(U_{xx}\ne0\); then all off-diagonal entries force \(v_y/v_x=1\). The scalar-modified conclusion follows by absorbing that scalar into \(D\). This argument does not compare arbitrary isospectral \(D U_N\) to \(U_N\); only the explicitly monomial conjugacies have been excluded.
