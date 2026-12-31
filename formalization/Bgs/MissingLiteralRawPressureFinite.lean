import Lean
/-! Exact finite proof kernels: gauge-budget bookkeeping, collision charges, shifted blocks and endpoints. The physical estimates are the scoped analytic proof; not a full Lean formalization of semiclassical propagation. -/
namespace Bgs.MissingLiteralRawPressureFinite
theorem window1 (t : Rat) : (16*t-20)^2=256*t^2-640*t+400 := by grind
theorem window2 (t : Rat) : (28-16*t)^2=256*t^2-896*t+784 := by grind
theorem positiveBlock (n k p : Rat) : 2*(n*n+2*k*n*p)=2*n*(n+2*k*p) := by grind
theorem chargeEight : 8*(8-1)/2=28 := by decide
theorem endpointExposure : 2*28=8*7 := by decide
theorem allSame (t n : Rat) (h:41*t=5*n) : 41*(28*t)=140*n := by grind
theorem prefixUpper : (1414:Rat)/100+6476/100*(533/100)<360 := by grind
theorem prefixWide : (1414:Rat)/100+6476/100*(374/100)<257 := by grind
theorem heatAtNatural : (8:Rat)/7*(1/50)^2*(1/2+2*360)<1/3 := by grind
theorem heatAtWide : (8:Rat)/7*(1/10)^2*(1/2+2*257/200)<36/1000 := by grind
theorem trueThin : (140:Rat)/41-7*(82/5)*(22/7)/10000/(1/50)>8/5 := by grind
theorem trueWide : (140:Rat)/41-7*(82/5)*(22/7)/10000/(1/10)>3 := by grind
theorem zeroMode (E g t : Rat) : 4*t*(E/4+g/(2*3))=t*E+(2/3)*t*g := by grind
#print axioms window1
#print axioms window2
#print axioms positiveBlock
#print axioms chargeEight
#print axioms endpointExposure
#print axioms allSame
#print axioms prefixUpper
#print axioms prefixWide
#print axioms heatAtNatural
#print axioms heatAtWide
#print axioms trueThin
#print axioms trueWide
#print axioms zeroMode
end Bgs.MissingLiteralRawPressureFinite
