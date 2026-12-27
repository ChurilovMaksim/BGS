import Std
/-! Narrow exponent, independent-clock, monitor-telescope and rank-count guards.
No formal matrix Gaussian law, semiclassical packet bound, or full native theorem. -/
namespace NativeLogarithmicNonpairPacketFilter
set_option maxHeartbeats 0
set_option maxRecDepth 20000

theorem derivativePowerMargins :
  (10+8 : Nat) < 50 ∧ (10+8 : Nat) < 200 ∧ (10+1 : Nat)<50 ∧ (10+1 : Nat)<100 := by decide

theorem returnExponentMargin (a : Nat) (ha : 0<a) : a<4*a := by omega

theorem noncommonDateWitness (a b c d j k : Int)
    (h : ¬ (a=b ∧ b=c ∧ c=d)) :
    j+a-k≠0 ∨ j+b-k≠0 ∨ j+c-k≠0 ∨ j+d-k≠0 := by omega

theorem wordDateCorridor (H d j : Nat) (hd : d≤2*H) (hj : j<H) : d+j≤4*H+4 := by omega

theorem scalarCauchyTwoIdentity (a b : Int) :
  2*(a*a+b*b)-(a+b)*(a+b) = (a-b)*(a-b) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  omega

theorem telescopeScalar (err : Nat → Nat) (e m : Nat)
    (h0 : err 0=0) (hstep : ∀ i, i<m → err (i+1)≤err i+e) : err m≤m*e := by
  have h : ∀ i, i≤m → err i≤i*e := by
    intro i
    induction i with
    | zero => intro _; simp [h0]
    | succ i ih =>
      intro hi
      have hilt : i<m := by omega
      have hprev : i≤m := by omega
      have h1 := ih hprev
      have h2 := hstep i hilt
      rw [Nat.succ_mul]
      omega
  exact h m (Nat.le_refl m)

theorem positiveProjectorDimension (d h r mass : Nat)
    (hMass : d≤2*mass) (hCap : mass≤r*h) : d≤2*(r*h) := by omega

theorem unionWindingExponent (a p : Nat) (ha : 8*a<p) : 4*a<p := by omega

theorem combinedFormExponent (a p k eta : Nat)
    (h1 : 4*(2*a)<p) (h2 : 4*(2*a)<k)
    (h3 : 4*eta<p) (h4 : 4*eta<k) : eta+2*a<p ∧ eta+2*a<k := by omega

#print axioms derivativePowerMargins
#print axioms returnExponentMargin
#print axioms noncommonDateWitness
#print axioms wordDateCorridor
#print axioms scalarCauchyTwoIdentity
#print axioms telescopeScalar
#print axioms positiveProjectorDimension
#print axioms unionWindingExponent
#print axioms combinedFormExponent
end NativeLogarithmicNonpairPacketFilter
