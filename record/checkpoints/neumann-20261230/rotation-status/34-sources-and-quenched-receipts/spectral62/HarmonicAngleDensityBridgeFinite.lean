import Lean

/-! Finite positive averaging and composition interfaces only. The analytic
free heat and conditional probabilistic limits are not treated as axioms. -/
namespace Bgs.HarmonicAngleDensityBridge

def sm : List Int → Int
 | [] => 0
 | a::r => a+sm r
def weighted (xs : List (Int × Int)) : Int := sm (xs.map (fun p => p.1*p.2))
def weights (xs : List (Int × Int)) : Int := sm (xs.map Prod.fst)
def truncated (c : Int) (xs : List (Int × Int)) : Int :=
  sm (xs.map (fun p => p.1*min p.2 c))

theorem truncated_row_jensen (xs : List (Int × Int)) (c : Int)
    (h : ∀ p ∈ xs, 0≤p.1) : truncated c xs ≤ min (weighted xs) (c*weights xs) := by
  induction xs with
  | nil => simp [weighted,weights,truncated,sm]
  | cons p rest ih =>
    obtain ⟨w,v⟩ := p
    have hw := h (w,v) (by simp)
    have ht := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    have h1 := Int.mul_le_mul_of_nonneg_left (show min v c ≤ v by omega) hw
    have h2 := Int.mul_le_mul_of_nonneg_left (show min v c ≤ c by omega) hw
    simp only [weighted,weights,truncated,List.map_cons,sm] at *
    grind

theorem barycentric_domination (avg density cap : Int) (h : avg≤density) :
    min avg cap≤min density cap := by omega

theorem no_defect_at_equal_total (a b c d : Nat) (h : a≤c) (k : b≤d)
    (e : a+b=c+d) : a=c ∧ b=d := by omega

theorem composition_two_cuts (a b c d x y : Int) :
    a*(c*x+d*y)+b*(c*x+d*y)=(a+b)*c*x+(a+b)*d*y := by grind

theorem haar_column_balance (p q n : Nat) (h : p+q=n) : n-p=q := by omega

theorem elapsed_cauchy_moment (a : Nat) (k u v : Nat) :
    a^(k*u)*a^(k*v)=a^(k*(u+v)) := by rw [Nat.mul_add,Nat.pow_add]

theorem angular_minimality_guard (initial output cutoff err : Nat)
    (h : min initial cutoff≤min output cutoff+err) : min initial cutoff-min output cutoff≤err := by omega

theorem preserved_mark_gap (top low correction : Int) (h : top=low+correction) :
    correction=top-low := by omega

#print axioms truncated_row_jensen
#print axioms barycentric_domination
#print axioms no_defect_at_equal_total
#print axioms composition_two_cuts
#print axioms haar_column_balance
#print axioms elapsed_cauchy_moment
#print axioms angular_minimality_guard
#print axioms preserved_mark_gap
end Bgs.HarmonicAngleDensityBridge
