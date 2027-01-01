import Lean
namespace Bgs.ScalarMarkFinite

def squareSum : List Nat → Nat
 | [] => 0
 | x::xs => x*x + squareSum xs

theorem square_concentration (M : Nat) (xs : List Nat)
    (h : ∀ x ∈ xs, x ≤ M) : squareSum xs ≤ M*xs.sum := by
  induction xs with
  | nil => simp [squareSum]
  | cons x xs ih =>
    have hx : x ≤ M := h x (by simp)
    have htail : ∀ y ∈ xs, y ≤ M := by
      intro y hy
      exact h y (List.mem_cons_of_mem _ hy)
    have hs := Nat.mul_le_mul_right x hx
    have hr := ih htail
    simp [squareSum, Nat.mul_add]
    omega

theorem no_carry (b a t : Int) (hb : 0 < b)
    (hl : -b < a) (hu : a < b) (h : a+b*t=0) : a=0 ∧ t=0 := by
  have hc : a=-(b*t) := by omega
  by_cases ht : 0 < t
  · have hb' : b ≤ b*t := by
      simpa using Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega)
        (show 0 ≤ b by omega)
    skip
    omega
  · by_cases ht' : t < 0
    · have hbn : b*t ≤ -b := by
        simpa using Int.mul_le_mul_of_nonneg_left (show t ≤ -1 by omega)
          (show 0 ≤ b by omega)
      skip
      omega
    · have : t=0 := by omega
      simp_all

def evaluate (b : Int) : List Int → Int
 | [] => 0
 | x::xs => x+b*evaluate b xs

theorem bounded_lacunary (b : Int) (hb : 0 < b) (xs : List Int)
    (h : ∀ x ∈ xs, -b < x ∧ x < b) (hz : evaluate b xs = 0) :
    ∀ x ∈ xs, x=0 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := no_carry b x (evaluate b xs) hb hx.1 hx.2 hz
    intro y hy
    rcases List.mem_cons.mp hy with rfl | hy
    · exact ht.1
    · exact ih (fun q hq => h q (List.mem_cons_of_mem _ hq)) ht.2 y hy

end Bgs.ScalarMarkFinite
