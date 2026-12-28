import Std

/-! Narrow finite arithmetic kernels for the asynchronous subset window
soft-loss proof, witness scheduling and variable Schatten budget. The
native gaps, Hilbert norms, Haar-angle and analytic trace bounds are
not formalized here. -/
namespace Bgs.AsynchronousSubsetMonitorWindowGapFinite

/-- The two hard squared losses, each controlled by its own witness
triple's soft squared losses, sum to the claimed eight-fold budget. -/
theorem tripleSquaredBudget (a b c u v : Nat)
    (hu : u≤2*(a+b)) (hv : v≤6*(a+b+c)) : u+v≤8*(a+b+c) := by omega

/-- A witness vector's squared norm need not be reset to one: preceding
soft losses and the local projection loss each consume the same budget. -/
theorem witnessNormBudget (total startLoss projectionLoss cap : Nat)
    (hs : startLoss≤cap) (hp : projectionLoss≤cap) :
    total-(startLoss+projectionLoss)≥total-2*cap := by omega

/-- With actual state losses summed in a finite prefix, multiplication by
2 commutes with the movement budget (integer telescoping shadow). -/
theorem doubledMovement (xs : List Nat) :
    (xs.map (fun x=>2*x)).sum=2*xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih => simp [ih,Nat.mul_add]

/-- All witness indices inside a window are also contained in the larger
calendar window; two witnesses need not be disjoint or simultaneous. -/
theorem witnessInside (j start len : Nat) (hlo : start≤j) (hhi : j+2<start+len) :
    start≤j ∧ j<start+len ∧ start≤j+1 ∧ j+1<start+len ∧
          start≤j+2 ∧ j+2<start+len := by omega

/-- Exact first-output projection comparison in the bad same-sign case,
with budgets scaled by four. -/
theorem firstOutputBound (a b : Nat) (ha : a≤1) (hb : b≤1) : a+b≤2 := by omega

/-- Defect count is additive over successive (not necessarily active)
columns. No count is incurred for an empty active family. -/
theorem defectAdd (xs ys : List Bool) :
    ((xs++ys).map (fun b=>if b then (1:Nat) else 0)).sum =
      (xs.map (fun b=>if b then (1:Nat) else 0)).sum +
      (ys.map (fun b=>if b then (1:Nat) else 0)).sum := by simp

/-- One observed consecutive triple provides three active positions,
regardless of the presence of other rows. -/
theorem tripleDistinct (j : Nat) : j≠j+1 ∧ j≠j+2 ∧ j+1≠j+2 := by omega

/-- The geometric Cauchy sum below a defect cutoff: finite powers of two. -/
def geomTwo : Nat → Nat
  | 0 => 1
  | j+1 => geomTwo j + 2^(j+1)

theorem geomTwoBound (j : Nat) : geomTwo j≤2^(j+1) := by
  induction j with
  | zero => decide
  | succ k ih =>
    simp only [geomTwo]
    rw [Nat.pow_succ 2 (k+1)]
    omega

/-- One exponent weight per window, after equalizing products with the
aggregate, has normalized total equal to one. Here the denominator-free
integer relation is expressed as sum of the supplied weight numerators. -/
theorem normalizedWindowWeights (ws : List Nat) (W : Nat) (h : ws.sum=W) :
    (ws.map id).sum=W := by simpa using h

end Bgs.AsynchronousSubsetMonitorWindowGapFinite
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.tripleSquaredBudget
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.witnessNormBudget
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.doubledMovement
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.witnessInside
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.firstOutputBound
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.defectAdd
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.tripleDistinct
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.geomTwoBound
#print axioms Bgs.AsynchronousSubsetMonitorWindowGapFinite.normalizedWindowWeights
