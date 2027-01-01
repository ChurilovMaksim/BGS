import Std
import Std.Tactic

/-! Finite kernels of the bright/dark rank-critical signed excision.
This verifies tag and rooted multiplicities, not the analytic singular
value, trace-log Parseval inequality or the unproved BGS limit. -/
namespace Bgs.CriticalMovingBrightDark

inductive Tag where | miss | dark | bright deriving DecidableEq, Repr

def hit : Tag → Bool | .miss => false | _ => true

def hitCount : List Tag → Nat
  | [] => 0
  | a::l => (if hit a then 1 else 0)+hitCount l

def coloredCount (c : Tag) : List Tag → Nat
  | [] => 0
  | a::l => (if a=c then 1 else 0)+coloredCount c l

/-- The cyclic root count has both hit colors, not just the dark count. -/
theorem colorPartition (l : List Tag) :
  hitCount l = coloredCount .dark l+coloredCount .bright l := by
  induction l with
  | nil => rfl
  | cons a t ih => cases a <;> simp [hitCount,coloredCount,hit,ih] <;> omega

def rootDates (start : Nat) : List Tag → List Nat
  | [] => []
  | a::l => if hit a then start::rootDates (start+1) l else rootDates (start+1) l

/-- Root dates are counted even when cyclic label words have a proper period. -/
theorem distinctDateMultiplicity (n : Nat) (l : List Tag) :
  (rootDates n l).length = hitCount l := by
  induction l generalizing n with
  | nil => rfl
  | cons a t ih => cases a <;> simp [rootDates,hit,hitCount,ih] <;> omega

/-- Normalization of the unanchored exact cyclic weighting. -/
theorem divideByHitCount (a k : Rat) (h : k > 0) : k*(a/k)=a := by grind

/-- The inner miss on removing bright and dark is the old miss. -/
theorem unchangedMiss (one p r : Rat) : (one-r)-(p-r)=one-p := by grind

/-- One step captures the compression's missing bright coefficient. -/
theorem twoTagDeletion (q e r u v : Rat) :
  q + u*e+v*r - (q+u*e) = v*r := by grind

def typedWeight (l : List Tag) (a b : Rat) : Rat := match l with
  | [] => 1
  | .miss::t => typedWeight t a b
  | .dark::t => a*typedWeight t a b
  | .bright::t => b*typedWeight t a b

/-- Setting the bright tag to zero annihilates every nonzero bright count. -/
theorem brightZero (l : List Tag) (a : Rat) (h : coloredCount .bright l>0) :
    typedWeight l a 0=0 := by
  induction l with
  | nil => simp [coloredCount] at h
  | cons x t ih =>
    cases x
    · simp [coloredCount] at h
      simpa [typedWeight] using ih h
    · simp [coloredCount] at h
      simp [typedWeight,ih h]
    · simp [typedWeight]

/-- Finite algebra of the product-tilt exponent and high-dark deletion. -/
theorem darkBudget (m t k : Nat) (h : m≤t*k) : m-t*k=0 := by omega

theorem colorRootFactor (a b c : Rat) : (a+b)*c = a*c+b*c := by grind

#print axioms colorPartition
#print axioms distinctDateMultiplicity
#print axioms divideByHitCount
#print axioms brightZero
end Bgs.CriticalMovingBrightDark
