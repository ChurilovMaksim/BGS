import Lean

/-! Finite signed Weyl cocycle, checkerboard winding lattice, midpoint
parity, and the telescoping of a factorial product. These are exact finite
kernels only, not a proof of native Egorov, the analytic rate, or Sine₂. -/
namespace Bgs.NativeWindingGaugeFinite

def sig (a b c d : Int) : Int := c*b-a*d

def nu (a b : Int) : Int := b*b-2*a*a

theorem trueWindingPhase (a b : Int) :
  sig a b (3*a+2*b) (4*a+3*b) = 2*nu a b := by
  simp [sig,nu]; grind

theorem twistedComposition (a b c d x y : Int) :
  sig a b (-c) (-d) + sig (a-c) (b-d) x y =
  sig (-c) (-d) x y + sig a b (x-c) (y-d) := by
  simp [sig]; grind

theorem stripLeftCharacter (a b c d : Int) :
  sig (c-a) (d-b) a b = -sig a b c d := by
  simp [sig]; grind

theorem windingInverse (x y : Int) :
  let a:=x-y; let b:=y-2*x
  (a-(3*a+2*b),b-(4*a+3*b)) = (2*x,2*y) := by
  simp; constructor <;> grind

theorem midpointCharacterVanishes (c d : Int) : c*d+d*(-c)=0 := by grind

theorem explicitOneSpacing : nu 0 1=1 ∧ sig 0 1 2 3=2 := by decide

/-- Leibniz telescoping for pairwise-factor differences, valid for distinct
   or repeated labels; the positive envelopes are used in the paper. -/
def productOf (f : Nat→Rat) : Nat→Rat
  | 0 => 1
  | n+1 => productOf f n * f n

def telescope (f g : Nat→Rat) : Nat→Rat
  | 0 => 0
  | n+1 => telescope f g n * f n + productOf g n*(f n-g n)

theorem factorialTelescoping (f g : Nat→Rat) (n : Nat) :
  productOf f n-productOf g n = telescope f g n := by
  induction n with
  | zero => simp [productOf,telescope]; grind
  | succ n ih => simp only [productOf,telescope]; rw [←ih]; grind

/-- At symmetric midpoint, an odd Taylor difference carries no even powers. -/
theorem evenMidpointCancellation (x : Rat) (m : Nat) : (-x)^(2*m)=x^(2*m) := by
  induction m with
  | zero => simp
  | succ m ih => rw [Nat.mul_succ]; change (-x)^((2*m+1)+1) = x^((2*m+1)+1); simp only [Rat.pow_succ, ih]; grind

#print axioms trueWindingPhase
#print axioms twistedComposition
#print axioms stripLeftCharacter
#print axioms windingInverse
#print axioms midpointCharacterVanishes
#print axioms explicitOneSpacing
#print axioms factorialTelescoping
#print axioms evenMidpointCancellation
end Bgs.NativeWindingGaugeFinite
