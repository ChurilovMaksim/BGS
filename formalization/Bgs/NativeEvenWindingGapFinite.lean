import Std
/-! Exact even winding and half-torsion finite arithmetic. The analytic
localization and phase-uniform norm estimates are separate. -/
namespace Bgs.NativeEvenWindingGapFinite
def B (a b : Int) : Int × Int := (3*a+2*b,4*a+3*b)
def L (a b : Int) : Int × Int := (3*a-4*b,-2*a+3*b)
def diff (a b : Int) : Int × Int := ((B a b).1-a,(B a b).2-b)
theorem twoAxes : diff (-1) 2 = (2,0) ∧ diff 1 (-1)=(0,2) := by decide
theorem detHalf : (1:Int)*1-1*2 = -1 := by decide
theorem torsionFixed :
 ([0,1]:List Int).all (fun a =>
 ([0,1]:List Int).all (fun b =>
   ((L a b).1-a)%2==0 && ((L a b).2-b)%2==0)) = true := by decide
theorem torsionInformative :
 ([0,1]:List Int).all (fun a =>
 ([0,1]:List Int).all (fun b =>
    (a==0 && b==0) || (7*a)%2==1 || b%2==1)) = true := by decide
theorem halfGridMargin : (7:Nat)*1+1 < 500 := by decide
theorem firstExitLiftMargin : (8:Nat)<20 := by decide
#print axioms twoAxes
#print axioms detHalf
#print axioms torsionFixed
#print axioms torsionInformative
#print axioms halfGridMargin
#print axioms firstExitLiftMargin
end Bgs.NativeEvenWindingGapFinite
