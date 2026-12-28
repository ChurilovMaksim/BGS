import Lean

/-! Finite constituent identities for BGS-TRACE-2007.
They formalize the nested-loss arithmetic, arbitrary finite-list tensor
energy budget, the traceless signed/positive phase identity, and four-event
whole-word inclusion--exclusion. The physical spectral gaps, operator
inequalities and asymptotic total-variation theorem are not formalized here. -/
namespace Bgs.BlindIntervalSignedRawGraphFinite

/-- Slack in the three-observation nested-projection squared-loss bound. -/
theorem nestedLossSOS (x y : Rat) :
    3*(x*x+y*y)-(x*x+(x+y)*(x+y)) = (x-y)*(x-y)+y*y := by grind

/-- Slack in the elementary conversion from squared loss to norm loss. -/
theorem normLossSlack (δ : Rat) :
    (1-δ/6)*(1-δ/6)-(1-δ/3)=δ*δ/36 := by grind

def total : List Rat → Rat
  | [] => 0
  | a :: xs => a + total xs

theorem totalScale (a : Rat) (ys : List Rat) :
    total (ys.map (fun b => a*b)) = a * total ys := by
  induction ys with
  | nil => simp [total]
  | cons y ys ih => simp [total, ih]; grind

def tensorBudget : List Rat → List Rat → Rat
  | [], _ => 0
  | a :: xs, ys => total (ys.map (fun b => a*b)) + tensorBudget xs ys

/-- Arbitrary finite prefix/suffix budgets multiply; no cardinality factor. -/
theorem tensorBudgetFactor (xs ys : List Rat) :
    tensorBudget xs ys = total xs * total ys := by
  induction xs with
  | nil => simp [tensorBudget, total]
  | cons a xs ih => simp [tensorBudget, total, totalScale, ih]; grind

theorem twoShoreBudget (xs ys : List Rat) (D : Rat)
    (hx : total xs = D) (hy : total ys = D) :
    tensorBudget xs ys = D*D := by rw [tensorBudgetFactor, hx, hy]

/-- Every single complex signed square has full positive squared mass as
its modulus, even when its marginal variation can vanish. -/
theorem phaseQuadratures (a b : Rat) :
    (a*a-b*b)*(a*a-b*b)+(2*a*b)*(2*a*b) = (a*a+b*b)*(a*a+b*b) := by grind

def flag (b : Bool) : Int := if b then 1 else 0

/-- Four global exclusions factor, regardless of ties or implications
between the events; expanding the product is the 16-term sieve. -/
theorem wholeBlockSieve (a b c d : Bool) :
    flag (!(a || b || c || d)) =
      (1-flag a)*(1-flag b)*(1-flag c)*(1-flag d) := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

end Bgs.BlindIntervalSignedRawGraphFinite
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.nestedLossSOS
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.normLossSlack
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.totalScale
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.tensorBudgetFactor
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.twoShoreBudget
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.phaseQuadratures
#print axioms Bgs.BlindIntervalSignedRawGraphFinite.wholeBlockSieve
