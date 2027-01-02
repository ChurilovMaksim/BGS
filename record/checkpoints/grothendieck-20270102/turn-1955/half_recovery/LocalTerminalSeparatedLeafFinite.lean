import Std
-- Exact gauge rectangle difference on two stable and two unstable labels.
theorem gaugeRectangle (g11 g12 g21 g22 : Int) :
  g11 + g22 - g12 - g21 = - (g12-g11-g22+g21) := by grind
-- Exact separated rank-one crossed kernel (phase-free scalar algebra).
theorem rankOneCross (a b c d : Int) : (a*c)*(b*d)=(a*d)*(b*c) := by grind
-- The stable and unstable endpoint phase contributions cancel separately.
theorem crossedPhase (u1 u2 v1 v2 g11 g12 g21 g22 : Int) :
  (u1+v2+g11)+(u2+v1+g22)-((u1+v1+g12)+(u2+v2+g21)) = g11+g22-g12-g21 := by grind
-- Positivity-free cross-multiplied square density equality.
theorem densityCross (r11 r22 r12 r21 : Int) :
  (r11*r22)*(r12*r21)=(r12*r21)*(r11*r22) := by grind
#print axioms gaugeRectangle
#print axioms rankOneCross
#print axioms crossedPhase
#print axioms densityCross
