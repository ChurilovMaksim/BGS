import Lean

/-! Exact finite all-label census identities used by BGS-TRACE-2012.
No convergence, operator gaps or probabilistic limit is postulated here. -/
namespace Bgs.BlindIntervalAllLabelCensusFinite

/-- Count ordered pairs by grouping a list of first choices and repeating
the list of second choices once for each first choice. -/
theorem rectangularPairs {α β : Type} (xs : List α) (ys : List β) :
    (xs.flatMap (fun _ => ys)).length = xs.length*ys.length := by
  induction xs with
  | nil => simp
  | cons a t ih => simp [ih, Nat.add_mul, Nat.add_comm]

/-- Every equal-census pair lies within its unique count bin; the sum of
bin-pair counts equals the sum of squared bin sizes including diagonal. -/
theorem sameBinPairSquares {α : Type} (bins : List (List α)) :
    (bins.map (fun b => (b.flatMap (fun _ => b)).length)).sum =
    (bins.map (fun b => b.length*b.length)).sum := by
  induction bins with
  | nil => rfl
  | cons b t ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [rectangularPairs b b, ih]

/-- Finite squared-census discrepancy expands with the actual cross term. -/
theorem signedCensusL2Expansion (ps : List (Rat × Rat)) :
    (ps.map (fun p => (p.1-p.2)*(p.1-p.2))).sum =
    (ps.map (fun p => p.1*p.1)).sum - 2*(ps.map (fun p => p.1*p.2)).sum +
    (ps.map (fun p => p.2*p.2)).sum := by
  induction ps with
  | nil => simp <;> grind
  | cons a t ih => simp only [List.map_cons, List.sum_cons]; rw [ih]; grind

def factorial : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*factorial n

def falling : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, r+1 => (n+1)*falling n r

/-- The non-normalized, all-order Poisson Palm-factorial identity.
Canceling the common factors produces (j+r)_r p_(j+r) = λ^r p_j. -/
theorem factorialPalmShift (j r : Nat) :
    falling (j+r) r * factorial j = factorial (j+r) := by
  induction r with
  | zero => simp [falling]
  | succ r ih =>
    change ((j+r+1)*falling (j+r) r)*factorial j = (j+r+1)*factorial (j+r)
    rw [Nat.mul_assoc]
    exact congrArg (fun x : Nat => (j+r+1)*x) ih

/-- Elementary weighted-tail cutoff used in arbitrary fixed moment order.
The factor (1+R) is retained, no bounded-support assumption on the census. -/
theorem weightedTailCutoff (j R s : Nat) (h : R ≤ j) :
    (1+R)*(1+j)^s ≤ (1+j)^(s+1) := by
  have hh : 1+R ≤ 1+j := by omega
  have hh' := Nat.mul_le_mul_right ((1+j)^s) hh
  simpa [Nat.pow_succ, Nat.mul_comm] using hh'

end Bgs.BlindIntervalAllLabelCensusFinite
#print axioms Bgs.BlindIntervalAllLabelCensusFinite.rectangularPairs
#print axioms Bgs.BlindIntervalAllLabelCensusFinite.sameBinPairSquares
#print axioms Bgs.BlindIntervalAllLabelCensusFinite.signedCensusL2Expansion
#print axioms Bgs.BlindIntervalAllLabelCensusFinite.factorialPalmShift
#print axioms Bgs.BlindIntervalAllLabelCensusFinite.weightedTailCutoff
