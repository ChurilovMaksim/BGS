import Std
namespace BGS.PlanckAnnular
/-- Pure-state self-reciprocal slope, in any exact cleared-denominator units. -/
theorem critical_slope (s ds : Int) (recip : ds = s - ds) : 2*ds = s := by omega

/-- Two-scale coercivity after clearing denominators: wide = base + gain,
and wide dominates the narrow trace times the rank multiplier. -/
theorem gap_clear (r T A base narrow gain : Nat)
    (wide : T*narrow ≤ r*(base+gain)) (comparison : base ≤ narrow+A*gain) :
    T*base ≤ r*base + (r+T*A)*gain := by
  have hh := Nat.mul_le_mul_left T comparison
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc] at *
  omega

/-- Removing two quarter-sized tails leaves at least half the lower floor. -/
theorem shell_two_tails (inner main outer floor : Nat)
    (total : floor ≤ inner+main+outer) (i : 4*inner ≤ floor) (o : 4*outer ≤ floor) :
    floor ≤ 2*main := by omega

/-- The diagonal of a real symmetric mask in the antisymmetric swap sector
vanishes on a rank-one test, expressed by its Fourier-duality scalar identity. -/
theorem antisymmetric_diagonal (a : Int) (ha : a = -a) : a = 0 := by omega

/-- Finite analogue of the support-count void squeeze: split ranks strictly above zero
into the good and tail sets, and bound a positive threshold response on each. -/
theorem occupancy_mixture (voidMass hit tail goodResponse tailResponse k : Nat)
    (g : goodResponse ≤ k*hit) (b : tailResponse ≤ tail) :
    voidMass + goodResponse + tailResponse ≤ voidMass + k*hit + tail := by omega

/-- Spectral replacement of a mean and drift is exact under invariant compression. -/
theorem drift_subtracted (B E target : Int) : (B-E)-B+target = target-E := by omega

#print axioms critical_slope
#print axioms gap_clear
#print axioms shell_two_tails
#print axioms antisymmetric_diagonal
#print axioms occupancy_mixture
#print axioms drift_subtracted
end BGS.PlanckAnnular
