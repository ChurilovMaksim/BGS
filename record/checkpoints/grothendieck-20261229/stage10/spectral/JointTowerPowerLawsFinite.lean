import Std
/-! Genuine finite arithmetic for common winding boxes, distinct degrees and power maps.
Does not formalize compact Lie subdirect structure, the Rains theorem, or the limiting laws. -/
namespace Bgs.JointTowerPowerLawsFinite

theorem towerLevelSquareRatio (n : Nat) : (41*n)^2=1681*n^2 := by grind

theorem geometricTowerSumStep (s n : Nat) (h : 1680*s≤1681*n^2) :
    1680*(s+(41*n)^2)≤1681*(41*n)^2 := by
  have a : (41*n)^2=1681*n^2 := towerLevelSquareRatio n
  rw [a]
  omega

theorem commonBoxFraction (l b : Nat) (h : l≤2*b) : l^2≤4*b^2 := by
  have z:=Nat.mul_le_mul h h
  have d : 2*b*(2*b)=4*b^2 := by grind
  have e : l*l=l^2 := by grind
  omega

theorem structuralDegreesDiffer (a b : Nat) (h : a<b) :
    a*a<b*b := by
  have z : a+1≤b := h
  have q:=Nat.mul_le_mul z z
  have d : (a+1)*(a+1)=a*a+(2*a+1) := by grind
  omega

theorem separateOriginsSubtract (u v a b : Int) :
    (u+a)-(v+b)=(u-v)+(a-b) := by omega

theorem sharedOriginDoesNotDetermineOffsets (a b : Int) (h : a≠b) :
    ¬(∃ c : Int, a=c ∧ b=c) := by omega

theorem inheritedSpectralError (p x y a : Int) :
    p*x-(p*y+p*a)=p*(x-y-a) := by grind

theorem exactCyclicBlockCount (q r p : Nat) (h : r≤p) :
    r*(q+1)+(p-r)*q=p*q+r := by
  have u : p-r+r=p := by omega
  have w : (p-r+r)*q=(p-r)*q+r*q := by grind
  rw [u] at w
  have e : r*(q+1)=r*q+r := by grind
  omega

theorem firstBonferroniPair (a b : Int) :
    (1-a)*(1-b)=1-(a+b)+a*b := by grind

theorem smallIndependentTwoShoreCorrection (u v h : Nat) (hu : u≤h) (hv : v≤h) :
    u^2+v^2≤h*(u+v) := by
  have p:=Nat.mul_le_mul_right u hu
  have q:=Nat.mul_le_mul_right v hv
  have d : h*(u+v)=h*u+h*v := by grind
  have a : u^2=u*u := by grind
  have b : v^2=v*v := by grind
  omega

theorem disjointLabelsMultiplicity (a b : Nat) :
    a*(a-1)+b*(b-1)+2*a*b=(a+b)*(a+b-1) := by
  cases a <;> cases b <;> simp <;> grind

theorem integerPeriodCocycleTwo (a b c d : Int) :
  (a+1)*(a-1)+b*c = a*a+b*c-1 ∧ a*b+b*d=(a+1)*b+b*(d-1) := by grind

end Bgs.JointTowerPowerLawsFinite
