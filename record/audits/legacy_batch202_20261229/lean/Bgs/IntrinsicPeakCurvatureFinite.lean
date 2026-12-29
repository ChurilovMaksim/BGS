import Lean

/-!
Scoped finite algebra for the intrinsic flat-Clark peak measure. Reproduces the exact
weak-Hilbert-test threshold, reciprocal-field and residue identities, the two-endpoint
mark cap, and normalization of empirical replicated lists. No probability limit is
asserted as formalized here.
-/
namespace Bgs.IntrinsicPeakCurvatureFinite

private theorem sqnn (x : Rat) : 0 ≤ x*x := by
  by_cases hn : 0 ≤ x
  · exact Rat.mul_nonneg hn hn
  · have hh : 0 ≤ -x := by grind
    have hp := Rat.mul_nonneg hh hh
    grind

/-- The nonnegative numerator of Re L/(b+L) dominates one quarter the denominator
whenever Re L >= 0 and |Im L| >= b >= 0. No monotone or tail estimate is assumed. -/
theorem weakHilbertQuarter (a v b : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b) (hv : b*b ≤ v*v) :
    (a+b)*(a+b)+v*v ≤ 4*(a*(a+b)+v*v) := by
  have hsq : 0 ≤ a*a := sqnn a
  have hab : 0 ≤ a*b := Rat.mul_nonneg ha hb
  have hvv : 0 ≤ v*v := sqnn v
  grind

/-- The inverse of a+ib is A+iB. Multiply out both coordinates. -/
theorem reciprocalFields (a b A B : Rat) (h : a*a+b*b ≠ 0)
    (hA : (a*a+b*b)*A=a) (hB : (a*a+b*b)*B= -b) :
    a*A-b*B=1 ∧ a*B+b*A=0 := by
  have h1 : (a*a+b*b)*(a*A-b*B-1)=0 := by grind
  have h2 : (a*a+b*b)*(a*B+b*A)=0 := by grind
  rcases Rat.mul_eq_zero.mp h1 with hn|hn
  · contradiction
  rcases Rat.mul_eq_zero.mp h2 with hn2|hn2
  · contradiction
  grind

/-- If d is the positive unfolded slope magnitude divided by π, its normalized
inverse-pole mass w is its reciprocal, equivalently wA=N² at the csc² sum A. -/
theorem inverseDerivativeMark (n d w A : Rat)
    (hA : d*(n*n)=A) (hw : d*w=1) : w*A=n*n := by grind

/-- Exact, factored deficit in the two-neighbor mark bound. -/
theorem twoNeighborDeficit (s t : Rat) :
    (s+t)^2*(s^2+t^2)-8*(s*t)^2=(s-t)^2*(s^2+4*s*t+t^2) := by grind

theorem twoNeighborCap (s t : Rat) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    8*(s*t)^2 ≤ (s+t)^2*(s^2+t^2) := by
  have hst := Rat.mul_nonneg hs ht
  have hss := sqnn s
  have htt := sqnn t
  have hd := sqnn (s-t)
  have hright : 0 ≤ s^2+4*s*t+t^2 := by grind
  have hdiff : 0 ≤ (s-t)^2 := by grind
  have hprod := Rat.mul_nonneg hdiff hright
  have h := twoNeighborDeficit s t
  grind

/-- Finite empirical marks with an arbitrary observable, covering raw moments,
weighted tests, and cutoffs without imposing a given probability limit. -/
def massSum (f : Rat → Rat) : List Rat → Rat
  | [] => 0
  | x :: xs => f x + massSum f xs

theorem massSumAppend (f : Rat → Rat) (xs ys : List Rat) :
    massSum f (xs ++ ys)=massSum f xs + massSum f ys := by
  induction xs with
  | nil => simp [massSum]; grind
  | cons x xs ih => simp [massSum,ih]; grind

def repeated (xs : List Rat) : Nat → List Rat
  | 0 => []
  | k+1 => xs ++ repeated xs k

theorem massSumRepeated (f : Rat → Rat) (xs : List Rat) (r : Nat) :
    massSum f (repeated xs r)=(r : Rat)*massSum f xs := by
  induction r with
  | zero => simp [repeated,massSum]
  | succ k ih =>
    rw [repeated,massSumAppend,ih]
    grind

end Bgs.IntrinsicPeakCurvatureFinite
