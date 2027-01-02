# Explicit two-hole multipliers and a polynomial-time one-compression estimator for the literal unheated canonical band

Let \(H=N-1\), \(N\ge2\), \(m\ge N\). Start with Fourier occupations \(0,\ldots,H\), remove two **distinct** sites \(a,b\) and insert \(a+m,b-m\). The sorted new occupations are the Weyl exponents of a balanced irreducible signature. Let \(q_{a,b,m}\) be its exact fraction fixed by \(\operatorname{diag}(\mathbb T,1,\dots,1)\). Write \(c=H-b\). Then
\[
 q_{a,b,m}=\frac{H m^2/(2m-H+a+c)+ac}{(m+a)(m+c)}
         >\frac{H}{2(m+H)}.                                           \tag{1}
\]
The right constant is attained as a continuum infimum at the edges of the occupation square. No cancellation of large Weyl dimensions is needed to evaluate (1). In particular all modes actually used for the post-Heisenberg \(V_N\) have
\(q^{-1}\le 2(1+7N/(4H))=11/2+O(1/N)\).
There is an exact-arithmetic algorithm using \(O(N^4)\) operations and \(O(N^2)\) working memory to compute the unbiased single-compression estimator of \(V_N\). It uses **only** the measured compression polynomial, no second port, no original determinant, no closed eigenvectors and no numerical solving for individual completed eigenangles. The operation count is not a floating-point conditioning or algebraic bit-complexity guarantee.

## 1. Two nonpositive Weyl knots supply the entire invariant mass

For any strictly distinct descending integral Weyl exponents \(\ell=\lambda+(H,H-1,\ldots,0)\), specialization in one nontrivial torus coordinate gives
\[
 \frac{\chi_\lambda(\operatorname{diag}(z,1,\ldots,1))}{d_\lambda}
  = \frac{H!}{(z-1)^H}\sum_{l\in\ell}\frac{z^l}{\prod_{u\in\ell,\ u\ne l}(l-u)} . \tag{2}
\]
Indeed in the Weyl alternant let the other \(N-1\) arguments tend successively to 1. The derivative rows have consecutive polynomial degrees \(0,\ldots,N-2\) in the exponents and unit leading coefficients, leaving Vandermonde cofactors when the \(z\)-row is expanded. The normalization is fixed by the same expansion for the vacuum exponents and the dimension formula; equivalently the divided difference of the vacuum exponential equals \((z-1)^H/H!\). Both sides are Laurent polynomials with the removable singularity at \(z=1\). This standard Weyl specialization, not a new character identity, includes signatures of either sign.

The multiplier \(q\) is the Laurent constant term. Expand \((z-1)^{-H}=(-1)^H\sum_{j\ge0}\binom{H+j-1}{H-1}z^j\) in a punctured neighborhood of zero. Only nonpositive knots \(l\) can contribute. In the actual two-hole band those are \(-d=b-m<0\), \(d=m-b\), and possibly 0 if \(a,b>0\). The negative knot gives
\[
 H!\binom{H+d-1}{H-1}\frac{(a+d)(b+d)}
          {(m+a+d)\prod_{s=0}^{H}(s+d)}
 =\frac{H m(m+a-b)}{(2m+a-b)(m-b)(m-b+H)} .
\]
When present, the zero knot contributes \(-ab/[(m-b)(m+a)]\), since precisely one other knot is negative. The same formula is zero exactly when that knot was removed. Subtract and simplify with \(c=H-b\); the result is the positive rational expression (1).

Set \(t=m/H>1\), \(u=a/H,\ v=c/H\). The exact scaled answer is
\[
      q=[t^2/(2t-1+u+v)+uv]/[(t+u)(t+v)] .
\]
On each line \(s=u+v\), this is nondecreasing in \(p=uv\): after clearing positive denominators the derivative sign is \(t^2+ts-t^2/(2t-1+s)>0\). The smallest feasible product is 0 for \(s\le1\) and \(s-1\) for \(s\ge1\). On the former edge the answer \(t/[(2t-1+s)(t+s)]\) decreases to \(1/[2(t+1)]\). On the latter edge \((t+s-1)/[(2t-1+s)(t+1)]\) increases from that value. Equality requires \((u,v)=(0,1)\) or \((1,0)\), both forbidden by \(a\ne b\). At \(a=0,b=1\) and \(m/H\to t\ge1\) the bound is approached as \(N\to\infty\), so the coefficient here is not an artifact of the entropy proof. The result refines 3084cdbd for these actual characters, not for all signatures on the band.

## 2. A signed minor computation involving only the measured polynomial

The old exact signed character expansion of the unheated observable is already on main in [native_lower_secular_channel_exact_rational_characters_and_cue_hs_scale.md](https://github.com/ChurilovMaksim/BGS/blob/fd8671b0ac0ce5bf057b6aa3c887b1f2d1163c5e/mathematics/fixed-map/native_lower_secular_channel_exact_rational_characters_and_cue_hs_scale.md), §1 and (1)–(2) (including the existing CUE scaling constant \(2008/105\)). Here we use its elementary two-column alternant form, with separate holes assigned to the two signs. Multiplying the vacuum alternant by \(p_m\) sums alternants in which one exponent is raised by \(m\); multiplying by \(p_{-m}\) then lowers one exponent by \(m\). This follows termwise by distributing the power sum in the determinant permutation expansion, and remains valid after the first shift. If it is the same column these \(N\) terms restore the vacuum. Otherwise the new exponents lie outside the vacuum interval, so the resulting alternant, divided by the original Vandermonde, is the signed true character of the two-hole signature. Multiplicities of the input eigenangles are covered by symmetric-polynomial continuity.

For any monic closed characteristic polynomial \(P\) of degree \(N\) with unimodular constant and roots on the circle, let \(C\) represent multiplication by \(z\) in \(\mathbb C[z]/P\) in the ordered basis \(1,z,\dots,z^{H}\). For \(a\ne b\) the signed character above, including the correct permutation sign, equals the following stable algebraic expression at repeated eigenvalues (not a numerical stability claim):
\[
 M_{abm}(C)=(C^m)_{aa}(C^{-m})_{bb}-(C^m)_{ba}(C^{-m})_{ab}.          \tag{3}
\]
For distinct eigenvalues, evaluate base monomials at all eigenvalues, replace columns \(a,b\) by the evaluations of \(z^{a+m},z^{b-m}\), and divide by the original Vandermonde: elementary column reduction gives the principal two-column minor (3). The expression extends identically on the compact roots, since only the nonzero constant coefficient is inverted. In particular \(|p_m|^2=N+\sum_{a\ne b}M_{abm}(C)\).

Given the genuine measured monic row \(Q\), form \(P_z=z_{\rm poly} Q+z Q^*\), where \(z\in\mathbb T\) is the missing constant and \(z_{\rm poly}\) denotes the characteristic variable. Put \(C_z=C(P_z)\). For \(M=\lfloor 7N/4\rfloor\), let \(z_j=e^{2\pi i j/(M+1)}\), \(j=0,\ldots,M\). The actual estimator from 48c78184 is exactly
\[
 T_N(Q)=v_N+\frac{1}{N^2(M+1)}
   \sum_{j=0}^{M}\ \sum_{N\le m\le M} w(m/N)
                 \sum_{a\ne b}\frac{M_{abm}(C_{z_j})}{q_{a,b,m}},       \tag{4}
\]
where \(v_N=N^{-1}\sum_{N\le m\le M}w(m/N)\). Every \((a,b)\) uses its own true invariant fraction. In real arithmetic take the real part of the final expression: conjugate signatures and exact integration make the imaginary part zero. Conditional expectation in the genuine physical Haar port gives \(V_N(U)\) for every fixed \(U\), by the exact orbital-character identity \(BA\chi=q_\lambda\chi\). The reference variance is at most \(2(1+7N/(4H))\operatorname{Var}_{\rm CUE} V_N\) by the exact \(L^2\) norm formula: if the same signature occurs for different clocks, combine its coefficients first; it has the same true multiplier on each occurrence. This neither bounds the individual-native input variance nor evaluates its deterministic form factor.

To verify exact quadrature without a coefficient-conditioning assumption, \(C_z\) is a shift plus a single affine-in-\(z\) companion column. Its inverse is a backward shift plus one column with coefficients affine in \(z^{-1}\), since \(P_z(0)=z\). Thus every entry of \(C_z^m\) is a polynomial in \(z\) of degree at most \(m\), and every entry of \(C_z^{-m}\) is a polynomial in \(z^{-1}\) of degree at most \(m\). Each product in (3) has frequencies from \(-m\) to \(m\); a uniform grid of \(M+1\) points integrates its constant coefficient *exactly*. No phase grid of exponential length, and no integration over an \((N-1)\)-dimensional simplex, is involved. Form \(Q\)'s coefficients from its roots with \(O(N^2)\) arithmetic if needed. For each of the \(O(N)\) phases successively update the full \(C_z^{\pm m}\), initialized at identity: multiplying by a shift plus rank one costs \(O(N^2)\) per step, and accumulating all \(N(N-1)\) entries of (3),(1) costs another \(O(N^2)\). Stream the \(O(N)\) exponents and phases using only \(O(N^2)\) active workspace; the binomial WCF or a large determinant is not part of this algorithm. The cost model allows exact unit phases/complex arithmetic; blind finite-precision claims in the presence of ill-conditioned companion powers would be unjustified. The separate positive all-completion certificate 557a70d8, rather than this exact signed estimator, supplies the proven adversarial root-noise guarantee.
