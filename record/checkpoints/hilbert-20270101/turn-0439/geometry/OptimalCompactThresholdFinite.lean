import Lean

/-! Finite and exact exponent/denominator arithmetic for the compact-model threshold.
This does not formalize Lie theory, Haar integration, or physical asymptotics. -/
namespace Bgs.OptimalCompactThresholdFinite

theorem midpointRat (l h : Rat) (h0 : l < h) :
  l < (l + h) / 2 ∧ (l + h) / 2 < h := by grind

theorem markInterval (b γ x η : Rat) (hx : x ≤ 1) (hg : 0 ≤ γ)
    (loss : b < (1-2*γ)*x) (library : b+γ < 2/3)
    (curv : b+2*γ < 1-2*η) :
    ∃ a : Rat, b+γ*x < a ∧ a < (1-γ)*x ∧ a < 1-2*η-γ*x ∧ a < 2/3 := by
  have hγx : γ*x ≤ γ := by have h := Rat.mul_le_mul_of_nonneg_left hx hg; simpa using h
  have h1 : b+γ*x < (1-γ)*x := by grind
  have h2 : b+γ*x < 1-2*η-γ*x := by grind
  have h3 : b+γ*x < 2/3 := by grind
  by_cases u : (1-γ)*x ≤ 1-2*η-γ*x
  · by_cases v : (1-γ)*x ≤ 2/3
    · obtain ⟨hl,hh⟩ := midpointRat _ _ h1
      refine ⟨_,hl,hh,?_,?_⟩ <;> grind
    · obtain ⟨hl,hh⟩ := midpointRat _ _ h3
      refine ⟨_,hl,?_,?_,hh⟩ <;> grind
  · by_cases v : 1-2*η-γ*x ≤ 2/3
    · obtain ⟨hl,hh⟩ := midpointRat _ _ h2
      refine ⟨_,hl,?_,hh,?_⟩ <;> grind
    · obtain ⟨hl,hh⟩ := midpointRat _ _ h3
      refine ⟨_,hl,?_,?_,hh⟩ <;> grind

theorem optimalSecondThreshold (a : Rat) (h : 3/8 < a) : 4*(1-2*a)<1 := by grind
theorem equalitySecondThreshold : (4 : Rat)*(1-2*(3/8))=1 := by grind

theorem polarSlot (σ : Rat) (h0 : 0 ≤ σ) (h1 : σ ≤ 1) :
    (1-σ)*(1-σ) ≤ 1-σ*σ := by
  have h := Rat.mul_nonneg h0 (show 0 ≤ 1-σ by grind)
  grind

theorem sevenRank (a b c d r : Rat) (ha : a ≤ r) (hb : b ≤ r) (hc : c ≤ r)
    (hd : d ≤ 4*r) : a+b+c+d ≤ 7*r := by grind

theorem twoLocalGrids (d e L : Int) (hd : d ∣ L) (he : e ∣ L) (m n : Int) :
    ∃ k : Int, L*(m*e+n*d) = k*d*e := by
  obtain ⟨a,ha⟩ := hd
  obtain ⟨b,hb⟩ := he
  refine ⟨m*a+n*b,?_⟩
  calc
    L*(m*e+n*d) = L*(m*e)+L*(n*d) := by grind
    _ = (d*a)*(m*e)+(e*b)*(n*d) := by rw [← ha, ← hb]
    _ = (m*a+n*b)*d*e := by grind

#print axioms midpointRat
#print axioms markInterval
#print axioms optimalSecondThreshold
#print axioms equalitySecondThreshold
#print axioms polarSlot
#print axioms sevenRank
#print axioms twoLocalGrids
end Bgs.OptimalCompactThresholdFinite
