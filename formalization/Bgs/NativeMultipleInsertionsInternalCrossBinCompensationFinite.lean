import Lean

/-! Exact finite Cartesian block factorization and ordered bin complement.
The physical oscillatory and periodic mixing estimates remain analytic. -/
namespace Bgs.NativeMultipleInsertionsInternalCrossBinCompensationFinite

def mulSum (a : Int) (xs : List Int) : Int :=
  (xs.map (fun x => a*x)).sum

theorem mulSumFactor (a : Int) (xs : List Int) :
    mulSum a xs = a*xs.sum := by
  induction xs with
  | nil => simp [mulSum]
  | cons x xs ih =>
    simp [mulSum, Int.mul_add] at ih ⊢
    omega

def pairBlockSum (xs ys : List Int) : Int :=
  (xs.map (fun x => mulSum x ys)).sum

theorem pairBlockFactor (xs ys : List Int) :
    pairBlockSum xs ys = xs.sum*ys.sum := by
  induction xs with
  | nil => simp [pairBlockSum]
  | cons x xs ih =>
    simp [pairBlockSum, mulSumFactor] at ih
    simp [pairBlockSum, mulSumFactor, Int.add_mul, ih]

theorem twoBinCrossCompensation (a b diag : Int) :
    ((a+b)*(a+b)-diag) - (a*a+b*b-diag) = a*b+b*a := by
  simp [Int.mul_add, Int.mul_comm]
  omega

end Bgs.NativeMultipleInsertionsInternalCrossBinCompensationFinite
#print axioms Bgs.NativeMultipleInsertionsInternalCrossBinCompensationFinite.mulSumFactor
#print axioms Bgs.NativeMultipleInsertionsInternalCrossBinCompensationFinite.pairBlockFactor
#print axioms Bgs.NativeMultipleInsertionsInternalCrossBinCompensationFinite.twoBinCrossCompensation
