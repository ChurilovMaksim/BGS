import Lean

/-! Exact scalar kernels for the balanced wrap and tensor-grid calculation.
No classification, native approximation or convergence result is formalized here. -/
namespace Bgs.CompactModelWrapFinite

theorem wrapSignedUpper (m : Int) : m ≤ m*m := by
  by_cases h : 0 ≤ m
  · by_cases z : m = 0
    · simp [z]
    · have h1 : 1 ≤ m := by omega
      have hh := Int.mul_le_mul_of_nonneg_right h1 h
      simpa using hh
  · have hh := Int.mul_nonneg_of_nonpos_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge h)) (Int.le_of_lt (Int.lt_of_not_ge h))
    omega

theorem wrapSignedLower (m : Int) : -m ≤ m*m := by
  have hh := wrapSignedUpper (-m)
  grind

def energy (xs : List Rat) := (xs.map (fun x => x*x)).sum
def dispersion (xs : List Rat) (n s : Rat) :=
  (xs.map (fun x => (n*x-s)*(n*x-s))).sum

theorem square_nonneg_rat (a : Rat) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Rat.mul_nonneg h h
  · have hh : 0 ≤ -a := by grind
    have hz := Rat.mul_nonneg hh hh
    grind

theorem dispersionNonneg (xs : List Rat) (n s : Rat) : 0 ≤ dispersion xs n s := by
  induction xs with
  | nil => simp [dispersion]
  | cons x xs ih =>
    have h := square_nonneg_rat (n*x-s)
    simp only [dispersion, List.map_cons, List.sum_cons] at *
    grind

theorem dispersionIdentity (xs : List Rat) (n s : Rat) :
    dispersion xs n s =
      n*n*energy xs - 2*n*s*xs.sum + (xs.length : Rat)*s*s := by
  induction xs with
  | nil => simp [dispersion, energy]; grind
  | cons x xs ih =>
    simp [dispersion, energy] at *
    grind

theorem finiteCauchy (xs : List Rat) :
    xs.sum * xs.sum ≤ (xs.length : Rat) * energy xs := by
  cases xs with
  | nil => simp [energy]
  | cons x ys =>
    let xs := x :: ys
    have h := dispersionNonneg xs (xs.length : Rat) xs.sum
    rw [dispersionIdentity] at h
    have hp : (0 : Rat) < (xs.length : Rat) := by
      simp [xs]
      grind
    change xs.sum * xs.sum ≤ (xs.length : Rat) * energy xs
    by_cases hn : xs.sum * xs.sum ≤ (xs.length : Rat) * energy xs
    · exact hn
    · have hq : (0:Rat) < xs.sum * xs.sum - (xs.length : Rat) * energy xs := by grind
      have hz := Rat.mul_pos hp hq
      grind

theorem squareSplit (n K m M L : Nat) (h : m*(K*K*8) ≤ n)
    (hM : M ≤ K) (hL : L ≤ K) : m*M*L*8 ≤ n := by
  have h1 := Nat.mul_le_mul hM hL
  have h2 := Nat.mul_le_mul_left m h1
  have h3 := Nat.mul_le_mul_right 8 h2
  grind

theorem halfPrimeGrid (j : Nat) (h : 2 ≤ j) :
    j+j+1 ≤ 3*j ∧ 3*j ≤ 2*(j+j+1) := by omega

#print axioms wrapSignedUpper
#print axioms wrapSignedLower
#print axioms dispersionNonneg
#print axioms dispersionIdentity
#print axioms finiteCauchy
#print axioms squareSplit
#print axioms halfPrimeGrid
end Bgs.CompactModelWrapFinite
