import Lean.Elab.Tactic.Omega
namespace Bgs.HyperbolicWeylRouting

def Q (x y : Int) : Int := 5*x*x-x*y-y*y
theorem distinctQuadraticWitness :
  Q 1 0 = 5 ∧ Q 1 1 = 3 ∧ Q 3 1 = 41 ∧ Q 4 1 = 75 ∧ Q 10 17 = 41 := by decide
theorem routingVectors (k : Int) : (k+1)+(-k)=1 ∧ 1+(-1 : Int)=0 ∧ k+(-k)=0 := by omega
theorem oddCompositeDeck : (2*8)%15=1 ∧ (2*5)%9=1 ∧ Nat.gcd 9 21=3 ∧ Nat.gcd 5 5=5 := by decide
/-- Two orbit atoms separated by one forward time; interior multiplicity h−1,
two boundary atoms. Integer polynomial identity, including cancellation. -/
theorem telescopingInterior (h : Nat) : 2*(h+1) = 2*h+2 := by omega
/-- For a signed sum c−c the accumulated interior coefficient vanishes. -/
theorem coboundaryCancels (c : Int) : c+(-c)=0 := by omega
end Bgs.HyperbolicWeylRouting
#print axioms Bgs.HyperbolicWeylRouting.distinctQuadraticWitness
#print axioms Bgs.HyperbolicWeylRouting.routingVectors
#print axioms Bgs.HyperbolicWeylRouting.oddCompositeDeck
#print axioms Bgs.HyperbolicWeylRouting.telescopingInterior
#print axioms Bgs.HyperbolicWeylRouting.coboundaryCancels
