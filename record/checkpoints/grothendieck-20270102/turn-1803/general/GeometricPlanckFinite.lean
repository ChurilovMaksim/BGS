import Std.Tactic

/-- Proper-period rotation multiplicity, after clearing the positive orbit length. -/
theorem cyclic_weight_repetition (p q w : Nat) :
    (p*q)*w=q*(p*w) := by
  ac_rfl

/-- Centered same-orbit baseline at finite formal numerator scale. -/
theorem centered_baseline_numerators (n m : Int) :
    (n+m-1)-m=n-1 := by omega

/-- The nonzero trace left after deleting one bounded eigenvalue. -/
theorem remove_one_mass (mass top cutoff : Int) (h : mass≥top+cutoff) :
    mass-top≥cutoff := by omega

/-- Fixed-measure low/high spectral split. -/
theorem high_mass_from_low_cap (mass low cap : Int)
    (h₁ : mass≥2*cap) (h₂ : low≤cap) : mass-low≥cap := by omega

#print axioms cyclic_weight_repetition
#print axioms centered_baseline_numerators
#print axioms remove_one_mass
#print axioms high_mass_from_low_cap
