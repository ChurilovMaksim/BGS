# Rare curvature excludes small-rank compact simple Lie models

**Scope.** Conditional group-structure theorem: if the true polynomial holonomy library is uniformly approximated in operator norm by one connected compact **simple-Lie** subgroup in an irreducible representation, the observed rare curvature forces its Lie rank to grow polynomially. Its tensor-square invariant commutant is then bounded independently of N. This is not an inverse theorem from the actual large frame potential to a compact group and does not claim that a library merely contained in a large group mixes rapidly.

Use the actual real Wilson rectangle \(W_R\) of balanced winding sides \(\ell=N^{.45}\), realized projectively by three actual integer holonomies. Its normalized selfadjoint principal logarithm \(D_R=(2\pi i\Delta)^{-1}\log W_R\), where \(\Delta\asymp\ell²/N=N^{-.1}\), has exact trace zero with the maintained orientation; subtract a scalar trace if using an alternative projective phase. Use the actual independently verified bounds for this marker:
\(\|D_R\|_{1,N}\le C\log N\), \(\|D_R\|_{2,N}\ge N^{c_0}\) for some fixed \(c_0>0\), and \(\|W_R-I\|_{\rm op}=o(1)\). These follow from the rare positive mass and graph-coarea trace norm proof (or any same bounds suffice). The statements below hold for any such near-identity three-word marker.

## 1. Rare Lie element gives a polynomial dimension bound

Let G be compact connected with simple real Lie algebra \(\mathfrak g\), represented irreducibly and nontrivially in dimension N. Equip its Cartan algebra with the usual invariant Euclidean form, let Λ be the highest weight. For any selfadjoint represented Lie element D in the trace-zero image, conjugate it into the Cartan algebra, \(D=d\pi(H)/i\) with the matching convention. Its weights lie in the convex hull of the Weyl orbit of Λ, so

```math
\|D\|_{\rm op}\le \|\Lambda\|\|H\|.
```

By invariance of the normalized trace form and the Casimir identity,

```math
\|D\|_{2,N}^2
 =\frac{C_2(\Lambda)}{\dim\mathfrak g}\|H\|^2,
\qquad C_2(\Lambda)=\|\Lambda+\varrho\|^2-\|\varrho\|^2
 \ge \|\Lambda\|^2,
```

with consistent root normalization. (The trace form coefficient is obtained by summing it over an orthonormal Lie algebra basis and evaluating the scalar Casimir.) Since \(\|D\|_2^2\le\|D\|_{\rm op}\|D\|_1\),

```math
\boxed{\|D\|_{1,N}/\|D\|_{2,N}\ge(\dim\mathfrak g)^{-1/2}.}\tag{1}
```

Thus polynomial rarity in the L1/L2 ratio cannot occur in a fixed-rank compact simple Lie model, even in arbitrarily high highest-weight representations.

## 2. Why a sufficiently accurate operator-norm group approximation supplies a Lie element

Suppose every required H_b is within op error \(\varepsilon_N=o(\Delta)\) up to scalar phase of a matrix in the same represented connected simple group G_N. Three-factor multiplication gives a group matrix g_R and scalar phase with \(\|\mathrm{phase}\,g_R-W_R\|=O(\varepsilon_N)\). Both are near I after the indicated phase. The principal logarithm is operator-Lipschitz on this fixed small arc, by its convergent power series, so their normalized logarithms differ by \(O(\varepsilon_N/\Delta)=o(1)\) in op norm.

We need justify that the **trace-centered** principal logarithm of \(\mathrm{phase}\,g_R\) lies in the represented Lie algebra, with no hidden high-weight branch assumption. Conjugate g_R into a maximal torus and write \(g_R=\pi(e^{iH})\). All representation weight eigenphases after the one central scalar are in a fixed tiny interval. Each simple root occurs as a difference of two weights in this irreducible nontrivial representation, because its root operator acts nontrivially (the representation is faithful on the simple Lie algebra). Hence each simple root phase \(\alpha(H)\pmod{2\pi}\) is close to zero. Choose H' in the Cartan algebra with the corresponding small real simple-root coordinates. Then every root's difference between H and H' is an integer multiple of \(2\pi\). For any two adjacent weights λ,λ+α linked by a root step, their two principal phase arguments differ by \(\alpha(H')\) exactly: for a simple-root edge both sides lie in a small real interval, so equality modulo \(2\pi\) is real equality. Every weight lies in the connected graph of simple-root raising/lowering edges of a highest-weight irrep. Thus its principal phase argument minus \(\lambda(H')\) is the same constant for all weights. The trace-centered principal log, after dividing by i, equals the represented H' (semisimple Lie traces vanish). This is valid for operator-norm closeness to I; normalized-HS closeness alone may leave branch outliers and is not substituted.

Consequently there is an actual represented Lie element \(D'_R\) with \(\|D'_R-D_R\|_{\rm op}=o(1)\) after trace centering. Its normalized trace norm is O(log N) and its normalized HS norm is ≥c N^{c₀}. Equation (1) gives

```math
\dim\mathfrak g_N \ge c\,N^{2c_0}/(\log N)^2.
```

The simple compact Lie classification implies its rank r_N is polynomially large (for classical types dim\(\mathfrak g=O(r²)\), and exceptional ranks are bounded). For example \(r_N\ge N^{a}\) for any sufficiently small fixed \(a<c_0\) and all sufficiently large N.

## 3. Large simple rank in a dimension-N irrep forces bounded tensor degree

Here are the standard highest-weight dimension details, to make this consequence independent of fixed-rank assumptions. Exceptional types are absent for large N. Let r≥N^a with a fixed a>0, and let the highest weight be \(\Lambda=\sum_j a_j\omega_j\), \(a_j\) nonnegative integers. Weyl's dimension product is monotone in each dominant coefficient.

**Type A_r.** If \(a_j>0\), the dimension is at least that of \(\omega_j\), namely \(\binom{r+1}{j}\). Thus \(\min(j,r+1-j)\le C_a\) (take any fixed K>2/a; for K≤j≤r+1−K the binomial is ≥\(\binom{r+1}{K}>N\) eventually). For any such j near the left end, the factors of the Weyl product from roots \(e_j-e_l\), \(l>j\), are at least \((a_j+l-j)/(l-j)\), whose product is \(\binom{r+1-j+a_j}{a_j}\). Hence \(a_j\le C'_a\) by the same polynomial rank comparison. For j near the right end use the dual highest weight (same dimension). The mixed tensor degree \(\sum_j a_j\min(j,r+1-j)\) is therefore bounded solely in terms of a. Each fundamental at the left is an exterior power of the standard, and at the right a dual exterior power (determinant character immaterial for SU). Their indicated tensor product contains the highest-weight irrep as its highest-weight constituent. Thus V embeds in a mixed tensor of standard and dual of bounded total degree.

**Types B_r,C_r,D_r.** Spin/half-spin fundamental dimensions grow exponentially in r and therefore cannot occur (any nonzero spin coefficient gives at least that dimension by Weyl monotonicity). The other B/D fundamental dimensions are exterior-power dimensions \(\binom{2r+1}{j}\) or \(\binom{2r}{j}\); in type C they are the primitive wedge dimensions \(\binom{2r}{j}-\binom{2r}{j-2}\), \(1\le j\le r\). The latter is at least c/r times the first binomial for all relevant j (direct ratio formula, smallest gap near j=r), so j must be bounded by a fixed K>2/a+2 in all types. For a_j at such bounded j, the root differences \(e_j-e_l\), l>j, in the A_{r-1} root chain give again the lower binomial \(\binom{r-j+a_j}{a_j}\), bounding a_j. Thus the highest weight is a bounded tensor-degree constituent in exterior or primitive wedge powers of the standard representation. Covering groups versus quotient centers do not change these representation dimension inequalities.

For fixed tensor degree D and large standard dimension, the invariant endomorphism dimension of the standard tensor of degree 2D (or mixed standard/dual in type A) is bounded by a constant depending only on D. In type A this is the usual Schur–Weyl / contractions bound (e.g. at most \((4D)!\) is more than enough); in orthogonal and symplectic types it is the pairwise contraction / Brauer invariant bound (again a constant such as \((4D)!\)). These are the classical first fundamental invariant theorem: when the standard dimension exceeds the fixed tensor degree there is no exceptional determinant tensor in the relevant degree, and invariant tensors are spanned by the finitely many pairings/contractions. A possible determinant scalar in the mixed type-A tensor cancels in its endomorphism representation. Since V⊗V embeds as a unitary invariant subspace of the corresponding bounded-degree ambient tensor, extending an intertwiner by zero gives an injection of its commutant into the ambient commutant. Hence

```math
\boxed{\dim \operatorname{End}_{G_N}(V\otimes V)\le C_a
 \quad\text{for all sufficiently large }N.}\tag{2}
```

No asymptotic in a is required; the actual microscopic entropy constants may make a tiny but fixed a.

## 4. Exact scope and limitations

If an inverse theorem from many actual nearly invariant two-copy vectors produced a common connected simple-Lie approximation in the above operator norm, with those vectors attributed to actual invariant/intertwiner structure of that approximation, (1)–(2) would exclude a large commutant: the rare physical curvature alone forces growing rank and bounded tensor degree. This rules out the usual fixed-rank high-weight alternatives (spin-j, high-rank weights of fixed SU(3), etc.) that can otherwise have large fourth Haar moments despite irreducibility.

A family of unitaries merely *contained* in a group with bounded invariant commutant can still mix extremely slowly. No inference of actual F₂ convergence follows just from containment. Disconnected compact groups, semisimple tensor factors and normalized-HS group approximation with logarithm branch outliers require separate analysis; the actual block-imprimitive obstruction and prior tensor-Bott arguments address some of these, not all. Most importantly, actual large-frame-potential to approximate group structure is still an unproved inverse. We explicitly do not claim Half, J₂, or BGS closure.
