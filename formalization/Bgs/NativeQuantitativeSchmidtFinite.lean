import Std
/-! Exact finite hyperbolic matrix period determinant and Hall counting margin.
Full operator stability and entropy inequality are analytic and separate. -/
namespace Bgs.NativeQuantitativeSchmidtFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
abbrev M := Int × Int × Int × Int
def mul (X Y:M):M :=
 let (a,b,c,d):=X
 let (e,f,g,h):=Y
 (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def L:M := (3,-4,-2,3)
def powL : Nat→M | 0=>(1,0,0,1) | p+1=>mul L (powL p)
def chk (p:Nat):Bool :=
 let (a,b,c,d):=powL p
 a*d-b*c==1 && ((a-1)*(d-1)-b*c == 2-a-d) && (p==0 || a+d>2)
theorem periodDetFinite : (List.range 30).all chk = true := by decide
-- Exact normalized square mass loss in Hall contradiction after clearing 4k².
theorem hallMarginFinite :
 (List.range 100).all (fun n => (n+1)*(n+1)<4*(n+1)*(n+1)) = true := by decide
#print axioms periodDetFinite
#print axioms hallMarginFinite
end Bgs.NativeQuantitativeSchmidtFinite
