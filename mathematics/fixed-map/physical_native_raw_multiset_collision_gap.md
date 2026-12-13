# A collision-sensitive rotating-basis estimate for the all-multiset moment channel

12 December 2026. Independent strengthening of the multiset-sector argument. The proof of (C1) below is elementary and self-contained, apart from the one-copy singular gap used as input. It needs no Lie-Casimir formula, no Haar-invariant classification and no interchange theorem. The optional refinement in C5 uses the same external interchange theorem as M6. The result concerns **complete multiset constraints at each date**, not unweighted moments without that restriction.

## C1. Statement

Take a unitary \(Q\in U(n)\) and write \(P_{ij}=|Q_{ij}|^2\). Assume \(\|P|_{\mathbf1^\perp}\|\le\delta<1\). Set \(\lambda=1-\delta^2\) and \(W=P^{\rm t}P\). The matrix W is symmetric, positive semidefinite, bistochastic and has ordinary walk gap at least \(\lambda\). Let r be a positive integer, \(n\ge16r^2\). On \(\mathrm{End}((\mathbb C^n)^{\otimes r})\) with ordinary Hilbert–Schmidt norm use
\(\mathcal U(X)=Q^{\otimes r}X(Q^*)^{\otimes r}\).
Let J be the orthogonal projection onto entries \(X_{\mathbf i,\mathbf j}\) for which the two words have equal multisets of letters. Let \(\mathcal I\) be the span of the \(r!\) tensor-slot permutation matrices. These matrices all belong to J and commute with every \(Q^{\otimes r}\); they are linearly independent by evaluating on a word of r distinct letters. There exists an absolute constant \(c>0\) such that
\[
 \boxed{\displaystyle
   \|J\mathcal U J|_{\mathcal I^\perp}\|
        \ \le\ 1-\frac{c\lambda^3}{r^2\log^2(2r)} .}                     \tag{C1}
\]
If one uses the interchange theorem in C5 the gap on the right improves to \(c\lambda^2/r^2\). In particular the averaging cost has **no dependence on n** in this allowed degree range. The exponents are upper bounds for sufficient mixing budgets, not an optimality assertion.

The trace of \((J\mathcal U J)^m\) equals
\[
          r!+O\left(r!n^r\exp[-c\lambda^3m/(r^2\log^2(2r))]\right)         \tag{C2}
\]
since J has rank at most \(r!n^r\) and \(\mathcal I\) is a reducing subspace. For \(Q\) the nonzero-chord block from G1, \(n=N^2-1,\ m\asymp N\), this gives a uniform relative \(o(1)\) for \(r^3\log^2(2r)\log N=o(N)\) and in particular all \(r=o(N^{1/3}/\log N)\). With C5 it suffices that \(r^3\log N=o(N)\). The same relative error conclusions apply to the weighted sum over smaller degrees obtained by reinserting the isolated zero chord in all balanced multisets (the exact leading constant is \(\sum_{j=0}^r\binom rj^2j!\)).

## C2. From the conjugated torus to root energy

For a matrix B let \(d(B)\) act on \((\mathbb C^n)^{\otimes r}\) by summing over placements of B in one slot, with identities in all other slots. Write \(L(B)v=[d(B),v]\). For \(v\in J\) define
\[
       {\mathscr E}(v)=\sum_{x\ne y} W_{xy}\|L(E_{xy})v\|^2 .
\]
Here \(E_{xy}\) is a matrix unit with row x and column y. Since \(L(E_{xx})v=0\) and \(L(E_{xy})v\) is supported on entries with row counts minus column counts \(e_x-e_y\), the latter vectors for different ordered pairs are orthogonal. Thus
\[
 \begin{split}
 {\mathscr E}(v)
  &=\sum_s\|L(Q^*E_{ss}Q)v\|^2=\sum_s\|L(E_{ss})\mathcal Uv\|^2\\
  &\le 2r^2\|(I-J)\mathcal Uv\|^2 .                                     \tag{C3}
 \end{split}
\]
The last bound follows by summing squares of the count differences at a single entry; their positive and negative parts each have sum at most r. All slot-permutation matrices have zero energy. Our objective is to lower-bound \(\mathscr E\) on the quotient by those matrices, **without another factor \(r^2\)**.

Let \(S_{xy}\) act on the two words simultaneously by swapping the **letter names** x and y (not their slot positions). The unitary on the single-letter space \(e^{(\pi/2)(E_{xy}-E_{yx})}\) acts by this swap with a sign on one of the letters; in conjugation on J these signs cancel by equal counts. Integrating the derivative along the subgroup gives
\[
   {\mathscr D}_W(v)
      :=\tfrac12\sum_{x\ne y}W_{xy}\|(S_{xy}-I)v\|^2
             \le (\pi/2)^2 {\mathscr E}(v),                              \tag{C4}
\]
using orthogonality of the two opposite root terms and symmetry of W.

## C3. An elementary interchange estimate for at most r distinct letters

Let w be the average of v over all simultaneous letter permutations and \(z=v-w\). Then
\[
             \|z\|^2\le 8 L^2 {\mathscr D}_W(v),\qquad
       L=\left\lceil\lambda^{-1}\log(8r^2)\right\rceil .                   \tag{C5}
\]
To prove it, split the balanced pairs of words into orbits under permutations of letters. On an orbit with k distinct letters, the coefficients form a function of an ordered injection of k abstract labels into the alphabet. Extend its mean-zero part by zero to the whole space of ordered k-tuples. Norms here use counting measure, and the extension still has mean zero.

Put \(V=W^L\). On constants it is one and on the orthogonal complement its norm is at most \(e^{-\lambda L}\le1/(8r^2)\). Thus every entry is at most \(1/n+1/(8r^2)\le 1/(4r^2)\). The sum over k independent coordinates of the generators \(I-V\) has spectral gap at least \(1-e^{-\lambda L}\ge3/4\), by a tensor eigenbasis. In its quadratic form the moves from an injection to another injection are exactly the moves by a letter transposition into a vacant label; their energy is at most the full interchange energy \(\mathscr D_V\), which also includes the nonnegative swaps of occupied letters. The factor \(1/2\) on ordered edges in the independent-coordinate form counts each undirected move once, whereas (C4)'s convention counts each direction of the move, so this inequality is valid. The boundary moves to or from colliding tuples cost at most \(k(k-1)\max V_{xy}\le1/4\) times the squared norm, since the function is zero on all such tuples. Consequently \(\|z\|^2\le2\mathscr D_V(v)\).

For each ordered pair of endpoints with weight \(V_{xy}\), expand V as the sum over length-L W paths. Erase loops to get a simple path with the same endpoints and a subset of the old edges. The endpoint transposition is a product of at most \(2L\) transpositions along this path, each path edge used at most twice (conjugate the final swap by its predecessors). Telescope the product of the unitary operators on v, using the triangle inequality and Cauchy–Schwarz. The resulting squared difference is at most \(4L\) times the sum of squared elementary differences on v along the original path; equal endpoints need no term. Summing over x and all path probabilities with counting measure for the start, the edge-weight matrix at each step is W by bistochasticity. Hence \(\mathscr D_V(v)\le4L^2\mathscr D_W(v)\), proving (C5).

## C4. Detecting the symmetric collision part by a restricted derivative

The symmetric vector w is constant on each pair-pattern orbit. On entries with r distinct letters, these orbits are indexed precisely by the relative permutation matching the slots of the two words. Each of the \(r!\) slot-permutation matrices is the indicator of the corresponding orbit on this distinct-letter set. Subtract a linear combination \(i\in\mathcal I\) so that \(w'=w-i\) vanishes on every distinct-letter entry. Thus \(v-i=w'+z\) with \(w'\perp z\), where \(w'\) is symmetric in the letters and supported on collision patterns. In particular the argument does not need a bound on the inverse Gram matrix of the slot permutations.

For a set S of occupied letters write
\[
       d(S)=\sum_{\substack{x,y\in S\\x\ne y}}W_{xy},\qquad
       a=\frac{\sum_{x\ne y}W_{xy}}{n-1}\ge\lambda .
\]
The inequality follows by tracing W on \(\mathbf1^\perp\). For an orbit with k distinct letters under uniform relabeling, S is a uniform k-subset, so
\[
 \mathbb E d(S)=\frac{k(k-1)}{n}a,\qquad
 \mathbb E\sum_{x\notin S}W_{xy}=\frac{n-k}{n}a                            \tag{C6}
\]
when y is a chosen letter of its abstract pattern, e.g. the first repeated letter in order of first occurrence in the row word.

We use a restricted part of the energy for each ordered \(x\ne y\). For a balanced entry \((\mathbf i,\mathbf j)\) with a collision choose y canonically as above, let its multiplicity be \(D\ge2\), and write S for the occupied set. Use this entry only when \(d(S)\le1\). Take any \(x\notin S\), and for each of the D positions carrying y in the row word change that position to x. Take the resulting coefficient of \(L(E_{xy})\), weighted by \(W_{xy}/D\) in squared modulus. The output row has exactly one x. For a fixed \(x,y\) every selected output has a unique row preimage, recovered by changing this x back to y. Hence a selected row-output coefficient is never used twice, and the sum of these weighted squares is at most \(\mathscr E\).

More explicitly write this selection as \(R-C\), the row action minus the column action with output weights \(\sqrt{W_{xy}/D}\) incorporated into each. For any vector p on J, \(\|Rp\|^2\le\|p\|^2\), as the D choices cancel the denominator and W has unit column sums. For the symmetric collision vector, by (C6), using \(\Pr(d(S)>1)\le\mathbb E d(S)\) and the choice \(n\ge16r^2\),
\[
       \|Rw'\|^2\ge a(1-r^2/n)\|w'\|^2\ge15a\|w'\|^2/16.                 \tag{C7}
\]
Indeed \((n-k)/n-k(k-1)/n=1-k^2/n\). The relevant column action has D possible preimages, obtained by changing one y in the column of the selected output back to x. Each such preimage is balanced with x a singleton and y still occupied; its occupied set is \(S'=S\cup\{x\}\). Cauchy on the D possibilities cancels the factor \(1/D\). Upon summing, a given preimage for a fixed ordered \(x,y\) contributes to **at most one** selected output because it has only one column x. Moreover
\(d(S')\le d(S)+2\sum_{y'\in S}W_{xy'}\le3\).
Thus
\[
   \|Cp\|^2 \le
        \sum_{\mathbf i,\mathbf j:\ d(S')\le3}
          d(S')\,|p_{\mathbf i,\mathbf j}|^2
        \le3\|p\|^2,\qquad
   \|Cw'\|^2\le(a r^2/n)\|w'\|^2                                        \tag{C8}
\]
by (C6) on each symmetric orbit. This is the useful collision estimate: on the symmetric part it is small, but on the residual it costs only a constant independently of r. Dropping the restriction \(d(S)\le1\) prematurely could lose a factor depending on r.

Since \(\sqrt{15/16}-1/4>1/2\), the triangle inequality, (C7) and (C8) give
\[
     \tfrac12\sqrt a\,\|w'\|\le
       \|(R-C)w'\|
       \le \sqrt{\mathscr E(v)}+(1+\sqrt3)\|z\|.                           \tag{C9}
\]
Here \(L(E_{xy})i=0\) ensures that the selected rows of \((R-C)(v-i)\) are exactly those of v. Combining (C4), (C5) and (C9),
\[
   \operatorname{dist}(v,\mathcal I)^2
     \le\|w'\|^2+\|z\|^2
     \le C\lambda^{-1} L^2\mathscr E(v).
\]
For \(v\perp\mathcal I\) use (C3) and Pythagoras on \(\mathcal Uv\) to prove (C1). All constants are independent of n, r and the chosen unitary.

## C5. Optional exact-interchange input

If one invokes the interchange spectral-gap theorem in M6, \(\mathscr D_W(v)\ge c\lambda\|z\|^2\) on the same orbits. Indeed pull the injection function back to a permutation by listing its first k images. The uniform permutation measure projects to the uniform injection measure, and left transpositions on the image labels give the required generator. In the usual normalization \(\sum_{x<y}W_{xy}(I-S_{xy})\) has Dirichlet form \(\mathscr D_W/2\). Thus (C9) gives \(\operatorname{dist}(v,\mathcal I)^2\le C\lambda^{-2}\mathscr E(v)\), hence gap \(c\lambda^2/r^2\) as stated. No such external input is needed for (C1)–(C2).
