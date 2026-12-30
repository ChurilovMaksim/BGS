import Lean

/-! Finite core of the good-origin maximal estimate, half-power, and saddle algebra.
No analytic sine-kernel universality, random limits, or continuous maximal theorem is stated in Lean. -/
namespace Bgs.OriginDensityIff
abbrev ArcRecord := Nat × Nat
def lengths : List ArcRecord → Nat
 | [] => 0
 | (l,_)::xs => l+lengths xs

def masses : List ArcRecord → Nat
 | [] => 0
 | (_,m)::xs => m+masses xs

theorem finite_witness_sum (D : Nat) (xs : List ArcRecord)
    (h : ∀ a ∈ xs, D*a.1 ≤ a.2) : D*lengths xs ≤ masses xs := by
  induction xs with
  | nil => simp [lengths,masses]
  | cons p xs ih =>
    obtain ⟨l,m⟩ := p
    have hh := h (l,m) (by simp)
    have ht := ih (fun a ha => h a (List.mem_cons_of_mem _ ha))
    simp only [lengths,masses,Nat.mul_add]
    exact Nat.add_le_add hh ht

theorem finite_enlarged_weak_cover (D K bad total : Nat) (xs : List ArcRecord)
    (h : ∀ a ∈ xs, D*a.1 ≤ a.2) (hb : bad ≤ K*lengths xs)
    (hm : masses xs ≤ total) : D*bad ≤ K*total := by
  have ha := Nat.mul_le_mul_left D hb
  have hsum := Nat.le_trans (finite_witness_sum D xs h) hm
  have hbound := Nat.mul_le_mul_left K hsum
  simpa only [Nat.mul_left_comm D K] using Nat.le_trans
    (by simpa only [Nat.mul_left_comm D K] using ha) hbound

theorem square_complex_modulus (a b : Int) :
    (a^2-b^2)^2+(2*a*b)^2=(a^2+b^2)^2 := by grind

theorem half_power_positive (a b : Int) (h : b^2 ≤ a^2) :
    (a^2-b^2)^2+(2*a*b)^2 ≤ 4*a^4 := by
  have ha := Int.sq_nonneg a
  have hb := Int.sq_nonneg b
  have hc := Int.mul_nonneg (show 0 ≤ a^2-b^2 by omega) (show 0 ≤ 3*a^2+b^2 by omega)
  grind

theorem stationary_gaussian_cancellation (t c x s q qp : Int) (h : t*qp=x-c) :
    (c+s-x)^2-(c-x)^2+2*t*(q+s*qp)=s^2+2*t*q := by grind

theorem winding_periodic_linear_remainder (p x r z qp : Int) (s : x=r+p) :
    z-x*qp=z-r*qp-p*qp := by grind

theorem far_absorption (s t e : Int) (h : 4*t*e≤s^2) :
    s^2≤2*s^2-4*t*e := by omega

theorem local_absorption (diff quad loss : Int) (hq : quad≤2*diff) (he : loss≤diff) :
    quad+2*loss≤4*diff := by omega

theorem annulus_ratio_square (r : Nat) : (2*r)^2=4*r^2 := by grind
theorem finite_variance_Fatou_sandwich (v h e : Int) (low : h-e≤v) (up : v≤h+e) :
    max (v-h) (h-v) ≤ e := by omega

theorem conjugating_factor_telescopes (a b c d : Int) :
    (a-b)+(b-c)+(c-d)+(d-a)=0 := by omega
theorem positive_frequency_no_DC : ¬(0:Nat) ∈ [6,7,8,9,10] := by decide

#print axioms finite_witness_sum
#print axioms finite_enlarged_weak_cover
#print axioms square_complex_modulus
#print axioms half_power_positive
#print axioms stationary_gaussian_cancellation
#print axioms winding_periodic_linear_remainder
#print axioms far_absorption
#print axioms local_absorption
#print axioms annulus_ratio_square
#print axioms finite_variance_Fatou_sandwich
#print axioms conjugating_factor_telescopes
#print axioms positive_frequency_no_DC
end Bgs.OriginDensityIff
