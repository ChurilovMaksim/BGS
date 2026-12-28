import Std
namespace Bgs.EnhancedGaugeOutliers
set_option maxHeartbeats 0
set_option maxRecDepth 30000

/-- Position increments with the true signed physical coefficient times four. -/
def increments : List (Int × Int) :=
  [(-8,-1),(-7,2),(-6,-1),(-1,-2),(0,4),(1,-2),(6,-1),(7,2),(8,-1)]

/-- Exactly 4^j times the ordinary signed jet for a fixed momentum direction.
    The input is (k,l); v is the required final position frequency. -/
def jet (k l b : Int) : Nat → Int → Int
  | 0, v => if v = k then 1 else 0
  | j+1, v => (increments.map (fun ar =>
    let u := v-ar.1
    ar.2*((l+(j:Int)*b)*ar.1-u*b)*jet k l b j u)).sum

theorem isolatedEndpoint : jet (-3) (-4) 1 4 (-35) = 35^4 := by decide
theorem noReflectedEndpoint : jet (-3) (-4) 1 4 35 = 0 := by decide
theorem trueSignedCoefficients :
    jet (-1) 0 (-1) 4 (-3) = 1960 ∧ jet (-3) (-4) 1 4 (-5) = 1225000 ∧
    jet (-1) 0 1 4 3 = -378 ∧ jet (-3) (-4) 1 4 (-7) = -907578 := by decide

/-- The characteristic polynomial of the explicit four-dimensional block,
    with denominators cleared by a positive factor. -/
def pol (x : Int) : Int :=
  (((16777216000000*x+216619024384000)*x-26148235491639756610666496)*x
    -156011913619743362225318400)*x+8614732714212883421354421550312484375

theorem fourSeparatedSignChanges :
  pol (-1041900)*pol (-1041890)<0 ∧ pol (-687770)*pol (-687760)<0 ∧
  pol 687755*pol 687765<0 ∧ pol 1041885*pol 1041895<0 := by decide

end Bgs.EnhancedGaugeOutliers
