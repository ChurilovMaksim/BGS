import Lean

/-! Exact bounded rational kernels for the holonomy spectral overlap, Weyl
    charge graph, and bootstrap packet. No analytic transport estimate,
    spectral theorem, uniform rate, or native Half proof is formalized here. -/
namespace Bgs.HolonomySpectralFinite

theorem symplecticCocycle (ax ay bx b_y cx cy : Rat) :
    (ay*bx-ax*b_y)+((ay+b_y)*cx-(ax+bx)*cy) =
    (b_y*cx-bx*cy)+(ay*(bx+cx)-ax*(b_y+cy)) := by grind

theorem swapFourierPhase (ax ay bx b_y : Rat) :
    ((ay*bx-ax*b_y)+((-ay)*(-bx)-(-ax)*(-b_y)))/2 =
    ay*(ax+bx)-ax*(ay+b_y) := by grind

theorem centeredChargeReflection (r v k : Rat) :
    (r-(v+k))-(r-v) = -k := by grind

theorem magneticSquare (a b c d : Rat) :
    (a-c)^2+(b-d)^2 = a*a+b*b+c*c+d*d-2*(a*c+b*d) := by grind

theorem phaseImaginaryBound (a b w : Rat) (h : w*w=a*a+b*b) :
    (w-a)*(w+a)=b*b := by grind

theorem productPhaseDeviation (a b c d : Rat) :
    (a*c-b*d)^2+(a*d+b*c)^2=(a*a+b*b)*(c*c+d*d) := by grind

def boost (a : Rat) : Rat := a/2+75/10000

theorem sevenStepCharge :
    boost (boost (boost (boost (boost (boost (boost (501/1000))))))) =
      (1203/64000 : Rat) := by unfold boost; grind

theorem confinedCharge :
    (1203/64000 : Rat) < 2/100 := by grind

theorem conservativeRank :
    (92/100 : Rat)+2*(2/100)=96/100 := by grind

theorem optimizedRank :
    (76/100 : Rat)+2*(2/100)=80/100 := by grind

theorem optimizedSublinear : (80/100 : Rat) < 1 := by grind

theorem exactSpectralResonance (s u k1 k2 : Rat) :
    s*k1-u*k2 = s*k1+(-u)*k2 := by grind

theorem phaseArcBudget (a b : Rat) :
    (a-b) + b = a := by grind

theorem geometricOverlapScale (a b l : Rat) (h : l ≠ 0) :
    (l*a)*(b/l)=a*b := by grind

#print axioms symplecticCocycle
#print axioms swapFourierPhase
#print axioms centeredChargeReflection
#print axioms magneticSquare
#print axioms phaseImaginaryBound
#print axioms productPhaseDeviation
#print axioms sevenStepCharge
#print axioms confinedCharge
#print axioms conservativeRank
#print axioms optimizedRank
#print axioms optimizedSublinear
#print axioms exactSpectralResonance
#print axioms phaseArcBudget
#print axioms geometricOverlapScale
end Bgs.HolonomySpectralFinite
