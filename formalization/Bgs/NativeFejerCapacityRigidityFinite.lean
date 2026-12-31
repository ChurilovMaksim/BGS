import Std
/-! Exact finite variance and extremal mass-loss kernels behind the positive
Jensen correction; analytic Gaussian/Cauchy limits, large sieve, vague law
and Poisson summation are not asserted as formally proved here. -/
namespace Bgs.NativeFejerCapacityRigidity

def sq (s : List Int) : Int :=
  match s with
  | [] => 0
  | x :: r => x*x + sq r

def distanceTo (x : Int) (s : List Int) : Int :=
  match s with
  | [] => 0
  | y :: r => (x-y)*(x-y) + distanceTo x r

def pairSq (s : List Int) : Int :=
  match s with
  | [] => 0
  | x :: r => distanceTo x r + pairSq r

theorem distanceToFormula (x : Int) (s : List Int) :
    distanceTo x s = (s.length:Int)*x*x - 2*x*s.sum + sq s := by
  induction s with
  | nil => simp [distanceTo,sq]
  | cons y r ih =>
    simp [distanceTo,sq,ih]
    grind

/-- Cleared finite conditional variance equals the pairwise squared spread. -/
theorem exactVariance (s : List Int) :
    (s.length:Int) * sq s - s.sum * s.sum = pairSq s := by
  induction s with
  | nil => simp [sq,pairSq]
  | cons x r ih =>
    simp [sq,pairSq,distanceToFormula]
    grind

theorem distanceNonneg (x : Int) (s : List Int) : 0 ≤ distanceTo x s := by
  induction s with
  | nil => simp [distanceTo]
  | cons y r ih =>
    simp [distanceTo]
    have h : 0 ≤ (x-y)*(x-y) := by
      simpa [Int.pow_succ] using Int.sq_nonneg (x-y)
    omega

theorem pairNonneg (s : List Int) : 0 ≤ pairSq s := by
  induction s with
  | nil => simp [pairSq]
  | cons x r ih =>
    simp [pairSq]
    have h := distanceNonneg x r
    omega

theorem clearedVarianceNonneg (s : List Int) :
    s.sum * s.sum ≤ (s.length:Int) * sq s := by
  have h := pairNonneg s
  rw [← exactVariance] at h
  omega

/-- An eligible far pair loses at least one unit of scaled correlation;
unused capacity can only add to this deficit. -/
theorem farWeightCosts (near far cap K energy : Nat) (hc : near+far≤cap)
    (he : energy+far ≤ K*near+K*far) : energy+far ≤ K*cap := by
  rw [←Nat.mul_add] at he
  exact Nat.le_trans he (Nat.mul_le_mul_left K hc)

/-- The extremal close pairs exhaust the whole Fejer budget. -/
theorem plateauNormalization (h m : Nat) : h*(h*m)*m = (h*m)*(h*m) := by
  ac_rfl

end Bgs.NativeFejerCapacityRigidity
#print axioms Bgs.NativeFejerCapacityRigidity.distanceToFormula
#print axioms Bgs.NativeFejerCapacityRigidity.exactVariance
#print axioms Bgs.NativeFejerCapacityRigidity.distanceNonneg
#print axioms Bgs.NativeFejerCapacityRigidity.pairNonneg
#print axioms Bgs.NativeFejerCapacityRigidity.clearedVarianceNonneg
#print axioms Bgs.NativeFejerCapacityRigidity.farWeightCosts
#print axioms Bgs.NativeFejerCapacityRigidity.plateauNormalization
