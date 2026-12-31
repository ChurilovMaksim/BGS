import Lean

-- Algebraic finite guards only; no actual structural conjugacy theorem formalized.
theorem coeff_at_nonresonance (a mu lam : Int) (h : a*mu=a*lam) (hne : mu≠lam) : a=0 := by
  have hz : a*(mu-lam)=0 := by grind
  rcases Int.mul_eq_zero.mp hz with h0 | h0
  · exact h0
  · omega

theorem bounded_pell_power_guard : (5:Nat)^2>6 ∧ (6:Nat)^2>5 := by decide

theorem pair_max_gap (x y z : Nat) (hx : x>2*y) (hz : z≤y) : x>y+z := by omega

theorem positive_normalization (a b : Int) (ha : a>0) (hb : b>0) : a*b>0 := Int.mul_pos ha hb

#print axioms coeff_at_nonresonance
#print axioms bounded_pell_power_guard
#print axioms pair_max_gap
#print axioms positive_normalization
