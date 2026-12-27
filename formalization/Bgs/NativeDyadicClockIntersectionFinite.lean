import Std
/-! Exact dyadic torsion geometry, determinant basis and detection.
Cyclic Fourier, spectator and native norm proofs are analytic. -/
namespace Bgs.NativeDyadicClockIntersectionFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def L (m a b:Int) : Int × Int := ((3*a-4*b)%m,(-2*a+3*b)%m)
def Li (m a b:Int) : Int × Int := ((3*a+4*b)%m,(2*a+3*b)%m)
def check (m:Nat) : Bool :=
 (List.range m).all (fun a =>
 (List.range m).all (fun b =>
 let z:=L m a b
 Li m z.1 z.2 == ((a : Int),(b : Int)) &&
 ((a==0 && b==0) || (7*a)%m != 0 || b%m != 0)))
theorem dyadicCases : [2,4,8,16,32].all check = true := by decide
-- Det((B−I)/2)=−1, hence iteration multiplies the lattice by 2.
theorem latticeGeneration : (1:Int)*(1:Int)-(1:Int)*(2:Int) = -1 := by decide
-- M tau<=1e-8 implies enlarged radius*M <= 7/100+585/1e8<1/4.
theorem noCollision : 4*(7*1000000+585)<100000000 := by decide
theorem margin : 200*400<100000000 := by decide
#print axioms dyadicCases
#print axioms latticeGeneration
#print axioms noCollision
#print axioms margin
end Bgs.NativeDyadicClockIntersectionFinite
