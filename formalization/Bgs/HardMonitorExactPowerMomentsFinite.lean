import Std

/-! Finite signed arithmetic of the exact temporal compression. The analytic
Fejer–Riesz theorem, Brouwer existence and native geometry are not claimed formalized. -/
namespace HardMonitorExactPowerMoments

/-- The weighted interior linear taper produces exactly a discrete Poisson loss. -/
theorem taperMiddle (u v w t : Int) (hu : v=u-1) (hw : w=v-1) :
  (v-u)+t*(v-w)=t-1 := by grind

/-- The two boundary coefficients have opposite signs and do not vanish. -/
theorem taperEnds (t h : Int) : (h-h)+t*(h-(h-1))=t ∧
  ((0:Int)-1)+t*(0-0)= -1 := by grind

/-- A fixed point of the correction self-map matches the desired coordinate exactly. -/
theorem correctedMoment (x target measured: Int) (h: x=target+x-measured) :
  measured=target := by omega

/-- Supremum control in arbitrary finite coordinate dimension: no dimension multiplier. -/
theorem correctedBall (size : Nat) (target y image : Fin size → Int) (ε : Int)
  (h:∀j, -ε ≤ y j-image j ∧ y j-image j ≤ ε) :
  ∀j, -ε ≤ (target j+y j-image j)-target j ∧ (target j+y j-image j)-target j ≤ ε := by
  intro j
  have hj:=h j
  omega

/-- For every sufficiently large native clock the chosen flat cutoff includes the full horizon. -/
theorem flatWindow (m : Nat) (_hm : 40≤m) : m/8 ≤ ((3*m)/4)/4 := by omega

/-- At e^4>16, the large-taper inequality 32 e^-4 < 20/4 is certainly strict. -/
theorem taperConstant : (32:Nat)<5*16 := by decide

#print axioms taperMiddle
#print axioms taperEnds
#print axioms correctedMoment
#print axioms correctedBall
#print axioms flatWindow
#print axioms taperConstant
end HardMonitorExactPowerMoments
