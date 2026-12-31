import Lean

/-! Finite core only. Countable limits, Herglotz compactness, and circular Dyson
Brownian determinantal identities are analytic input, not asserted here. -/
namespace Bgs.IteratedConditionalDensity

/-- Terms are pre-multiplied by their (scaled integral) conditional weights. -/
def total : List Nat → Nat
 | [] => 0
 | k :: ks => k + total ks

theorem member_le_total {a : Nat} {xs : List Nat} (h : a ∈ xs) :
    a ≤ total xs := by
  induction xs with
  | nil => simp at h
  | cons k ks ih =>
    rcases List.mem_cons.mp h with he | ht
    · simp [he, total]
    · have ha := ih ht
      simp only [total]
      omega

/-- After positive densities exhaust a fixed upper budget, every leftover count
is zero. This uses the inherited intensity, not the prelimit unit expectation. -/
theorem conditional_vacuum_sector (positive budget : Nat) (vac : List Nat)
    (hpos : budget ≤ positive) (hall : positive + total vac ≤ budget) :
    ∀ a ∈ vac, a = 0 := by
  intro a ha
  have hh := member_le_total ha
  omega

theorem truncated_leftover_cost (positive budget error : Nat) (vac : List Nat)
    (hpos : budget ≤ positive + error) (hall : positive + total vac ≤ budget) :
    total vac ≤ error := by omega

theorem loose_prelimit_budget_insufficient :
    3+total [0,1,1] ≤ 5 ∧ ¬(∀ a ∈ ([0,1,1] : List Nat), a=0) := by decide

/-- In a determinant term, permutation of the columns leaves no net linear
current. Sum on lists is used so the dimension is arbitrary. -/
def isum : List Int → Int
 | [] => 0
 | a :: xs => a + isum xs

theorem gauge_sum_invariant {xs ys : List Int} (h : xs.Perm ys) :
    isum xs = isum ys := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [isum, ih]
  | swap _ _ _ => simp only [isum]; omega
  | trans _ _ h1 h2 => exact h1.trans h2

theorem permutation_gauge_exponent {xs ys : List Int} (h : xs.Perm ys) (v : Int) :
    v * (isum xs - isum ys) = 0 := by
  rw [gauge_sum_invariant h]; simp

theorem current_center_stationarity (origin center time drift : Int)
    (h : 2*center=2*origin-time*drift) :
    2*(center-origin) = -(time*drift) := by omega

theorem horizontal_linear_cancellation (x dx u t q : Int) (hu : x-u+t*q=0) :
    (x+dx-u)^2-(x-u)^2+2*t*dx*q=dx^2 := by grind

theorem vertical_outer_derivative (y r t : Int) (hc : 2*t*r ≤ y) :
    -4*y+2*t*r ≤ -3*y := by omega

theorem saddle_displacement (b t d err : Int) (h : -(2*err)≤2*b-t*d)
    (k : 2*b-t*d≤2*err) :
    t*d-2*err≤2*b ∧ 2*b≤t*d+2*err := by omega

theorem box_current_invariance (imaginary drift : Int) :
    (imaginary+drift)-drift = imaginary := by omega

theorem joint_weak_error_assembly (g a bad good e defect : Nat)
    (hg : g≤a) (hb : bad+good ≤ e) (hk : defect ≤ g*(bad+good)) :
    defect ≤ a*e := Nat.le_trans hk (Nat.mul_le_mul hg hb)

#print axioms member_le_total
#print axioms conditional_vacuum_sector
#print axioms truncated_leftover_cost
#print axioms loose_prelimit_budget_insufficient
#print axioms gauge_sum_invariant
#print axioms permutation_gauge_exponent
#print axioms current_center_stationarity
#print axioms horizontal_linear_cancellation
#print axioms vertical_outer_derivative
#print axioms saddle_displacement
#print axioms box_current_invariance
#print axioms joint_weak_error_assembly
end Bgs.IteratedConditionalDensity
