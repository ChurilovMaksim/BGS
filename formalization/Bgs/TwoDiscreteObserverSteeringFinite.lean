import Std
/-! Exact modular isolation, three-direction identities, and rational remainder
margins. This is not a formalization of ODE word synthesis, DDZ ergodicity,
microlocal covariance or the infinite-dimensional spectral theorem. -/
namespace Bgs.TwoDiscreteObserverSteeringFinite

theorem gridBasis : (-3:Int)*0 - (-1)*4 = 4 := by decide

/-- All sufficiently large moduli, not an enumerated alphabet cutoff. -/
theorem separatedLarge (K b l : Int) (hk : 11 ≤ K)
    (hb : -8 ≤ b ∧ b ≤ 8) (hl : -1 ≤ l ∧ l ≤ 1) (hm : b % K = l % K) :
    b = l := by
  obtain ⟨t, ht⟩ := Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp hm)
  by_cases z : t = 0
  · subst t
    omega
  by_cases neg : t < 0
  · have h := Int.mul_le_mul_of_nonneg_left (show t ≤ -1 by omega) (show 0 ≤ K by omega)
    simp at h
    omega
  · have h := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega) (show 0 ≤ K by omega)
    simp at h
    omega

def InRow (b : Int) : Prop :=
  b = -8 ∨ b = -7 ∨ b = -6 ∨ b = -1 ∨ b = 0 ∨ b = 1 ∨ b = 6 ∨ b = 7 ∨ b = 8

theorem separatedNine (b l : Int) (hb : InRow b) (hl : l=0 ∨ l=7 ∨ l= -7)
    (hm : b%9=l%9) : b=l := by unfold InRow at hb; omega

theorem exceptionalModes : (7:Int)%7=0 ∧ (-7:Int)%7=0 ∧ (6:Int)%5=1 ∧
    (-8:Int)%3=1 ∧ (7:Int)%3=1 := by decide

theorem selectedDotProducts :
    (-3+4*(-1):Int)= -7 ∧ (-3+4*1:Int)=1 ∧
    (-3+4*7:Int)%9=7 ∧ (-3+4*(-7):Int)%9=5 := by decide

/-- Four times the sum of the three squared projections of (x,sqrt(3)y). -/
theorem secondAngleIdentity (x y : Int) :
    4*x^2+(x+3*y)^2+(x-3*y)^2 = 6*(x^2+3*y^2) := by grind

/-- Sixteen times the sum of perpendicular projection-square products. -/
theorem fourthAngleIdentity (x y : Int) :
    48*x^2*y^2+3*(x+3*y)^2*(y-x)^2+3*(x-3*y)^2*(y+x)^2
    = 6*(x^2+3*y^2)^2 := by grind

theorem conjugatedRelatorFirstJet (a b c d e f g h : Int) :
    (a-b+c-d)+(e-f)+(g-h)-(e-f)-(g-h) = a-b+c-d := by omega

theorem compressionAndCompiledRemainder :
    400 < (134:Nat)*3 ∧ 8*134=1072 ∧
    10^9*1072^2 < 2*(10:Nat)^15 ∧ 19*8*10^4 < 2*(10:Nat)^6 := by decide

/-- 2e6 * tau < 1e15*(1/(2e32))^2 literally at tau=1e-80. -/
theorem floorMargin : 8*(10:Nat)^6*10^64 < 10^15*10^80 := by decide

/-- 16 * .003 * 3e-17 * (1 + 80000*.003) < 1e-12. -/
theorem accumulatedMargin : 16*3*3*241*10^12 < 1000*(10:Nat)^17 := by decide

/-- 1/(16*100^2) - 3/100^4 - 3/10^9 > 1/10^6. -/
theorem driftMargin : 10^9*100^2 >
    48*(10:Nat)^9 + 3*16*100^4 + 1000*16*100^4 := by decide

/-- Discrete stopped-process drift: the sum of good-step gains dominates the
    target if its reserve covers the discarded-tail cost. -/
theorem returnReserve (total gain discarded reserve : Int)
    (h : gain+reserve ≤ total) (q : discarded ≤ reserve) :
    gain ≤ total-discarded := by omega

end Bgs.TwoDiscreteObserverSteeringFinite
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.gridBasis
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.separatedLarge
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.separatedNine
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.exceptionalModes
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.selectedDotProducts
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.secondAngleIdentity
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.fourthAngleIdentity
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.conjugatedRelatorFirstJet
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.compressionAndCompiledRemainder
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.floorMargin
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.accumulatedMargin
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.driftMargin
#print axioms Bgs.TwoDiscreteObserverSteeringFinite.returnReserve
