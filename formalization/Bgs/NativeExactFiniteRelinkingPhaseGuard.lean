import Std

/-- Cleared primitive for the exact nonlinear rational chart ρ(u,s)=1+u*s. -/
def seamChartPrimitive4 (u s : Int) : Int := 4*u*s+u*u*s*s

theorem twoDirectedSeamsCancelSourceEndpoints (a b p q v w : Int) :
    (seamChartPrimitive4 v p - seamChartPrimitive4 a p -
      seamChartPrimitive4 v q + seamChartPrimitive4 b q) +
    (seamChartPrimitive4 w q - seamChartPrimitive4 b q -
      seamChartPrimitive4 w p + seamChartPrimitive4 a p)
    = (seamChartPrimitive4 v p - seamChartPrimitive4 w p) +
      (seamChartPrimitive4 w q - seamChartPrimitive4 v q) := by
  omega

theorem isolatedTwoPortForwardSign (u s : Int) :
    (seamChartPrimitive4 u 0 - seamChartPrimitive4 0 0) +
    (seamChartPrimitive4 0 s - seamChartPrimitive4 u s)
    = -seamChartPrimitive4 u s := by
  simp [seamChartPrimitive4]

theorem threeRowTelescopingConstants (a b c d k l : Int) :
    (a-b)+(b-c+k)+(c-d+l)=a-d+(k+l) := by omega
