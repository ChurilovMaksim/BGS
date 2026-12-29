import Std
namespace Bgs.NativeJoinedHighJetFinite
-- Digit filters, integer-cleared. The cubics must vanish for every coefficient.
def first (p : Int → Int) : Int := -3*p 0+4*p 1-p 2
def second (p : Int → Int) : Int := 2*p 0-5*p 1+4*p 2-p 3

theorem firstPolynomial (a b c : Int) :
 first (fun t => a+b*t+c*t^2)=2*b := by simp [first]; grind
theorem secondPolynomial (a b c d : Int) :
 second (fun t => a+b*t+c*t^2+d*t^3)=2*c := by simp [second]; grind
theorem mixedCubic (A B C D : Int) :
 first (fun a => first (fun b => A*a*b+B*a*a*b+C*a*b*b+D))=4*A := by
 simp [first]; grind
theorem correctedSecond (p q h : Int) :
 2*(2*q+h*p)=4*q+2*h*p := by grind
theorem missingCubicCounterBound : (40:Int)-5*7<11 := by decide
theorem safeFourth (h s : Int) (hh : 4≤h) (hs : 0≤s) (hz : s≤7) :
 31≤s-2*s*h+40*(h-2) := by
 have hp : 0≤(h-4)*(40-2*s) := Int.mul_nonneg (by omega) (by omega)
 grind
theorem lowJoin (h a b : Int) (ha : 41≤a) (hah : a≤h) :
 11≤(b-1)+(2*h-31)-(a-1)-(b-1) := by omega
theorem highJoin (a b h : Int) (ha : 41≤a) (hb : a≤b) (hh : b≤h) :
 11≤3*h-32-(a-1)-(b-1) := by omega
theorem degreePrecision (s : Int) (hs : s≤7) : 24≤38-2*s ∧ 10<24-s := by omega
theorem disjointSmallGrades (a b x y : Int) (hx : -7≤x) (hx' : x≤10)
 (hy : -7≤y) (hy' : y≤10) (h : 41*a+x=41*b+y) :
 a=b ∧ x=y := by omega
theorem distinctEntryKinds (a b c : Int) (h : 41*a+1=41*b+41*c+1) :
 a=b+c := by omega
theorem oneLevelTwice (d : Int) :
 2*(1+28+20*d)+21*(d+1)*d =
 2*(1+28+20*d)+20*(d+1)*d + (d-1)*d+2*d := by grind
end Bgs.NativeJoinedHighJetFinite
#print axioms Bgs.NativeJoinedHighJetFinite.firstPolynomial
#print axioms Bgs.NativeJoinedHighJetFinite.secondPolynomial
#print axioms Bgs.NativeJoinedHighJetFinite.mixedCubic
#print axioms Bgs.NativeJoinedHighJetFinite.correctedSecond
#print axioms Bgs.NativeJoinedHighJetFinite.missingCubicCounterBound
#print axioms Bgs.NativeJoinedHighJetFinite.safeFourth
#print axioms Bgs.NativeJoinedHighJetFinite.lowJoin
#print axioms Bgs.NativeJoinedHighJetFinite.highJoin
#print axioms Bgs.NativeJoinedHighJetFinite.degreePrecision
#print axioms Bgs.NativeJoinedHighJetFinite.disjointSmallGrades
#print axioms Bgs.NativeJoinedHighJetFinite.distinctEntryKinds
#print axioms Bgs.NativeJoinedHighJetFinite.oneLevelTwice
