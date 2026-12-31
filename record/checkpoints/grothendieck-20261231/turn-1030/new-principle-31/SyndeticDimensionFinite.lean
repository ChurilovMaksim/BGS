import Mathlib

/-! Finite rational and integer algebra only; no trace formula or recurrence formalized. -/
namespace SyndeticDimensionFinite

def h : ℕ := 228725309250740208744750893347264645481
def R : ℕ := 2287253092507402087447508933472646454

theorem reference_odd : h % 2 = 1 ∧ R = h / 100 := by norm_num [h,R]

theorem neighboring_gcd : Nat.gcd h (h+2) = 1 := by norm_num [h, Nat.gcd]

theorem physical_reference_budget :
  8*(h:ℚ)*((h:ℚ)+2*(R:ℚ))*101/(10^80) + 2*(h:ℚ)*10000*101/(10^80) < 44/100 := by
  norm_num [h,R]

theorem crt_square (b₁ b₂ e₁ e₂ H : ℤ) :
  (2*b₁+H*e₁)^2-2*(2*b₂+H*e₂)^2 =
  4*(b₁^2-2*b₂^2)+4*H*(b₁*e₁-2*b₂*e₂)+H^2*(e₁^2-2*e₂^2) := by ring

theorem square_difference (b d : ℤ) : b^2-d^2 = (b-d)*(b+d) := by ring

theorem rank_threshold (r L : ℚ)
    (hr : 0 ≤ r) (hL : (h:ℚ)-5 ≤ 101*L) (hB : L ≤ 2*r) :
    ((h:ℚ)-5)/202 ≤ r := by linarith

#print axioms reference_odd
#print axioms neighboring_gcd
#print axioms physical_reference_budget
#print axioms crt_square
#print axioms square_difference
#print axioms rank_threshold
end SyndeticDimensionFinite
