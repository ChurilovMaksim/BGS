# A uniform block-cost theorem for every pressure-normalized Hölder potential

**Companion to BGS-TRACE-1892.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Uniform block-cost extension of the local Gibbs shadow-packing theorem (TRACE1892).** The pointwise positivity hypothesis on its potential can be removed entirely for a mixing, positive-entropy hyperbolic toral automorphism. This generalizes the weighted recurrence theorem beyond pointwise-positive geometric weights. The literal native geometric potential already has the required positivity; this companion claims no additional native signed conclusion beyond the independent shadow-packing estimate.

Let A be a mixing hyperbolic toral automorphism of positive topological entropy, and let φ be a real Hölder potential with P_A(−φ)=0. Then there are c>0 and t₀<∞ such that
\[
             S_t\phi(x)=\sum_{j=0}^{t-1}\phi(A^jx)\ge ct
             \qquad(x\in\mathbb T^d,\ t\ge t_0). \tag{1}
\]
In particular a Hölder normalized potential need not be positive pointwise, but long consecutive weight intervals uniformly have positive cost.

## Proof

The variational principle gives h_ν(A)−∫φ dν≤0 for every invariant probability ν; since entropy is nonnegative, ∫φ dν≥0. The invariant probability simplex is weak-* compact, so the infimum of ∫φ is attained. If the minimum were zero, a minimizer would have h_ν=0 and would attain P_A(−φ)=0. It would therefore be the unique equilibrium state for the normalized Hölder potential.

That Gibbs equilibrium has strictly positive entropy. For clarity, this follows directly from a finite mixing Markov coding. The coding has positive topological entropy and finitely many states, so there is a fixed q for which from every state there exist two distinct admissible future words of length q. The Hölder Gibbs inequalities on a cylinder of length n and its length-(n+q) extension, evaluated at the same coded point in the extension, give
\[
  \frac{\widetilde\mu([w v])}{\widetilde\mu([w])}
   \ge C^{-2}\exp(-q\|\widetilde\phi\|_\infty)=:\delta>0
\]
for each admissible continuation v of a nonempty past cylinder w. Here the lifted potential is also pressure-normalized and has the usual uniform Gibbs constant C. Conditional on every admissible finite past, two future q-words have mass at least δ. Their entropy is at least the positive Bernoulli entropy H_Ber(δ), decreasing δ to ≤1/2 if necessary: take the indicator of one of these words and use the other as a lower bound for its complement probability. The entropy chain rule on consecutive q-blocks gives positive entropy rate ≥H_Ber(δ)/q. The finite-to-one Markov coding preserves metric entropy (the conditional name entropy given the entire factor point is bounded by the logarithm of the uniform finite coding multiplicity, divided by observation length). Hence the original Gibbs equilibrium has positive entropy, a contradiction.

Thus a:=min_ν∫φ dν>0. If (1) with c=a/2 failed for arbitrarily large t, choose x_t with S_tφ(x_t)/t<a/2. A subsequential weak-* limit of t^{-1}Σ_{j<t}δ_{A^jx_t} is invariant by telescoping against every continuous test, and its φ integral is ≤a/2, a contradiction.

## Consequence for weighted shadow packing

The earlier local Gibbs shadow-packing argument uses:

- the pressure-zero uniform weighted cylinder/language sum of each observed time interval, which holds for any normalized Hölder potential;
- on each omitted chunk a cost exp(−c times its length).

Replace its pointwise minimum a₀=inf φ>0 by c=a/2 in (1). Choose the long-run threshold so that all retained omitted chunks and short-lag omitted runs have length at least t₀ for sufficiently large m; finitely many small m can be absorbed into the constant. All graph-coloring, shifted-target observability, seam count, polynomial certificate and union budgets are unchanged, with the constants recalibrated to c. Therefore the same weighted local shadow-packing theorem holds on every mixing positive-entropy hyperbolic toral automorphism for every Hölder pressure-normalized potential, with no pointwise sign assumption.

A symbolic example of a negative pointwise potential is obtained from the full mixing two-symbol Bernoulli potential log 2 by adding an arbitrarily large Hölder coboundary g∘A−g. Pressure and all invariant averages remain unchanged, while individual values become negative. Thus the weakening is genuine and not a disguised positive assumption.

**External input and boundaries.** Standard mixing Anosov Markov coding, uniqueness and uniform Gibbs cylinder estimates for Hölder equilibrium states (Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, LNM 470, 1975; precisely the framework already used in the local shadow-packing proof). The new block-cost conclusion follows by the entropy/compactness argument just given. No external theorem on native quantum phases, no claim of Hölder-pressure result for arbitrary nonmixing systems with competing zero-entropy components, no unconditional BGS limit, and no new actual primitive signed estimate beyond the preceding native theorem are asserted.
