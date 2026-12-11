# The exact shrinking-kick symmetry crossover in the native equal-occupation ramp

**BGS-TRACE-448 (scoped).**

For odd \(N\) let \(M_N\) be the original bare metaplectic matrix, \(A_N\) the unchanged frozen Weyl generator, \(\alpha_N=N\tau_N\) and \(U_N(\alpha_N)=e^{i\alpha_N A_N}M_N\). Let \(L_{m,N}(\alpha)\) be the complete, once-counted contribution of all equal-occupation trace pairs defined in [the fixed-kick ramp theorem](physical_native_equal_occupation_ramp.md), including repeated labels. If \(m\to\infty\), \(m=o(N^{1/16})\), \(\alpha_N\to0\), and \(m\alpha_N^2\to s\) in \([0,\infty]\), then
\[
  \frac{L_{m,N}(\alpha_N)}{m}\longrightarrow 1+e^{-s/10000}.
\]
The same result holds if only simple paths are included. In particular the forward/reverse slope goes from \(2\) to \(1\) at \(|\tau_N|\asymp (N\sqrt m)^{-1}\), with the physical coefficient \(10^{-4}\) under the repository's dimensionless kick convention. This evaluates only the equal-occupation sector (or equivalently the phase-averaged form factor); it is not a full COE/CUE crossover for the unrandomized spectrum.

## A uniform exact saddle for bounded quantum-scaled kick

Write the bare entries as \(M_{xy}=N^{-1/2}e_N[-\bar8(3x^2-2xy+3y^2)]\), where \(e_N(q)=e^{2\pi i q/N}\) and bars denote inverses in the odd-modulus ring. The ordinary-half Weyl operator at \((k,l)\) is
\[
 (\mathsf W_N(k,l)\psi)(x)=(-1)^{kl}e_N(k(x+\bar2l))\psi(x+l).
\]
Thus dividing \((\mathsf W_N(k,l)M)_{xy}\) by \(M_{xy}\) gives a unit phase independent of \(x,y\), times the character \(e_N[\bar4((4k-3l)x+ly)]\). Weyl multiplication gives one Weyl operator times a unit scalar, so the absolutely convergent exponential series gives \(U_{xy}/M_{xy}\) a discrete Fourier expansion on \((\mathbb Z/N)^2\) of \(\ell^1\)-norm at most \(e^{|\alpha|\|a\|_W}\) for the actual symbol \(a\). This estimate is uniform over all odd moduli and includes frequency aliasing. In particular all \(|U_{xy}|\le C/\sqrt N\) for bounded \(\alpha\).

Apply this expansion to the seven signed factors of the two-variable exclusive-edge saddle of the fixed-kick proof. The bare signed diagonal quadratic coefficients cancel, and the sole selected exclusive edge leaves a mixed coefficient \(c=\pm\bar4\), a unit. The exterior labels and every Fourier monomial add only linear terms. For all \(A,B\) in the ring,
\[
 \left|\sum_{x,y\bmod N} e_N(cxy+Ax+By)\right|=N :
\]
summing in \(x\) fixes the unique \(y\) with \(cy+A=0\). The Fourier norm of all seven factors remains bounded by \(e^{7|\alpha|\|a\|_W}\). Their prefactor \(N^{-7/2}\) therefore gives exactly the same \(O(N^{-5/2})\) saddle estimate with uniform constants. No stationary phase or uniform classical-kick approximation is used.

The positive factorial envelopes, graph extraction, remaining substochastic corridors, arrangement sum, and repeat estimates now give, uniformly in bounded \(\alpha\) as long as \(m/N^{1/16}\to0\),
\[
 \frac{L_{m,N}(\alpha)}m
    =\operatorname{Tr}(P_N(\alpha)^m)+\operatorname{Tr}(R_N(\alpha)^m)+o(1),
 \qquad
 \frac{L_{m,N}-L_{\rm simple}}m=o(1),
\]
where \(P_{xy}=|U_{xy}|^2\) and \(R_{xy}=U_{xy}\overline{U_{yx}}\). For the forward part \(P=J+O_{\mathrm{op}}(|\alpha|)\) by the same uniform entry expansions, \(J=uu^*\), \(u=N^{-1/2}\mathbf1\). Since \(PJ=JP=J\) and \(\|P\|_F=O(1)\), \(\operatorname{Tr} P^m\to1\).

## Uniform reversal eigenvalue and exact Fourier coefficient

The Hermitian \(R_N(\alpha)\) is \(J\) at zero, with a uniform analytic expansion on a fixed real neighborhood of zero,
\[
 R=J+\alpha R_1+\alpha^2R_2+O_{\mathrm{op}}(|\alpha|^3).
\]
Indeed every derivative and remainder entry after multiplying by \(N\) is uniformly bounded by the exponential Fourier bound on a fixed complex disk, using the holomorphic continuation \(\overline{U_{yx}(\bar\alpha)}\) of the conjugate branch. The eigenvalue \(\lambda_N(\alpha)\) near \(1\) is simple and all other eigenvalues have magnitude \(O(|\alpha|)\). The scalar Schur complement of the \(u^\perp\) block gives
\[
 \lambda_N(\alpha)=1+\alpha\langle u,R_1u\rangle+
 \alpha^2\bigl(\langle u,R_2u\rangle+\|(I-J)R_1u\|^2\bigr)+O(|\alpha|^3),
\]
uniformly: the off-diagonal block starts at order \(\alpha\) and the complement resolvent there is \(I+O(|\alpha|)\). Set \(b_{xy}=(A_NM)_{xy}/M_{xy}\). Then \(R_{1,xy}=(i/N)(b_{xy}-\overline{b_{yx}})\). There is also the exact scalar identity
\[
 \langle u,Ru\rangle=1-\frac{\|U-U^{\mathsf T}\|_F^2}{2N},
\]
using unitarity, so the linear coefficient vanishes and \(\langle u,R_2u\rangle=-\tfrac12\operatorname{Avg}_{x,y}|b_{xy}-b_{yx}|^2\).

## General symmetric-flat response, and evaluation at the physical symbol

The following response identity holds for **every** symmetric flat unitary \(M\), without a cat-map hypothesis, and every Hermitian kick generator \(A\). Put \(b=(AM)/M\) entrywise, \(r_x=\operatorname{Avg}_y b_{xy}=A_{xx}\), and \(c_x=\operatorname{Avg}_y b_{yx}=(M^*AM)_{xx}\). These identities follow from flatness \(|M_{xy}|^2=1/N\) and unitarity; in particular \(r_x,c_x\) are real. Define \(d_x=r_x-c_x\), which has zero mean. Then
\[
  \kappa_N =\frac12\operatorname{Avg}_{x,y}
       |b_{xy}-b_{yx}-(d_x-d_y)|^2 .
\]
Indeed the formula for \(R_1\) gives \(\|R_1u\|^2=\operatorname{Avg}_x d_x^2\). The antisymmetric residual \(b_{xy}-b_{yx}-(d_x-d_y)\) has zero row and column means, so it is orthogonal to the subtracted gradients, whose squared mean is \(2\operatorname{Avg}_x d_x^2\). Combining the uniform expansion with the scalar identity yields exactly \(\lambda_N(\alpha)=1-\kappa_N\alpha^2+O(|\alpha|^3)\); the remainder is uniform under a uniform disk bound on \(\sqrt N\,|U_{xy}|\). In particular \(\kappa_N=0\) holds exactly when the antisymmetric part of \(b\) is a pure coordinate gradient. An arbitrary real diagonal generator obeys this, as expected from the exact diagonal conjugation of the reversal contraction in that case.

Let \(d(x)\) be the zero-mean pure-position part of the ordinary-half symbol on the grid, and write \(b(x,y)=d(x)+w(x,y)\) with \(w\) the \(l=\pm1\) modes. For every odd \(N>100\) the integer frequency pairs relevant here and their transposes alias only when they coincide over the integers: their entries before multiplication by \(\bar 4\) have absolute value below \(50\). A mixed character has both frequencies nonzero, since \(l=\pm1\) and \(4k-3l\ne0\). Consequently \(w\) has zero row and column means. The pure-position part \(d(x)\) is real with zero mean, the latter by the subtracted symbol constant. Hence \(\|R_1u\|^2=\operatorname{Avg}_x d(x)^2\), which cancels the pure-position contribution from \(\tfrac12\operatorname{Avg}|b-b^{\mathsf T}|^2\). The mixed term is orthogonal to the pure-position difference.

For \(l,l'\in\{-1,1\}\), coincidence with a transposed mixed character requires \(4k-3l=l'\), \(4k'-3l'=l\). These equations permit only \(l=l',\, k=k'=l\), so precisely two mixed coefficients are unchanged under transpose. All other characters are orthogonal to the transposed mixed expansion. The surviving coefficient is exactly
\[
 \kappa = \tfrac12\operatorname{Avg}|w-w^{\mathsf T}|^2
       = \frac{2(9/4)-2(1/4)}{200^2}=\frac1{10000}.
\]
Here \(r(q)=(1-\cos 14\pi q)(1+\cos2\pi q)\) has coefficients \(1\), \(1/2\) at \(\pm1\), \(-1/2\) at \(\pm7\), and \(-1/4\) at each of \(\pm6,\pm8\); the half shift and the literal complex phase have unit-modulus effects only. A matching mixed character is itself symmetric, with no possible uncancelled constant phase in its transpose. This finite orthogonality identity is exact in every sufficiently large odd modulus, composite or prime.

Thus \(\lambda_N(\alpha)=1-\alpha^2/10000+O(|\alpha|^3)\) uniformly. Since \(R\) has uniformly bounded Frobenius norm, its other eigenvalues contribute \(O((C|\alpha|)^{m-2})\) to \(\operatorname{Tr}R^m\). If \(m\alpha^2\to s<\infty\), use \(m|\alpha|^3\to0\) in the logarithm; if \(m\alpha^2\to\infty\), use \(\lambda_N(\alpha)\le1-\alpha^2/20000\) eventually. This yields the stated crossover without approximating the full original trace.
