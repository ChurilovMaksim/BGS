import Std
/-! Exact finite tag/void derivative and count Bonferroni. No formalization
of Sine mixture identification, strict Jensen, or asymptotic pair UI. -/
namespace Bgs.NativeWardContactPin

def longCount (r : Nat) (s : List Nat) : Nat :=
  match s with
  | [] => 0
  | g :: gs => (if r < g then 1 else 0) + longCount r gs

def voidMass (r : Nat) (s : List Nat) : Nat :=
  match s with
  | [] => 0
  | g :: gs => (g-r) + voidMass r gs

theorem singleGapSlope (g r : Nat) :
    g-r = (g-(r+1)) + (if r<g then 1 else 0) := by
  by_cases h : r<g <;> simp [h] <;> omega

/-- Exact right finite difference for integer gap lengths and thresholds,
including ties. -/
theorem finiteVoidSlope (r : Nat) (s : List Nat) :
    voidMass r s = voidMass (r+1) s + longCount r s := by
  induction s with
  | nil => simp [voidMass,longCount]
  | cons g gs ih =>
    have h := singleGapSlope g r
    simp [voidMass,longCount,ih]
    by_cases hlt : r<g <;> simp [hlt] at * <;> omega

def positive (n : Nat) := if n=0 then 0 else 1

/-- n - choose(n,2) <= 1_{n>0}, cleared without truncated arithmetic. -/
theorem lowerBonferroni (n : Nat) :
    2*n ≤ 2*positive n + n*(n-1) := by
  cases n with
  | zero => simp [positive]
  | succ n =>
    cases n with
    | zero => decide
    | succ k =>
      have h : 2 ≤ k+2 := by omega
      have hh := Nat.mul_le_mul_right (k+1) h
      simp [positive]
      have hn : (k+1+1)*(k+1)=(k+2)*(k+1) := by rfl
      omega

theorem upperBonferroni (n : Nat) : positive n ≤ n := by
  cases n <;> simp [positive]

def short (r g : Nat) := if g≤r then 1 else 0

/-- Removing a label merges precisely two oriented gaps. -/
theorem oneDeletionTagLoss (r g h : Nat) :
    short r g + short r h ≤ short r (g+h)+2 ∧
    short r (g+h) ≤ short r g + short r h+1 := by
  unfold short
  split <;> split <;> split <;> omega

end Bgs.NativeWardContactPin
#print axioms Bgs.NativeWardContactPin.singleGapSlope
#print axioms Bgs.NativeWardContactPin.finiteVoidSlope
#print axioms Bgs.NativeWardContactPin.lowerBonferroni
#print axioms Bgs.NativeWardContactPin.upperBonferroni
#print axioms Bgs.NativeWardContactPin.oneDeletionTagLoss
