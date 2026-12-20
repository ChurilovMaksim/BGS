# Exact noncancellation of the native disjoint-position sector

**BGS-TRACE-985.** Let \(N=41^n\), \(n\ge2\), and let \(U(t)=e^{itA_N}M_N\) use the exact zero-boundary matrices of the [fixed model](fixed_map_path_model.md), with physical parameter \(t=N10^{-80}\). For a rooted cyclic word \(x\) of length \(m\), set \(a_t(x)=\prod_j U(t)_{x_{j+1},x_j}\). Define the complete signed disjoint-position subtotal
\[
  D_{m,N}(t)=
  \sum_{\mathrm{supp}(x)\cap\mathrm{supp}(y)=\varnothing}
  a_t(x)\overline{a_t(y)} .
\]
This condition is equivalent to having no equal coordinates at any relative cyclic alignment. It is a subset of the strict far sector, not the entire sector. For \(m=kN/41\), \(52\le k\le71\), \(k\ne66\), we have \(D_{m,N}(t)\ne0\) at every nonzero real algebraic \(t\), in particular at the fixed pin. The theorem does not determine the sign, magnitude, or asymptotic size there.

## 1. Bare orbit count and fixed-coupling transfer

Write \(p=41\), \(P=N/p\), and \(e_N(q)=\exp(2\pi iq/N)\). The bare word weight is \(N^{-m/2}e_N(Q(x))\), where
\[
 Q(x)=-8^{-1}\sum_j(3x_{j+1}^2-2x_{j+1}x_j+3x_j^2)\pmod N.
\]
Common translation by \(h\) changes \(Q(x)\) by \(-h\sum_j x_j-2^{-1}m h^2\). The action on pairs is free, with representative \(x_0=0\). Summing common translations gives
\[
 F:=N^{m-1}D_{m,N}(0)
  =\sum_{\substack{x_0=0,\ \mathrm{supp}(x)\cap\mathrm{supp}(y)=\varnothing\\
                        \sum x=\sum y\pmod N}} e_N(Q(x)-Q(y)).
\]
Write \(F=f(\zeta_N)\), where \(f\) has integer coefficients given by the gauged counts. If \(F=0\), the cyclotomic polynomial \(\Phi_N\) divides \(f\); then \(p=\Phi_N(1)\) divides \(f(1)\).

Independent rotations of each word by \(k\) induce a \(C_P\times C_P\) action on the gauged pairs, because rotations commute with common translations. Under an \(x\)-rotation the representative is obtained by subtracting the new \(x_0\) from both words. A fixed pair must have this subtraction zero since the unrotated \(y\) has every coordinate unchanged. Thus the joint fixed points are exactly the pairs with both words \(k\)-periodic. Modulo \(p\), nontrivial orbits vanish from the count. The surviving length-\(k\) blocks have the sum constraint only modulo \(p\), after dividing out \(P\).

Now independently translate each nonzero mod-\(p\) residue fiber by \(p\), applying the same fiber permutation to both words. This also gives a \(p\)-group: it preserves disjointness, the fixed root color \(x_0=0\), and the sum constraint mod \(p\). Fixed pairs use only the zero fiber, where the congruence is automatic. Counting its \(P\) possible colors with one prescribed root color gives \(\chi_{K_{k,k}}(P)/P\), since disjoint supports are exactly proper colors on the two shores of the complete bipartite graph. This is congruent to \(\chi'_{K_{k,k}}(0)\pmod p\). With \(S(k,i)\) the Stirling numbers of the second kind, the coloring formula
\[
 \chi_{K_{k,k}}(q)=\sum_{i=1}^{k} S(k,i)(q)_i(q-i)^k
 =\sum_{i,j=1}^{k} S(k,i)S(k,j)(q)_{i+j}
\]
and \((q)_a'|_{q=0}=(-1)^{a-1}(a-1)!\) give the following residues for \(k=52,\ldots,71\):
\[
 11,36,6,13,29,7,29,3,10,7,15,15,4,16,0,39,38,21,34,16 .
\]
Thus \(F\ne0\) except where the test is inconclusive, \(k=66\).

The matrices \(A_N,M_N\) have algebraic entries. The distinct spectral projections of Hermitian \(A_N\) are polynomial expressions in \(A_N\) with algebraic coefficients, including when eigenspaces have multiplicity. For real \(t\), the finite sum \(D_{m,N}(t)\) therefore has an expansion \(\sum_\lambda c_\lambda e^{it\lambda}\) with distinct real algebraic frequencies and algebraic coefficients, collecting equal frequencies first. The nonzero bare value ensures at least one collected coefficient is nonzero. For nonzero algebraic \(t\), the exponents \(it\lambda\) are distinct algebraic numbers. [Lindemann–Weierstrass, as stated by Popescu, Theorem 3.2](https://arxiv.org/pdf/2306.14352v2) proves their exponentials linearly independent over the algebraic numbers. This proves nonvanishing at the fixed pin, with no quantitative estimate from this transfer.

## 2. A quantitative corollary at zero coupling only

For \(k=60\), put \(B_N=N^{-2}[(N)_4 3^{N-4}+2(N)_3 3^{N-3}+(N)_2 3^{N-2}]\). Then
\[
                       |D_{m,N}(0)|\ge\frac{18}{N^{2m-2}B_N}.
\]
Indeed the multiplicity of each exponent \(q\) in \(F\) is invariant under multiplying \(q\) by a unit square, by rescaling both words. If \(v_p(q)<n-1\), summing any unit-square class of its unit part \(a\) gives zero: at modulus \(p^r\) with \(r\ge2\), group \(a+jp^{r-1}\), which preserve the square class and sum to zero. At valuation \(n-1\), let \(c_+\) and \(c_-\) be the multiplicities per residue in the two Legendre classes, and let \(c_0\) count exponent zero. Writing \(G\) for the quadratic Gauss sum mod \(41\), \(G^2=41\) and
\[
  F=\tfrac12\big[(2c_0-c_+-c_-)+(c_+-c_-)G\big].
\]
The two orbit counts above apply to each exact exponent: regauging does not change it because the sum constraint holds; after the first fixed-point reduction the phase is \(P\) times the quadratic phase of the \(k\)-blocks, and therefore depends only on their mod-\(p\) residues. Translation within fibers preserves it, and on the final zero-fiber pairs the phase is zero. It follows that \(c_+\equiv c_-\equiv0\) and \(c_0\equiv10\bmod41\). The integer quadratic norm of \(F\) is then \(18\bmod41\), hence has absolute value at least \(18\).

A nonsquare unit \(u\bmod41\) lifts conjugation of this quadratic field. Its action on \(F\) replaces the bare kernel phase by its multiple \(u\); the resulting kernel is still flat and unitary, by orthogonality of the row characters. For the resulting disjoint-position sum, \(F^\sigma=N^{m-1}D^{(u)}\), and
\[
 |D^{(u)}|\le N^{-2}\sum_{E\cap H=\varnothing}|E|^2|H|^2 =B_N.
\]
For this estimate, Boolean inversion on the support of the first word expresses \(D^{(u)}\) as \(\sum_{E\cap H=\varnothing}(-1)^{N-|E|-|H|}\operatorname{Tr}(U_E^m)\overline{\operatorname{Tr}(U_H^m)}\), where \(U_E\) is the corresponding principal compression (compare the [earlier support-inversion formula](physical_no_match_ramp_or_word_disjoint_2026-12-04.md)). For a contraction \(X\) and \(m\ge2\), \(|\operatorname{Tr}X^m|\le\|X\|_{\mathrm{HS}}^2\) by Schur triangularization. Flatness gives \(\|U_E\|_{\mathrm{HS}}^2=|E|^2/N\). Expand \(|E|^2=(|E|)_2+|E|\) and choose the marked positions first to obtain \(B_N\), with three choices at each unmarked position. The conjugate of \(F\) is therefore bounded by \(N^{m-1}B_N\); the norm lower bound proves the displayed inequality. It is superexponentially small in this band, gives no sign, and is not a fixed-coupling estimate.

The [exact Node replay](../../computations/verification/replay_native_disjoint_position_nonzero.cjs) and its [receipt](../../evidence/research/native_disjoint_position_nonzero/README.md) check the finite arithmetic, not the external theorem, asymptotic size, or sign.
