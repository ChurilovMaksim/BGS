import Lean

/-! Exact rational steps for the positive Poisson density mixture and
its Green-kernel contradiction. No complex harmonic analysis formalized. -/
namespace ConditionalJensenDriftFinite

theorem harmonic_cancellation (eps a b : Rat) (h : a = b) :
    eps*a - eps*b = 0 := by
  grind

theorem representative_mass (eps : Rat) : eps + (1-eps) = 1 := by
  grind

theorem nonnegative_boundary (p : Rat) (hp : p ≤ 3) :
    0 ≤ 1 - p/4 := by
  grind

theorem witness_strict (eps K u ref : Rat)
    (hu : u ≤ -eps*K) (h : -eps*K < ref) : u < ref := by
  grind

theorem atom_contribution (eps K boundary : Rat)
    (hb : boundary ≤ 0) : -eps*K + boundary ≤ -eps*K := by
  grind

#print axioms harmonic_cancellation
#print axioms representative_mass
#print axioms nonnegative_boundary
#print axioms witness_strict
#print axioms atom_contribution
end ConditionalJensenDriftFinite
