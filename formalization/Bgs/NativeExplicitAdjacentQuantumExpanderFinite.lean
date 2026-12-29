import Std
/-! Exact finite character/phase, projection and positive-density identities.
No claim of formalization of microlocal limits or a uniform quantum gap. -/
namespace Bgs.NativeExplicitAdjacentQuantumExpanderFinite

def vertical (k : Int) : Prop :=
  k = -8 ∨ k = -7 ∨ k = -6 ∨ k = -1 ∨ k = 0 ∨ k = 1 ∨ k = 6 ∨ k = 7 ∨ k = 8

theorem nineSingletons (k t : Int) (hk : vertical k)
    (ht : t=0 ∨ t=6 ∨ t=7) (hc : k%9=t%9) : k=t := by
  unfold vertical at hk; omega

theorem nineWrongSingleton : (1:Int)%9=(-8:Int)%9 ∧ (1:Int)≠ -8 := by decide

theorem primitiveProbeDifference : (7:Int)-6=1 ∧ (1:Int)-0=1 := by decide

theorem primitivePullback (p q : Int) :
    (4:Int)*(3*p-2*q)+3*(-4*p+3*q) = q := by grind

theorem observableMultiplier (j k : Int) : 4*(-k)+3*j=3*j-4*k := by grind

theorem affineCancellation (c c' a m n : Int) :
  a*n+(c'*m-c*m)-a*n-(c'*m-c*m)=0 := by grind

theorem probeTelescope (p q : Int) :
    (p+7*q)-(p+6*q)=q ∧ (p+q)-p=q := by grind

theorem slotEstimate (l0 l1 p0 p1 p2 : Rat)
    (h0 : p0 ≤ l0) (h1 : p1 ≤ 2*l0) (h2 : p2 ≤ 2*l1) (hl1 : 0 ≤ l1) :
    p0+p1+p2 ≤ 3*(l0+l1) := by grind

theorem rootDistance (g : Rat) (h0 : 0≤g) (h1 : g≤1) :
    2*(1-g)≤2*(1-g*g) := by
  have hh := Rat.mul_le_mul_of_nonneg_right h1 h0
  simp at hh
  grind

/-- Distinct profiles of two phases can cancel exactly after an order-two
shift, even though the feature map separates individual points. -/
theorem twoShoreGuard (v w : Int) : v+(-v)=w+(-w) := by grind

end Bgs.NativeExplicitAdjacentQuantumExpanderFinite
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.nineSingletons
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.nineWrongSingleton
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.primitiveProbeDifference
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.primitivePullback
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.observableMultiplier
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.affineCancellation
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.probeTelescope
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.slotEstimate
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.rootDistance
#print axioms Bgs.NativeExplicitAdjacentQuantumExpanderFinite.twoShoreGuard
