import Lean

/-! Exact finite aggregation of squared deficits for the moving-threshold
consequence. Does not formalize the logarithm, the scalar contour law, or BGS. -/
namespace Bgs.NativeCancellationActionFinite

def W : List (Rat × Rat) → Rat
  | [] => 0
  | (w,_)::xs => w + W xs
def A : List (Rat × Rat) → Rat
  | [] => 0
  | (w,d)::xs => w*d + A xs
def S : List (Rat × Rat) → Rat
  | [] => 0
  | (w,d)::xs => w*d*d + S xs

theorem squareNN (x : Rat) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have h : 0 ≤ -x := by grind
    have hh := Rat.mul_nonneg h h
    grind

theorem aroundCenter (t : Rat) (s : List (Rat × Rat))
    (hw : ∀ p ∈ s, 0 ≤ p.1) :
    0 ≤ S s - 2*t*A s + t*t*W s := by
  induction s with
  | nil => simp [S,A,W] <;> grind
  | cons p xs ih =>
    rcases p with ⟨w,d⟩
    have w0 : 0 ≤ w := hw (w,d) (by simp)
    have hrest := ih (fun q hq => hw q (by simp [hq]))
    have hpos := Rat.mul_nonneg w0 (squareNN (d-t))
    simp only [S,A,W]
    grind

theorem weightedAggregate (s : List (Rat × Rat)) (hw : ∀ p ∈ s, 0 ≤ p.1) :
    A s * A s ≤ W s * S s := by
  induction s with
  | nil => simp [S,A,W] <;> grind
  | cons p xs ih =>
    rcases p with ⟨w,d⟩
    have w0 : 0 ≤ w := hw (w,d) (by simp)
    have ht : ∀ q ∈ xs, 0 ≤ q.1 := fun q hq => hw q (by simp [hq])
    have hrest := ih ht
    have hpos := Rat.mul_nonneg w0 (aroundCenter d xs ht)
    simp only [S,A,W]
    grind

end Bgs.NativeCancellationActionFinite

#print axioms Bgs.NativeCancellationActionFinite.aroundCenter
#print axioms Bgs.NativeCancellationActionFinite.weightedAggregate
