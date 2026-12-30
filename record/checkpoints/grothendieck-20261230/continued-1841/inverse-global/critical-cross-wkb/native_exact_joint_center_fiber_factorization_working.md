# Explicit physical factorization of every joint-center fiber

**Exact companion, unnumbered.** Use the exact relative section quotient and center bundle SHA20323a3cb99c9d06b088e06e629348322bf84c4cd3a84cc35cd4b493024551e5. The abstract rank-NM cocycle actually factorizes pointwise into the corresponding ordinary twisted one-level matrices, sharing both center coordinates. This proof includes nonzero twist coordinates; it does not replace the original physical operator with a center average. The original matrix pair is exactly its center (0,0) specialization.

Use the row-dependent residue convention, convenient for the tensor factorization:

R_(a,b) f(j,k)=N^−1/2 sum_(t in Z) e(−bt) f((j+a)/N,j−k+tM).

It differs from the fixed-residue convention by a phase and permutation in each row, and agrees at a=b=0 with the original sampling. Write the two exact signed Weyl actions from §1 of the quotient as V1(u,l), V2(u,l). Their matrices in the fiber take the following explicit forms. If j+l=j'+hN for 0≤j'<N, the first V1 term applied to the source sample shifts q by l/N; the section twist brings it back to q=(j'+a)/N and subtracts hK from d. Consequently d=j'−k+(t+h)M. Reindexing the alias gives e(bh), with the ordinary half phase e(u(j+a+l/2)/N). Thus V1 is exactly W_N(u,l;a,b) on the first tensor factor and identity on the second, where

(W_n(u,l;a,b)z)_j=e(u(j+a+l/2)/n)e(bh)z_(j'), j+l=j'+hn.

For V2 use k−l=k'+gM and d+l=j−k'+(t−g)M, so the alias gives e(−bg). The V2 phase is e(u((j+a−d−l/2)/M))=e(u(k+a−l/2)/M) since integer t drops. Thus V2 is identity on the first factor and conjugate W_M(−u,−l;a,b) on the second. Finite exponentiation of Htilde=N sum g_(u,l)V1−M sum g_(u,l)V2, with opposite-label conjugation of the real symbol, is therefore exactly the tensor of the two physical ordinary-symbol kicked operators at this common center. No norm or time approximation is involved.

For the exact corrected paired Fourier, let the output center be (a',b') and put q=(j+a')/N, d=j−k, p'=(k+a')/M=beta q−d/M. Let b0 be the prequantum Fourier coefficient of f. By the exact corrected quotient formula,

R_(a',b') Ftilde f(j,k)
 = N^−1/2 sqrt(beta) sum_t e(−b't) b0(p'−t,d+tM)
 = N^−1/2 sqrt(beta) sum_t e(−b't) b0(p',d+tN).

The second equality uses the exact degree-K section twist and M+K=N. Now b0(p',d+tN) is the periodic Fourier coefficient integral

∫_0^1 e((d+tN−K p')y) F(y,p') dy.

This follows from its prequantum Fourier definition by y→−y and the twist. The series in t is absolutely convergent for a smooth section. Exact shifted Fourier quadrature gives the last sum as

(1/N) sum_(j'=0)^(N−1) e((d−Kp') y)F(y,p'), y=(j'+b')/N.

Here input center is (b',−a'), as the old center transport required. Indeed in expanding F(y,p'), write d'=j'−k'+tM. Then e(d'p')=e((j'−k')p')e(ta'); the latter weight is exactly the source alias factor for b=−a'. It follows that

R_(a',b') Ftilde f(j,k)
 = (NM)^−1/2 sum_(j',k') e((j+a')(j'+b')/N−(k+a')(k'+b')/M) R_(b',−a') f(j',k').

For the exponent, use the elementary identity (d−Kp')y+(j'−k')p'=(j+a')(j'+b')/N−(k+a')(k'+b')/M. This gives exactly F_N[a',b']⊗conj F_M[a',b'],

F_n[a,b]_(j,j')=n^−1/2 e((j+a)(j'+b)/n),

a unitary shifted Fourier matrix (diagonal unitary multipliers on the ordinary Fourier). No discarded alias, center integration, or asymptotic formula is needed.

For the exact corrected even chirp Ctilde(c) at output center (a,b+ca), its phase on d=j−k+tM equals

e(c[(j+a)^2/N−(k+a−tM)^2/M]/2)
=e(c[(j+a)^2/N−(k+a)^2/M]/2)e(cat),

because t(k+a) contributes its integer part and c even eliminates the remaining half-integer term. This e(cat) cancels the extra alias weight e(−cat) at output b+ca. Thus its matrix from input center (a,b) to output (a,b+ca) is exactly C_N(c,a)⊗conj C_M(c,a),

C_n(c,a)_(j,j)=e(c(j+a)^2/(2n)).

All center coordinates in these equalities may be real lifts; the Bloch bundle transitions account for integer changes. The inverse factors follow by finite unitarity, and the original physical bare word by composing them along its exact center transform. In each fiber the full corrected infinite relative operator is consequently an explicit paired N,M quantum cocycle, with common parameters along the same center trajectory and with the original ordinary half phases. This strengthens the exact center functional-calculus theorem by pointwise formulas, not by an ensemble or trace estimate. Nothing here controls unmarked linear clocks or the required same-level signed J₂.
