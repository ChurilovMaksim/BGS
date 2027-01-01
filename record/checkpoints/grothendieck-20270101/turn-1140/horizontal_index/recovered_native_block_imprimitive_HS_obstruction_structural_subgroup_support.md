# Actual structural measure excludes common block-imprimitive approximations in normalized HS

**Scope.** Extends the robust monomial obstruction to arbitrary block-monomial matrices (unitaries permuting a fixed orthogonal block partition, with arbitrary within-block unitary actions). The key change is that fixed-block structural Fourier moments may have any modulus, not just 0 or 1. Their support is nevertheless constrained by a limiting stabilizer subgroup, which is enough by torsion-translation singularity of the actual structural measure. The result is a group-structure obstruction, not an inverse theorem for the actual frame potential.

Use the same literal native fixed-winding symbols, actual structural area measure \(\nu=h_*dz\), and fixed Fourier nonzero/torsion-singularity proof as in `native_monomial_approximation_obstruction_from_structural_measure.md`:

```math
\nu\perp\tau_t\nu\quad\text{for every nonzero torsion }t\in\mathbb T^2.
```

All finite holonomy, clock, digit, and first-design antecedents are exactly those credited there.

## 1. Hypothesis and weighted permutation mismatch

For infinitely many N, suppose the complete polynomial winding library needed for the true first-design box and its signed boosted digit factors admits common block-monomial approximants \(M_{b,N}\), up to scalar phases, with maximum normalized-HS distance \(\varepsilon_N=o(1/\log N)\) from actual H_b. Let \(\mathcal H_N=\oplus_B \mathcal H_B\) be the common orthogonal block partition, with weights \(w_B=\dim(\mathcal H_B)/N>0\). Each approximant permutes blocks, preserving their dimensions, with permutation \(\sigma_b\). No within-block scalar restriction is assumed.

If two block-monomial matrices have different images of B, their restrictions to \(\mathcal H_B\) have orthogonal ranges, so squared normalized-HS distance is at least \(2w_B\) on this discrepancy. Summing over blocks shows their weighted permutation Hamming mismatch is at most half the squared normalized-HS distance, also allowing scalar phases.

## 2. Limit block stabilizers and structural Fourier support

For each B define the structural probability \(\mu_{B,N}\): push forward under h the exact normalized block coherent-frame measure (equivalently average the structural Husimi laws over any orthonormal basis of the block). Its barycenter with weights w_B is exactly ν by the resolution identity.

For every fixed integer winding b the actual fixed-winding symbol and trace-norm duality give uniformly in all block ranks

```math
\frac1{\dim B}\operatorname{Tr}(P_B H_b P_B)=
 \widehat{\mu_{B,N}}(\ell_b)+o(1)
```

up to the fixed phase/sign convention of the physical/dual dictionary (the zero/nonzero property is unchanged). If \(\sigma_b(B)\ne B\), the diagonal block \(P_B M_bP_B\) is zero. The weighted squared trace errors from the normalized-HS approximation are at most \(\varepsilon_N²\): for E=H_b−phase M_b, use \(|\operatorname{Tr}(P_B E P_B)|²/(\dim B)^2\le\|P_B E P_B\|_F²/\dim B\), multiply by w_B and sum. Thus the Fourier coefficient modulus tends to zero in weighted population whenever the corresponding winding moves the block.

For each B let \(I_b(B)=1_{\sigma_b(B)=B}\). Take any subsequential weak limit of the empirical laws of \((\mu_{B,N},(I_b(B))_{b\in\mathbb Z²})\) with weights w_B, in probability measures on the compact space \(\mathcal P(\mathbb T²)\times\{0,1\}^{\mathbb Z²}\). For each fixed b the approximants exist eventually; any arbitrarily assigned indicators outside the polynomial library disappear on fixed coordinate tests. The limit has barycenter ν and satisfies almost surely

```math
I_b=0\implies\widehat\mu(\ell_b)=0 .
```

For each fixed pair b,c, actual bounded-winding multiplicativity \(H_{b+c}\approx\mathrm{phase}\ H_bH_c\) in op norm (prior fixed real rectangle flatness) and the uniform HS approximation imply weighted permutation mismatch between \(\sigma_{b+c}\) and \(\sigma_b\sigma_c\) tends to zero. Consequently in the limit \(I_b=I_c=1\implies I_{b+c}=1\). Similarly the actual fixed inverse relation implies \(I_{-b}=I_b\) in the limit, because a permutation fixes precisely the same blocks as its inverse; \(I_0=1\). Intersect the countably many full-measure finite-coordinate conditions. The limiting labels with I=1 thus form a subgroup \(\Lambda\le\mathbb Z²\), and the Fourier support of μ lies in the corresponding (fixed integral relabeled) subgroup of the dual lattice. Hence μ is invariant under its annihilator subgroup H of the torus. This uses only zero Fourier coefficients outside Λ, not modulus one inside.

If an empirical limit gave positive probability to a proper stabilizer subgroup, the corresponding H would be nontrivial. Every nontrivial closed torus subgroup contains nonzero rational torsion t. The countable union argument of the monomial source gives a positive submixture invariant under some nonzero rational t, dominated by both ν and its t-translate, contradiction. Therefore almost surely all I_b=1. In particular for the two fixed basis windings, the total weight of common fixed blocks satisfies

```math
\sum_{B:\,\sigma_{e_1}(B)=\sigma_{e_2}(B)=B}w_B=1-o(1).\tag{1}
```

This conclusion is independent of the block-size distribution.

## 3. Propagate common fixed blocks with weighted Hamming errors

Apply the actual fixed bounded-word multiplication and clock covariance at each signed boost, as in the monomial proof. Approximation by block-monomial matrices yields a weighted permutation recurrence error bounded by \(C(\varepsilon_N+\eta_N)^2\), with the fixed-winding native \(\eta_N=O(N^{-b_*}\operatorname{polylog}N)\). At a block fixed by both current permutations, any bounded word fixes that block; if the next recurrence is correct there, both next permutations fix it. The inverse clock relation propagates in the other direction.

Remove the union of the bounded recurrence bad blocks over O(log N) boosts. By (1) and the weighted mismatch bound there is a single common set of blocks of total weight 1−o(1) fixed by all boosts. Actual digit access approximates every H_b in the full first-design box by O(log N) such boosted H's; unitary telescoping replaces them by their monomial approximants at normalized-HS error o(1). The product permutation fixes the common set, and weighted mismatch then implies every approximating \(\sigma_b\) itself fixes blocks of total weight 1−o(1), uniformly b in that box.

## 4. Contradiction for a genuine non-dominant partition; dominant exception bound

Assume \(\max_B w_B\le1-c\) for any fixed c>0. Choose a union of blocks of total weight q∈[c/2,1−c/2] by adding blocks until the lower threshold is reached (each summand ≤1−c). Let \(D=P_{\rm union}-qI\). It is traceless, op norm≤1, and its normalized-HS norm is \(\sqrt{q(1-q)}\ge c'>0\).

Each M_b conjugates a block-scalar operator by just its block permutation. Since all \(\sigma_b\) fix blocks of total weight 1−o(1), \(\|\operatorname{Ad}M_b D-D\|_2=o(1)\) uniformly b, whatever the within-block unitary actions. The HS approximation then gives the same for actual H_b (test op norm≤1). Averaging contradicts the actual uniform first-design HS gap on traceless operators. Thus no such non-dominant approximate block-imprimitive family exists at normalized-HS error o(1/log N).

If there is instead a unique dominant block of dimension N−m>N/2, every block permutation fixes it exactly by dimension preservation, and fixes the union of its complement. For that complement projection P, writing w=m/N, we obtain the quantitative estimate

```math
\|P-wI\|_2=\sqrt{w(1-w)}\le C\varepsilon_N.
```

Indeed each M_b fixes P, its true H_b conjugation error is at most 2ε_N by op norm one, and subtracting the first-design strict contraction gives the displayed inequality. Hence \(m\le C N\varepsilon_N²\), not merely o(N). The same simple argument bounds the weight of any nontrivial invariant union of block size classes.

The theorem therefore rules out a simultaneous common-basis **substantial** block-imprimitive approximation, including any equal-block nontrivial imprimitive subgroup, at the stated normalized-HS accuracy. It allows a single irreducible-size dominant block with very few exceptional dimensions; those cannot be excluded purely by this argument. For errors N^-0.45 the exceptional dimension is O(N^0.1). No inverse from actual large F₂ to such an approximate partition, and no full Half/J₂/BGS assertion, is made.
