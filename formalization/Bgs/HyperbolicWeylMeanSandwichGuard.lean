import Lean.Elab.Tactic.Omega
namespace Bgs.WeylMeanSandwich

/-- After stable/unstable endpoint cancellation the two positive-norm
coefficients retain a common half. Scaled integer guard for arbitrary
nonnegative terminal coordinates: the contracted remainder h is at most one quarter of low. -/
theorem signedEndpoint (high low h : Int) (hp : 0≤high) (_lp : 0≤low)
    (tail : 4*h ≤ low) : 2*(-high-low+2*h) ≤ -high-low := by omega

/-- Algebra behind the two-dimensional upper bracket: subtract the two
nonnegative one-coordinate correction terms, never multiply signed lowers. -/
theorem positiveProductError (a b da db : Nat) :
    (a+da)*(b+db) = a*b+da*(b+db)+a*db := by
  simp [Nat.add_mul, Nat.mul_add, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

def qR (x y : Int) : Int := 2*x*x-4*y*y
/-- m=3: D=196, an actual grid point x=(1/14,0) attains 1/sqrt D;
k=(R^3-I)x=(7,5) and the cleared quadratic forms have the correct sign. -/
theorem genuineMeshWitness :
    ((98:Nat)*14)%196=0 ∧ ((70:Nat)*14)%196=0 ∧
    qR 14 0 = (-196)*qR 7 5 ∧ (14:Nat)^2=196 := by decide
theorem signedLowerCounterexample :
    (-1:Int)*(-1)>0 ∧ (0:Int)*(0:Int)=0 := by decide
end Bgs.WeylMeanSandwich
#print axioms Bgs.WeylMeanSandwich.signedEndpoint
#print axioms Bgs.WeylMeanSandwich.positiveProductError
#print axioms Bgs.WeylMeanSandwich.genuineMeshWitness
#print axioms Bgs.WeylMeanSandwich.signedLowerCounterexample
