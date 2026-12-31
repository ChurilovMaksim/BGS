import Std

/-! Constituent kernels of the continuous, uncoloured proper-seam theorem.
All squared scalar norms below have denominators cleared. The analytic
one-copy theorem and the full physical spectral limit are not formalized. -/
namespace Bgs.NativeContiguousMovingBandFinite

/-- Unit-vector smooth chart correlation has a genuinely quadratic deficit,
not a linear boundary loss. -/
theorem squarePartitionGram (a b c d R : Int)
    (hx : a*a+b*b=R) (hy : c*c+d*d=R) :
    (a-c)*(a-c)+(b-d)*(b-d)=2*(R-(a*c+b*d)) := by
  simp only [Int.sub_mul, Int.mul_sub] at *
  simp only [Int.mul_comm c a, Int.mul_comm d b] at *
  omega

/-- Integer labels in a sufficiently narrow moving modular ball do not wrap:
a multiple of N strictly between -N and N vanishes. -/
theorem multipleNoWrap (n z q : Int) (hn : 0<n) (hz : z=q*n)
    (hlo : -n<z) (hhi : z<n) : z=0 := by
  by_cases hp : 1≤q
  · have h := Int.mul_le_mul_of_nonneg_right hp (by omega : 0≤n)
    simp at h
    omega
  · by_cases hm : q≤ -1
    · have h := Int.mul_le_mul_of_nonneg_right hm (by omega : 0≤n)
      simp at h
      omega
    · have h : q=0 := by omega
      simp [h] at hz
      exact hz

/-- Explicit max-coordinate bound for the bare T=(3,2;4,3) recurrence. -/
theorem catStepRange (a b R : Int) (ha : -R≤a ∧ a≤R) (hb : -R≤b ∧ b≤R) :
    -7*R≤3*a+2*b ∧ 3*a+2*b≤7*R ∧ -7*R≤4*a+3*b ∧ 4*a+3*b≤7*R := by omega

/-- Two lists with respectively q and q' spoiled dates have at most q+q'
spoiled dates in their union, without independence. -/
def count : List Bool → Nat
  | [] => 0
  | x::xs => (if x then 1 else 0)+count xs

theorem masksUnion (xs ys : List Bool) : count (List.zipWith (· || ·) xs ys) ≤ count xs + count ys := by
  induction xs generalizing ys with
  | nil => simp [count,List.zipWith]
  | cons x xs ih => cases ys with
    | nil => simp [count,List.zipWith]
    | cons y ys =>
      have h := ih ys
      cases x <;> cases y <;> simp [count,List.zipWith] <;> omega

/-- All good runs shorter than advertised contradict the total number of good
dates. -/
theorem longRun (q L r good : Nat) (hg : r≤good+2*q)
    (many : (2*q+1)*L+2*q < r) : (2*q+1)*L < good := by omega

/-- Degree counts split additively under marked temporal concatenation. -/
theorem appendDegree (xs ys : List Bool) : count (xs++ys)=count xs+count ys := by
  induction xs with
  | nil => simp [count]
  | cons x xs ih => cases x <;> simp [count, ih] <;> omega

end Bgs.NativeContiguousMovingBandFinite
