import Lean
/-! Algebraic and combinatorial finite kernel from the triple-force proof.
No formal claim of Yu's theorem or the asymptotic Hellinger estimate. -/
namespace Bgs.NativeTripleForceRigidityFinite
theorem trueNormElimination (U V W u v w z iz : Rat) (h : z*iz=1) :
 z*((U+z*V)*(u+iz*v)-W*w)=u*V*z^2+(U*u+V*v-W*w)*z+U*v := by grind
theorem genuineBothShore (U V W u v w z iz b ib : Rat)
 (hh : b*ib=1) (p : U+z*V = -b*W) (q : u+iz*v = -ib*w) :
 (U+z*V)*(u+iz*v)=W*w := by grind
theorem multiplicityTwo (a b z : Rat) : (z-a)*(z-b)=z^2-(a+b)*z+a*b := by grind
theorem exactTripleLift (u v w z t : Rat) (h : -(u+z*v)=t*w) : u+z*v+t*w=0 := by grind
theorem doubleRoot (a z : Rat) : (z-a)^2=z^2-2*a*z+a^2 := by grind
theorem repeatedDate (a b c : Int) : a+(b+c)=(a+b)+c := by omega
theorem noTwoGenuineClusters (r s : Nat) (hr : 4≤r) (hs : 4≤s) : ¬r+s≤7 := by omega
theorem firstUncontrolledSplit : (4:Nat)+4=8 := by decide
theorem arithmeticMargin (N : Nat) (h : 100<N) : N/100<5*N/41 := by omega
theorem putativeResidueFails (x u v : Int) (h : x=u+v) : x-u=v := by omega
#print axioms trueNormElimination
#print axioms genuineBothShore
#print axioms multiplicityTwo
#print axioms exactTripleLift
#print axioms doubleRoot
#print axioms repeatedDate
#print axioms noTwoGenuineClusters
#print axioms firstUncontrolledSplit
#print axioms arithmeticMargin
#print axioms putativeResidueFails
end Bgs.NativeTripleForceRigidityFinite
