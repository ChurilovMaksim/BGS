import Lean

/-! Finite positive-excess algebra only. Analytic compactness, Fourier cutoff,
    point-process convergence and the BGS law are not formalized here. -/
namespace AnalyticSingleExteriorEnergyPinFinite

theorem no_positive_excess (a b : Nat) (h : a+b=0) : a=0 ∧ b=0 := by omega

theorem two_cell_saturation (a b e : Nat) (ha : e≤a) (hb : e≤b)
  (h : a+b≤2*e) : a=e ∧ b=e := by omega

theorem weighted_no_excess (a b m n : Nat) (hm : 0<m) (hn : 0<n)
  (h : m*a+n*b=0) : a=0 ∧ b=0 := by
  have h1 : m*a=0 := by omega
  have h2 : n*b=0 := by omega
  rcases Nat.mul_eq_zero.mp h1 with hm0|ha
  · omega
  rcases Nat.mul_eq_zero.mp h2 with hn0|hb
  · omega
  exact ⟨ha,hb⟩

theorem weighted_norm_add (a b x y : Nat) : a*(x+y)+b*(x+y) = (a+b)*x+(a+b)*y := by
  simp only [Nat.mul_add, Nat.add_mul]
  omega

#print axioms no_positive_excess
#print axioms two_cell_saturation
#print axioms weighted_no_excess
#print axioms weighted_norm_add
end AnalyticSingleExteriorEnergyPinFinite
