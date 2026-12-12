import Std
namespace Bgs.NativePositionEntropy
theorem bStep (a b : Int) (prev : a ≤ b) (nonneg : 0 ≤ a) :
    b ≤ 6*b-a ∧ 5*b ≤ 6*b-a := by omega
theorem rowGrowth (a b c d : Int) :
    let _A := 3*a-4*c;
    let B := 3*b-4*d;
    let _C := -2*a+3*c;
    let D := -2*b+3*d;
    3*B-4*D = 6*B-b := by
  dsimp
  omega
theorem stratumArithmetic (v c : Nat) :
    (1+v+c)+2*(2*v+c)+4*v = 1+9*v+3*c := by omega
#print axioms bStep
#print axioms rowGrowth
#print axioms stratumArithmetic
end Bgs.NativePositionEntropy
