# A robust nonmonomial theorem from structural measure rigidity and hyperbolic digit access

**Scope.** Excludes a simultaneous common-basis **monomial approximation** of the full actual polynomial holonomy library even in normalized Hilbert--Schmidt error o(1/log N), as opposed to requiring small operator-norm approximation. The new mechanism is the incompatibility of monomial structural-character moments with a structurally transported invariant area measure that has no rational-translation overlap. Approximate common fixed-index sets propagate through clock boosts without exponential permutation-word error. This gives a rigorous non-coboundary/group-theoretic obstruction. It does not derive such a monomial approximation from an arbitrary large marginal F₂.

## 1. Actual structural area measure has mutually singular rational translates

Let \(hF=Lh\), \(\nu=h_*dz\), where dz is physical invariant area. It is ergodic for every positive power of L: the area-preserving Anosov powers F^p have the same absolutely continuous stable/unstable foliations and are area ergodic by the usual Hopf theorem, and the conjugacy transfers this property. We prove that ν has no nontrivial translation symmetry by showing

```math
\widehat\nu(1,0)\ne0,\qquad \widehat\nu(0,1)\ne0.\tag{1}
```

This uses the actual finite Hamiltonian, not genericity or mere singularity. Work in the LΦτ convention of the previously verified rail calculation; the other standard ΦτL convention is conjugate by the fixed linear L, and ν is already L-invariant so this relabeling does not change it. Write \(h(z)=z+u(z)\), \(F(z)=Lz+\psi(z)\), with \(P_s,P_u\) the real stable/unstable projections. The exact cohomological series are

```math
P_u u(z)=\sum_{j\ge0}\lambda^{-j-1}P_u\psi(F^j z),
\qquad
P_s u(z)=-\sum_{j\ge1}\lambda^{-(j-1)}P_s\psi(F^{-j}z).
```

The stable formula follows by iterating the equation backward on the contracting eigenspace. Since \(\psi=\tau L X_g+O(\tau²)\) uniformly, the same controlled first-order comparison as in the actual rail note gives \(u=\tau u_1+O(10^{20}\tau^{3/2})\) in sup norm, for both coordinates: compare \(F^{\pm j}\) with \(L^{\pm j}\) up to \(J_0=\lfloor\frac12\log_\lambda(1/\tau)\rfloor\) using lift difference \(C\tau\lambda^j\) and sum the stable/unstable discounted errors; both remaining tails are O(τ^1.5). No differentiability of h is assumed. The actual literal \(X_g\) derivative bounds and adaptation constants are the same fixed bounds already checked in the rail proof.

For each of \(k=(1,0),(0,1)\) the full \(L^{\mathsf T}\)-orbit meets the finite support of g only at k, as already established in the rail calculation. The leading unstable series therefore contains only its j=0 coefficient at k, and the stable series (j≥1 in the reverse direction) has no coefficient at k. Thus

```math
\widehat u_1(k)=P_u\widehat{X_g}(k),
\qquad k\cdot\widehat u_1(k)\ne0 .
```

Indeed \(P_u X_g\)'s coefficient contracted with k is a nonzero fixed constant times \((k\cdot e_s)(k\cdot e_u)\widehat g(k)\), using the symplectic covector defining the projection and Hamiltonian vector field. The unit eigenvectors have q-components \(\sqrt{2/3}\) and p-components \(\pm1/\sqrt3\), so neither product vanishes. The exact literal coefficients are \(|\widehat g(1,0)|\ge1/20\) and \(|\widehat g(0,1)|=1/200\). In the fixed Hamiltonian convention ±J∇g/(2π), the corresponding leading magnitude is comfortably >10^-5. Expanding the fixed character of h,

```math
\widehat\nu(k)=\int e^{-2\pi i k\cdot h(z)}dz
 =-2\pi i\,\tau\, k\cdot\widehat u_1(k)+O(10^{22}\tau^{3/2})
```

(the quadratic exponential error is O(τ²)); at τ=10^-80 the leading nonzero term dominates. This proves (1).

If τ_t denotes torus translation by nonzero t, equality \(\tau_t\nu=\nu\) would force both coordinates of t integral by (1), contradiction. If t is any nonzero torsion point, choose p≥1 with \(L^p t=t\) (L is invertible on the finite denominator group). Then ν and \(\tau_t\nu\) are distinct ergodic invariant measures for \(L^p\), so

```math
\nu\perp\tau_t\nu\qquad\text{for every nonzero torsion }t.\tag{2}
```

The last implication follows directly by choosing a continuous observable with different integrals and comparing the respective full-measure Birkhoff-generic sets.

## 2. A structural-character mixture lemma

A probability μ on the physical torus with \(|\widehat\mu(k)|\in\{0,1\}\) for every integer k is Haar measure on a coset of a closed subgroup H. Indeed the characters of modulus-one expectation are constant μ-almost everywhere, form a subgroup of the dual group, and fix phases on a common full-measure set. Choose a point z₀ therein; the support lies in the coset of the annihilator of that subgroup. The remaining Fourier coefficients are zero, so Fourier uniqueness identifies μ with its Haar probability. Every nontrivial closed subgroup of the torus contains a nonzero torsion point (its identity component is a subtorus; if this is trivial the subgroup is finite).

Suppose a probability law \(\Lambda\) on torus probability measures has barycenter ν and is supported on such Haar cosets. If it gave positive mass to nontrivial subgroup cosets, the countable union over nonzero rational torsion t of the closed sets \(\{\mu:\tau_t\mu=\mu\}\) would have positive mass. One of these sets then has positive Λ-mass. The corresponding nonzero positive submixture
\(\nu'=\int_{\tau_t\mu=\mu}\mu\,d\Lambda(\mu)\)
is invariant under t and satisfies \(\nu'\le\nu\) and \(\nu'\le\tau_t\nu\), contradicting (2). Therefore Λ is supported on Dirac measures. This argument needs no quantitative rate of singularity in (2), and also allows sequences of finite subgroup cosets with unbounded order.

## 3. Monomial approximate fixed axes must fix almost every basis index

Assume towards contradiction there is, for an infinite dimension subsequence, a common orthonormal basis \(\{\psi_{j,N}\}\) in which monomial matrices \(M_{b,N}\) approximate the true projective integer holonomies \(H_b(0)\) uniformly on a sufficiently large fixed polynomial winding radius, covering the frame library and all its boosted digit factors. Use normalized Hilbert--Schmidt norm and suppose their maximum error, up to scalar phases, is

```math
\varepsilon_N=o(1/\log N).\tag{3}
```

A monomial matrix is a permutation matrix times a diagonal unitary; in particular each diagonal entry is zero or of modulus one. For each fixed winding b, the actual fixed-winding multiplication theorem implies H_b is, up to scalar of modulus one, within o(1) op norm of the corresponding bounded word in the two fixed-axis holonomies H_{e_1},H_{e_2} and their inverses. Replacing these by their monomial approximants gives a monomial word \(P_{b,N}\) at normalized-HS distance o(1) from H_b. Scalar phases do not affect its diagonal moduli. For b=e_i use the given M_{e_i,N} itself.

Let \(\mu_{j,N}\) be the structural pushforward h_* of the physical coherent (Husimi) probability of \(\psi_{j,N}\), using the exact normalized continuous Gaussian frame. The actual fixed-winding principal symbol theorem (TRACE1293, `native_common_frame_and_fixed_winding_nonpair_joining.md`, "Actual fixed-winding principal symbols") states the fixed-winding H_b is uniformly approximable in op norm by smooth truncated symbols tending uniformly to \(e(\ell_b\cdot h)\); the physical relabel \(\ell_b\) is the same fixed integral coordinate dictionary, so the two basis axes give the two structural coordinate characters up to permutation/sign. Quantization of each fixed smooth truncation and its coherent expectation agree in op norm up to o(1). Therefore for fixed b,

```math
|\langle\psi_{j,N}, H_b\psi_{j,N}\rangle
       -\widehat{\mu_{j,N}}(\ell_b)|=o(1)
```

uniformly j, up to harmless scalar/sign conventions (the modulus suffices). The normalized sum of squared diagonal-entry errors between H_b and P_b is o(1). In particular

```math
\frac1N\sum_j \operatorname{dist}
 (|\widehat{\mu_{j,N}}(\ell_b)|,\{0,1\})²\longrightarrow0
 \qquad\text{for every fixed }b .\tag{4}
```

The empirical laws \(\Lambda_N=N^{-1}\sum_j\delta_{\mu_{j,N}}\) live on the compact space of torus probabilities. Their barycenter is exactly ν, since the continuous coherent frame is an exact resolution and the full orthonormal basis sums to I. Any weak subsequential limit Λ retains that barycenter. By (4) simultaneously for the countable lattice (measure-one intersections), Λ is supported on measures whose Fourier coefficient moduli are all zero or one. By §2 it is supported on Dirac measures.

Let \(\sigma_{0,i}\) be the permutation of M_{e_i,N}; set \(F_0=\operatorname{Fix}\sigma_{0,1}\cap\operatorname{Fix}\sigma_{0,2}\). On any moved index of an axis monomial its diagonal entry is zero. The same squared error estimate and the uniform fixed-symbol relation show that, in the empirical population of moved indices for either axis, the corresponding structural Fourier modulus is near zero except an o(N) subset. Since every limiting Λ is supported on Dirac probabilities (all character moduli one), that population must have vanishing relative size. Thus

```math
|F_0|/N\longrightarrow1.\tag{5}
```

This is qualitative but sufficient. It did not require a structural area Fourier coefficient lower uniform in N beyond the fixed nonzero coefficients ensuring rational-translation singularity.

## 4. Propagation of the common fixed-index set through actual clock boosts

Write \(H_{j,i}=H_{L^j e_i}\), for all signed j in the O(log N) range used by the true digit access theorem. Let \(M_{j,i}\) be their approximating monomials and \(\sigma_{j,i}\) the associated permutations. The actual covariance is exact projectively \(H_{L b}=U H_b U^*\); apply it to the fixed, bounded multiplication relations for \(H_{L e_i}\) and \(H_{L^{-1}e_i}\) expressed as bounded words in H_{e_1},H_{e_2}. Accordingly, uniformly every j in this range, \(H_{j+1,i}\) is close in op norm to the same fixed-word combination of \(H_{j,1},H_{j,2}\), and \(H_{j-1,i}\) to the inverse counterpart. The errors are the known fixed-winding O(polylog N N^-b_*) because unitary conjugation by U^j preserves op norm; the word length is bounded by the fixed matrix entries. Replacing these bounded words by M gives normalized-HS error \(C(\varepsilon_N+\eta_N)\), \(\eta_N=O({\rm polylog}N\,N^{-b_*})\).

For any two monomial matrices whose permutations disagree on a fraction δ of indices, their squared normalized-HS distance is at least 2δ, even allowing a global phase: on each disagreeing basis vector their image vectors are orthogonal. Thus the permutation recurrence and its inverse fail on at most \(C(\varepsilon_N+\eta_N)^2 N\) indices for each j and each axis.

**Do not** propagate a length-\(\lambda^j\) word error. Instead propagate only the common fixed-index property. If a point is fixed by both current permutations, every bounded signed word in them fixes that same point exactly. Hence provided both next recurrence relations are correct *at that point*, it is fixed by both next permutations; the backward assertion uses the inverse fixed words. Exclude the union of all bad recurrence indices in the signed O(log N) horizon. By (3) and (5) there remains a common set F fixed by all boost permutations with

```math
|F|/N\ge |F_0|/N-C\log N\,(\varepsilon_N+\eta_N)^2=1-o(1).\tag{6}
```

No commutativity of approximate permutations is needed. This is the important robust substitute for an operator-norm permutation identity.

## 5. True digit access and actual first-design contradict the remaining permutation action

Use the prior actual one-sided (or signed) hyperbolic digit access: every winding b in the chosen full first-design polynomial box is, projectively, within \(O({\rm polylog}N\,N^{-b_*})\) op norm of a word of length O(log N) in the signed clock boosts of the two fixed axes. These facts are in the maintained `native_one_sided_boosted_digit_library_access.md` and companion fast fixed-winding proofs. The boost radius is a fixed polynomial enlargement of the frame radius, which is why the approximation hypothesis covered it. Replacing the word by its monomial factors costs at most \(C\log N\,\varepsilon_N=o(1)\) in normalized HS, by the unitary telescope. Every factor permutation fixes every index of F, hence the whole monomial word does. Comparing with the given M_{b,N} shows that its permutation differs from this word on o(N) indices, uniformly b (by the same squared-distance bound). Therefore every frame-library approximant M_{b,N} fixes \(N(1-o(1))\) basis indices, uniformly in b.

Choose an \(N\times N\) diagonal traceless matrix D_N in this common basis, entries ±1 and one zero if needed, with op norm ≤1 and normalized HS norm \(1-o(1)\). A monomial conjugation changes D_N only on moved permutation coordinates, independently of its diagonal phases. Thus \(\|M_{b,N}D_N M_{b,N}^*-D_N\|_2=o(1)\) uniformly b. The actual H_b are normalized-HS close to M_b and D_N has op norm one, so

```math
\|\operatorname{Ad}H_b\,D_N-D_N\|_2=o(1)
\qquad\text{uniformly in the frame box}.
```

But the previously proved *actual* first-moment frame channel on a sufficiently large polynomial box has a uniform strict contraction on traceless normalized-HS operators (e.g. choose the fixed large box inflation to give ≤1/8 in `general_small_bandlimited_hyperbolic_torus_near_critical_designs.md`, §4 equations (9),(2), covariance-to-HS theorem; identical literal fiber). Averaging the last display contradicts this contraction since \(\|D_N\|_2\to1\).

We conclude: **there is no sequence of common-basis monomial approximations to the full required actual polynomial holonomy library with maximum normalized-HS error o(1/log N).** All polynomially small errors are excluded. The common basis, approximating phases, and permutations may depend arbitrarily on N. In the stronger operator-norm setting a shorter argument uses exact commuting permutations, transitivity from first design, and the two fixed nonzero normalized holonomy traces to force trivial generating permutations; the above proof avoids that exact-group assumption and works in normalized HS.

## 6. Boundary and general applicability

This is a genuine nonmonomial theorem from the actual structural conjugacy and finite native clock, not a conclusion for a generic gauge-coboundary cocycle. It applies more generally when the continuous fixed-winding structural-character limit has a barycenter singular to every nontrivial torsion translate, when true hyperbolic digit access and fixed-word covariance hold, and when the full finite holonomy library has a strict first-design gap. The ν rigidity is automatic here from the actual two nonzero Fourier moments and total ergodicity, not from entropy alone.

The theorem only rules out this particular type of approximate subgroup. The unresolved inverse problem is to infer a common monomial approximation (or another sufficiently constrained approximate compact structure) from a large actual degree-two frame potential, or to obtain direct positive curvature/additive dispersion without such an inverse. Large F₂ by itself is not asserted equivalent to monomial approximability; no full native Half/J₂/BGS claim is made.
