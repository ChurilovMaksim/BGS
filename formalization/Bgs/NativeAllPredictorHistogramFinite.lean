import Lean

/-! Exact Boolean/integer coefficients of subset inclusion-exclusion for overlapping
predictors and operator-TV budgeting after tensoring two independently indexed records.
No asymptotic analytic assertion is formalized here. -/
namespace Bgs.NativeAllPredictorHistogramFinite

def terms : List Bool → List Int
 | [] => [1]
 | b::bs =>
     let tail := terms bs
     tail ++ tail.map (fun x => if b then -x else 0)

def allSilent : List Bool → Bool
 | [] => true
 | b::bs => !b && allSilent bs

theorem termsCount (xs : List Bool) : (terms xs).length = 2^xs.length := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    simp [terms, List.length_append, List.length_map, Nat.pow_succ, ih, Nat.mul_two]

theorem sumNeg (l : List Int) : (l.map (fun x => -x)).sum = -(l.sum) := by
  induction l with
  | nil => decide
  | cons x l ih => simp [ih,Int.neg_add]

theorem sumZero (l : List Int) : (l.map (fun _ => (0:Int))).sum = 0 := by
  induction l with
  | nil => decide
  | cons x l ih => simpa [List.map_cons] using ih

theorem censorMobius (xs : List Bool) : (terms xs).sum = if allSilent xs then 1 else 0 := by
  induction xs with
  | nil => decide
  | cons b xs ih =>
    cases b with
    | false =>
      simpa [terms, allSilent, List.sum_append, sumZero] using ih
    | true =>
      simp [terms, allSilent, List.sum_append, sumNeg]; omega

theorem weightedCensor (xs : List Bool) (w : Int) :
    w*(terms xs).sum = if allSilent xs then w else 0 := by
  rw [censorMobius]
  cases allSilent xs <;> simp

theorem tensorRefund (a b : Nat) :
    (1+2*a)*(1+2*b)=1+(2*a+2*b)+4*(a*b) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  rw [show 4*(a*b)=2*a*(2*b) by
        rw [show 4=2*2 by decide]
        simp [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]]
  omega

end Bgs.NativeAllPredictorHistogramFinite
#print axioms Bgs.NativeAllPredictorHistogramFinite.censorMobius
#print axioms Bgs.NativeAllPredictorHistogramFinite.tensorRefund
