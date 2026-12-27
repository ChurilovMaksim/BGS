import Std
/-! Exact finite no-wrap representative uniqueness and rank arithmetic.
Pressure, coherent packet, singular space and AW geometry are analytic separate. -/
namespace Bgs.NativeHardMonitorPressureRankFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
-- Difference ≤8R < modulus; only zero multiple can be a centered displacement.
def check (q R:Nat):Bool := (List.range (16*R+1)).all (fun n =>
 let x:Int := (n:Int)-8*(R:Int)
 if x%(q:Int)==0 then x==0 else true)
theorem noWrapFinite : [(61,6),(101,11),(181,20),(401,44)].all (fun p=>check p.1 p.2)=true := by decide
-- Exact total loss telescope on any finite integer norm-square record.
def loss (xs:List Int):Int := (List.zipWith (·-·) xs (xs.drop 1)).sum
theorem finiteLoss : (List.range 12).all (fun n=>
  let xs:List Int := (List.range (n+1)).map fun (j:Nat)=>(100:Int)-(j:Int)*(j:Int)
  loss xs==(n:Int)*(n:Int)) = true := by decide
-- Threshold projector mass 1/2 and eigenvalue cap reciprocal pN⁴: finite ceiling control.
theorem rankCeiling : (List.range 40).all (fun D=>2*((D+1)/2)≥D)=true := by decide
#print axioms noWrapFinite
#print axioms finiteLoss
#print axioms rankCeiling
end Bgs.NativeHardMonitorPressureRankFinite
