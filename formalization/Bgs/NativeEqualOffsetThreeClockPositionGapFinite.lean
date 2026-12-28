import Std

/-! Exact finite arithmetic guards of the backward clock and position-mode
supplement. They do not formalize the analytic Fourier algebra or op norm gap. -/
namespace Bgs.NativeEqualOffsetThreeClockPositionGapFinite

/-- The inverse cat map has no nonconstant native zero-hop term. -/
theorem backwardZeroStripeFinite :
  ∀ a : Fin 3, ∀ b : Fin 19,
    3*((a.val : Int)-1)-4*((b.val : Int)-9)=0 →
      a.val=1 ∧ b.val=9 := by decide

/-- Exact backward Weyl recurrence and symplectic sign. -/
theorem backwardRecurrence :
  ((-4)+4 : Int)=0 ∧ (3+3 : Int)=6 ∧ ((-4)*3-3*4 : Int)= -24 := by decide

def cmul (a b : Int × Int) : Int × Int :=
  (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def cpow (a : Int × Int) (n : Nat) : Int × Int :=
  match n with
  | 0 => (1,0)
  | n+1 => cmul (cpow a n) a

/-- Divide the Gaussian integers by the appropriate power of 101. -/
theorem positionPhaseUnit : (99 : Int)^2+(-20 : Int)^2=101^2 := by decide
theorem seventhPower :
  cpow (99,-20) 7=(18712692999099,-105567879836140) := by decide
theorem seventhChord :
  (2 : Int)*18712692999099<101^7 := by decide

/-- Cleared arithmetic in the three-case pointwise lower bound. -/
theorem positionChordMargins :
  (198 : Nat)*100>102*101 ∧
  (100 : Nat)-21=79 ∧
  (100 : Nat)-7=93 ∧
  (79 : Nat)*93>100 := by decide

/-- One selector factor and one primitive Poincaré factor, squared. -/
theorem threeClockNormExponent : (1+1 : Nat)*2=4 := by decide

end Bgs.NativeEqualOffsetThreeClockPositionGapFinite
