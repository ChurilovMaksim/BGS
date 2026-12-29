# Sharp explicit square cost for an arbitrary sparse charge family, and a high-chaos moment-only obstruction

This is a finite-dimensional corollary/verification companion to the sparse-family source b6895e28, not a second assertion of its general variational theorem. Write T_h for its set of prescribed ordered charge pairs at maximal total degree h. For the unbalanced real law include the conjugate pair as specified there. Then

    min ||w||₂ ∼ N^h [ Σ_((a,b)∈T_h) 1/(a!b!) ]^(1/2).

In particular only the **actually present** maximal bidegrees enter this explicit cost; two lower-charge holes need not be filled by the full mixed-degree ball. To see the formula define the complex Wick polynomials by the formal generating series
 exp(tz+u z̄−tu)=Σ H_(a,b)(z,z̄)t^a u^b/(a!b!).
They are monic with correction terms only at (a−j,b−j), so they form a triangular orthogonal basis adapted to the sparse downset. For standard circular G, E exp(tG+u Ḡ)=exp(tu); using a second pair of variables for the conjugate generating function yields E[H_(a,b)(G) overline(H_(c,d)(G))]=a!b! δ_ac δ_bd. Thus the Riesz representative of the leading evaluation functional on this polynomial span is
 Σ_((a,b)∈T_h) H_(a,b)/(a!b!),
a real polynomial by conjugate-pair closure (self-conjugate terms are real). Its norm squared is the indicated sum. At r=2 the reciprocal monic minimum is precisely this dual norm. This recovers (i) balanced one top (s,s): 1/s!, (ii) an unequal pair and conjugate: sqrt(2/(a!b!)), and (iii) a full total-degree ball: sqrt(2^h/h!). It does not imply the same simple sum for r≠2.

One cannot prove a uniform L¹ comparison for arbitrary growing-dimensional test vectors just by asserting determinacy of *all* high-degree Gaussian-chaos laws. Already for X∼Exp(1), integer s>2, the positive variable X^s is Stieltjes moment indeterminate. An explicit elementary counterexample to the argument is to put densities
 e^(−x) [1±(1/2)sin(t x−φ)], x≥0,   φ=π/s, t=tan φ,
on the underlying x-coordinate and push them forward by x↦x^s. For every integer k≥0,
 ∫ x^(sk) e^(−x) sin(tx−φ) dx
 = (sk)! (1+t²)^(−(sk+1)/2) sin((sk+1)φ−φ)=0.
The two probability laws therefore share EVERY raw moment, yet are different since x↦x^s is injective and the sine perturbations differ on sets of positive measure. Accordingly their absolute deviations from some threshold must differ: the function c↦E|X^s−c| determines the distribution by one-sided derivatives. This is a scalar limitation on an attempted method of proof, not a counterexample to the genuine design or to either completed high-order result. The Gaussian first-trace-vector approximation and exact bounded correction in the main sources avoid this issue.
