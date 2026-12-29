import Std
/-! Elementary induction-tail and exact crossed-pair normalizations only. -/
namespace Bgs.NativePhaseSecondToAllOrdersFinite

theorem literalVarianceMargin : (160000:Nat)^3*100000 < 10^80 := by decide

theorem scalarTogether (m a n b : Int) :
  (m+a)*(n+b)=m*n+a*n+m*b+a*b := by grind

theorem crossingScale (N l : Nat) :
    (N^l)*(N^l)=N^(l+l) := by simp [Nat.pow_add]

theorem fixedMoment (a b : Nat) : max (a+1) (b+1)=max a b+1 := by omega

theorem sumOfLegs (p q r : Nat) (a : p≤r) (b : q≤r) :
    p+q≤2*r := by omega

theorem coincidencePreservesBalance (p q : Nat) : p+1=q+1 ↔ p=q := by omega

theorem nonnegativePowers (x : Rat) (h : 0≤x) (n : Nat) : 0≤x^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    exact Rat.mul_nonneg ih h

theorem geometricTail (x : Rat) (h0 : 0≤x) (h1 : x≤1) (t : Nat) :
    x^(3+t)≤x^3 := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h := Rat.mul_le_mul_of_nonneg_left h1 (nonnegativePowers x h0 (3+t))
    simp at h
    rw [show 3+(t+1)=(3+t)+1 by omega, pow_succ]
    exact Rat.le_trans h ih

end Bgs.NativePhaseSecondToAllOrdersFinite
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.literalVarianceMargin
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.scalarTogether
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.crossingScale
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.fixedMoment
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.sumOfLegs
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.coincidencePreservesBalance
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.nonnegativePowers
#print axioms Bgs.NativePhaseSecondToAllOrdersFinite.geometricTail
