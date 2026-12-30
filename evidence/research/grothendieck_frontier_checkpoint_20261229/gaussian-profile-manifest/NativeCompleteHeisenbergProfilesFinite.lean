import Lean

/-! Exact finite energy and partition kernels used by the positive spectral
profile extraction. The full analytic vague/tempered compactness, HS kernels,
Gaussian path, weak law and native design inputs are outside this module. -/
namespace Bgs.NativeCompleteHeisenbergProfilesFinite

def squareMass : List Rat → Rat
  | [] => 0
  | x :: xs => x*x + squareMass xs

theorem partition_square (a b : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a*a+b*b ≤ (a+b)*(a+b) := by
  have hh := Rat.mul_nonneg ha hb
  grind

/-- Two pieces of neighboring source bins meet in each shifted bin. -/
theorem shifted_square (a b : Rat) :
    (a+b)*(a+b) ≤ 2*(a*a+b*b) := by
  have hh : 0 ≤ (a-b)*(a-b) := by
    by_cases h : 0 ≤ a-b
    · exact Rat.mul_nonneg h h
    · have h' : 0 ≤ b-a := by grind
      have hh' := Rat.mul_nonneg h' h'
      grind
  grind

/-- The nonnegative cross term at a geometric displacement is not discarded
from the actual pair autocorrelation. -/
theorem split_pair (a b c d : Rat) :
    (a+b)*(c+d)=a*c+b*d+(a*d+b*c) := by grind

theorem split_pair_floor (a b c d : Rat)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c) (hd : 0≤d) :
    a*c+b*d≤(a+b)*(c+d) := by
  have h1 := Rat.mul_nonneg ha hd
  have h2 := Rat.mul_nonneg hb hc
  rw [split_pair]
  grind

/-- Splitting a source bin across both adjacent shifted bins never increases
its own squared energy. -/
theorem split_energy (a b : Rat) (ha : 0≤a) (hb : 0≤b) :
    a*a+b*b≤(a+b)^2 := by
  have h := partition_square a b ha hb
  grind

theorem squareMass_nonneg (xs : List Rat) : 0 ≤ squareMass xs := by
  induction xs with
  | nil => simp [squareMass] <;> grind
  | cons x xs ih =>
    have h : 0 ≤ x*x := by
      by_cases hx : 0 ≤ x
      · exact Rat.mul_nonneg hx hx
      · have hx' : 0 ≤ -x := by grind
        have h' := Rat.mul_nonneg hx' hx'
        grind
    simp [squareMass]
    grind

/-- Exact energy addition over a finite profile list. -/
theorem squareMass_append (xs ys : List Rat) :
    squareMass (xs ++ ys)=squareMass xs+squareMass ys := by
  induction xs with
  | nil => simp [squareMass] <;> grind
  | cons x xs ih =>
    simp [squareMass,ih]
    grind

theorem squareMass_prefix (xs ys : List Rat) :
    squareMass xs≤squareMass (xs ++ ys) := by
  rw [squareMass_append]
  have h := squareMass_nonneg ys
  grind

/-- A maximum occupied bin can be divided among at most three tangent bins.
This is the finite bound that prices a new greedy profile. -/
theorem three_bin_square (a b c : Rat) :
    (a+b+c)^2≤3*(a*a+b*b+c*c) := by
  have h1 : (a+b)^2≤2*(a*a+b*b) := by
    have := shifted_square a b
    grind
  have h2 : (a+c)^2≤2*(a*a+c*c) := by
    have := shifted_square a c
    grind
  have h3 : (b+c)^2≤2*(b*b+c*c) := by
    have := shifted_square b c
    grind
  grind

/-- Profile plus remainder decomposition at each varying finite extraction. -/
theorem residual_monotone (total e1 e2 r1 r2 : Rat)
    (h1 : total=e1+r1) (h2 : total=e1+e2+r2) (he : 0≤e2) :
    r2≤r1 := by grind

#print axioms partition_square
#print axioms shifted_square
#print axioms split_pair
#print axioms split_pair_floor
#print axioms split_energy
#print axioms squareMass_nonneg
#print axioms squareMass_append
#print axioms squareMass_prefix
#print axioms three_bin_square
#print axioms residual_monotone
end Bgs.NativeCompleteHeisenbergProfilesFinite
