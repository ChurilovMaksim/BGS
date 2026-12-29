import Std
/-! Native frequency schedules, global symmetric-square stability kernel and
explicit literal strip margins, not formal semiclassical comparison. -/
namespace Bgs.NativePoissonSymmetricSquareFinite
def det (a b c d : Int) := a*d-b*c

theorem positivePath (a b c d : Int) :
    det a b (a+c) (b+d)=det a b c d ∧
    det (-c) (-d) (2*a+c) (2*b+d)=2*det a b c d := by
  unfold det; grind

theorem negativePath (a b c d : Int) :
    det a b (-c) (-d)= -det a b c d := by unfold det; grind

theorem bases : det 1 0 1 1=1 ∧ det 1 6 1 7=1 := by decide

/-- Symmetric rank-one cone polarization, two-coordinate real kernel. -/
theorem symmetricCone (x y u v : Int) :
  2*((x^2-u^2)^2+(y^2-v^2)^2+2*(x*y-u*v)^2)=
   ((x+u)^2+(y+v)^2)*((x-u)^2+(y-v)^2)+((x+u)*(x-u)+(y+v)*(y-v))^2 := by grind

theorem mixedMoments (x u y v : Int) :
   (x+u)*(y+v)+(x-u)*(y-v)=2*(x*y+u*v) := by grind

theorem unbalancedTwo (x y z : Int) :
   2*x*y=(x+y-z)*(x+y+z)-(x^2+y^2-z^2) := by grind

theorem stripMargins :
  (800:Nat)*4000*16000 < 3*2*10^10 ∧
  800*(2*4000*10^12+10^8*16000^2)<6*10^19 := by decide

theorem accumulatedMargin :
  2*10^10*(2*10^10*(2*10^10*(10^16:Nat)+10^22)+10^22)+10^22 < 10^47 := by decide

end Bgs.NativePoissonSymmetricSquareFinite
#print axioms Bgs.NativePoissonSymmetricSquareFinite.positivePath
#print axioms Bgs.NativePoissonSymmetricSquareFinite.negativePath
#print axioms Bgs.NativePoissonSymmetricSquareFinite.bases
#print axioms Bgs.NativePoissonSymmetricSquareFinite.symmetricCone
#print axioms Bgs.NativePoissonSymmetricSquareFinite.mixedMoments
#print axioms Bgs.NativePoissonSymmetricSquareFinite.unbalancedTwo
#print axioms Bgs.NativePoissonSymmetricSquareFinite.stripMargins
#print axioms Bgs.NativePoissonSymmetricSquareFinite.accumulatedMargin
