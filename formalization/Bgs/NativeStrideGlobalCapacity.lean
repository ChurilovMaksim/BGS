import Lean

/-! Exact finite dimension and real quadrature kernels. They do not prove
the native trace estimates, asymptotic discrepancy, or quantum BGS. -/
namespace Bgs.StrideGlobalCapacity

/-- All rank-r packets with P time labels fit, and the unoccupied
subspace has strictly less than one time period. -/
theorem rankCapacity (N P : Nat) (hP : 0 < P) :
    (N/P)*P ≤ N ∧ N-(N/P)*P<P := by
  have h := Nat.mod_add_div N P
  have h' := Nat.mod_lt N hP
  rw [Nat.mul_comm P (N/P)] at h
  omega

/-- Points in one P-grid row retain order through any common real shift. -/
theorem translatedSeparation (x r s : Rat) (h : r < s) : r+x<s+x := by grind

/-- A quadrature is a finite list of weights on points. -/
def evaluate {α : Type} (q : List (Rat × α)) (f : α → Rat) : Rat :=
  (q.map fun t => t.1*f t.2).sum

theorem evaluateAdd {α : Type} (q : List (Rat × α)) (f g : α → Rat) :
    evaluate q (fun x => f x + g x)=evaluate q f+evaluate q g := by
  induction q with
  | nil => simp [evaluate] <;> grind
  | cons a xs ih =>
    simp [evaluate] at ih ⊢
    grind

theorem evaluateScale {α : Type} (q : List (Rat × α)) (r : Rat) (f : α → Rat) :
    evaluate q (fun x => r*f x)=r*evaluate q f := by
  induction q with
  | nil => simp [evaluate]
  | cons a xs ih =>
    simp [evaluate] at ih ⊢
    grind

theorem evaluateZero {α : Type} (q : List (Rat × α)) :
    evaluate q (fun _ => 0)=0 := by
  induction q with
  | nil => simp [evaluate]
  | cons a xs ih =>
    simp [evaluate] at ih ⊢
    grind

/-- If two quadratures agree on a finite basis of real functions, they agree
on every specified linear combination, without dividing by any node gap. -/
def combine {α : Type} : List (Rat × (α → Rat)) → α → Rat
  | [] => fun _ => 0
  | x :: xs => fun y => x.1*(x.2 y)+combine xs y

theorem quadratureTransfer {α : Type} (q u : List (Rat × α))
    (fs : List (Rat × (α → Rat)))
    (hs : ∀ a ∈ fs, evaluate q a.2=evaluate u a.2) :
    evaluate q (combine fs)=evaluate u (combine fs) := by
  induction fs with
  | nil => simp [combine,evaluateZero]
  | cons a xs ih =>
    have h₁ := hs a (by simp)
    have h₂ := ih (fun z hz => hs z (by simp [hz]))
    change evaluate q (fun y => a.1*a.2 y + combine xs y)=
        evaluate u (fun y => a.1*a.2 y + combine xs y)
    rw [evaluateAdd,evaluateAdd,evaluateScale,evaluateScale,h₁,h₂]

end Bgs.StrideGlobalCapacity
#print axioms Bgs.StrideGlobalCapacity.rankCapacity
#print axioms Bgs.StrideGlobalCapacity.translatedSeparation
#print axioms Bgs.StrideGlobalCapacity.evaluateAdd
#print axioms Bgs.StrideGlobalCapacity.evaluateScale
#print axioms Bgs.StrideGlobalCapacity.quadratureTransfer
