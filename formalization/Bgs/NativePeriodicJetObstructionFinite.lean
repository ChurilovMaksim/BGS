import Lean

/-! Native half-grid fixed-point bracket controls; primitive periodic sums
and the two-point obstruction to even a scalar-corrected coboundary. These
finite facts do not formalize smooth Livšic, propagation or universality. -/
namespace Bgs.NativePeriodicJetObstructionFinite

def bracket (a b c d : Rat) : Rat := a*d-b*c

theorem lowerShearCatSecondColumn (s : Rat) :
  ((3:Rat)*0+4*1,(2:Rat)*0+3*1)=(4,3) ∧ (s*0+1:Rat)=1 := by constructor <;> grind

theorem nativeFixedBracket (a d : Rat) :
  -bracket a 0 (a*(3+4*d)) (a*4) = -4*a^2 := by simp [bracket]; grind

theorem halfGridValuePlus (d : Rat) : -bracket 1 0 (3+4*d) 4 = -4 := by simp [bracket]; grind

theorem halfGridValueMinus (d : Rat) : -bracket (-1) 0 (-(3+4*d)) (-4) = -4 := by simp [bracket]; grind

theorem halfGridValueZero : -bracket 0 0 0 0 = 0 := by simp [bracket]; grind

theorem twoFixedNoScalar (a b t : Rat) : ¬(a-a+t = -4 ∧ b-b+t = 0) := by grind

def loopSum (h : Nat→Rat) : Nat→Rat
 | 0 => 0
 | n+1 => loopSum h n + h n

theorem loopCohomologySum (f : Nat→Rat) (n : Nat) :
  loopSum (fun i => f i - f (i+1)) n = f 0 - f n := by
  induction n with
  | zero => simp [loopSum]; grind
  | succ n ih => simp only [loopSum,ih]; grind

theorem periodicNecessary (f : Nat→Rat) (n : Nat) (hc:f 0=f n) :
  loopSum (fun i=> f i-f (i+1)) n = 0 := by rw [loopCohomologySum,hc]; grind

#print axioms lowerShearCatSecondColumn
#print axioms nativeFixedBracket
#print axioms halfGridValuePlus
#print axioms halfGridValueMinus
#print axioms halfGridValueZero
#print axioms twoFixedNoScalar
#print axioms loopCohomologySum
#print axioms periodicNecessary
end Bgs.NativePeriodicJetObstructionFinite
