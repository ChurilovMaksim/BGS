import Std
/-! Raw line, common-history label difference and finite scalar mechanisms only;
the operator and semiclassical estimates remain analytic. -/
namespace Bgs.NativeLateWeylFrameFinite
def pair (a b : Int × Int) := a.1*b.2-a.2*b.1
theorem lineIsotropic (r a b : Int) : pair (r*a,a) (r*b,b)=0 := by simp [pair]; grind
theorem catLineDefect (r j : Int) :
   3*(r*j)+4*j-(2*r+3)*(r*j)=2*j*(2-r*r) := by grind
theorem catLineUnit (r : Int) : (3+2*r)*(3-2*r)-1=4*(2-r*r) := by grind
theorem nativeRoot : (17*17 : Nat)%41=2 := by decide
theorem liftExpansion (r p d : Int) :
   (r+p*d)*(r+p*d)-2=(r*r-2)+2*r*p*d+p*p*d*d := by grind
theorem labelledDifference (v w a : Int) : (v+a)-(w+a)=v-w := by omega
theorem singleBudget (d s t k : Nat) (hs : s+t≤k+d) (h : k+d<2*s) : t<s := by omega
theorem countedHigh (u s b h : Nat) (hu : b*h≤s) (hs : s≤u) : b*h≤u := by omega
theorem summedGramMajorant (w x k d : Nat) (h : w≤x+d*k) (h' : x≤1) :
   w≤1+d*k := by omega
end Bgs.NativeLateWeylFrameFinite
#print axioms Bgs.NativeLateWeylFrameFinite.lineIsotropic
#print axioms Bgs.NativeLateWeylFrameFinite.catLineDefect
#print axioms Bgs.NativeLateWeylFrameFinite.catLineUnit
#print axioms Bgs.NativeLateWeylFrameFinite.nativeRoot
#print axioms Bgs.NativeLateWeylFrameFinite.liftExpansion
#print axioms Bgs.NativeLateWeylFrameFinite.labelledDifference
#print axioms Bgs.NativeLateWeylFrameFinite.singleBudget
#print axioms Bgs.NativeLateWeylFrameFinite.countedHigh
#print axioms Bgs.NativeLateWeylFrameFinite.summedGramMajorant
