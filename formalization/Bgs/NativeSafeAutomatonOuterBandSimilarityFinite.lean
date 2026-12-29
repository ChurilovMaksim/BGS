import Lean

/-! Exact finite telescoping and reset-row arithmetic. The analytic
resolvent estimates, Riesz projections, and noncommuting operator
identification are proved in the source, not formalized here. -/
namespace NativeSafeAutomatonOuterBandSimilarity

def differences : List Int → List Int
  | [] => []
  | [_] => []
  | x :: y :: xs => (x-y) :: differences (y::xs)

def lastOr (a : Int) : List Int → Int
  | [] => a
  | x :: xs => lastOr x xs

theorem telescope (a : Int) (xs : List Int) :
    (differences (a::xs)).sum = a-lastOr a xs := by
  induction xs generalizing a with
  | nil => simp [differences, lastOr]
  | cons y ys ih =>
    simp only [differences, List.sum_cons, lastOr]
    rw [ih y]
    omega

theorem reset_row (v total tail : Int) (h : total = v-tail) :
    total-v = -tail := by omega

theorem first_color_row (v total color first tail_i tail_all : Int)
    (ht : total = v-tail_all) (hc : color = first-tail_i) :
    (total-color)-(v-first) = tail_i-tail_all := by omega

theorem lower_identification (normv normvj err : Nat)
    (h : normv ≤ normvj+err) (he : 2*err ≤ normv) :
    normv ≤ 2*normvj := by omega

end NativeSafeAutomatonOuterBandSimilarity
