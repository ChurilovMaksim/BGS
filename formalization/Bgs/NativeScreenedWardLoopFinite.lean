import Lean

/-! Scoped finite scalar kernels. No native W6 asymptotic or statistical
limit is formalized. -/
namespace Bgs.NativeScreenedWardLoopFinite

theorem pairEndpoint (N m p q : Rat) :
    (N-1)*p+q-(m-1)*p+m*p=N*p+q := by grind

theorem oppositeMode (N m pp qr : Rat) :
    (N*pp+qr)+(N*pp+qr)-2*N*m=2*(N*(pp-m)+qr) := by grind

theorem originWedgeConstant (N u v : Rat) : (N*v)*u-(N*u)*v=0 := by grind

theorem simpleWedgeScreened (su sv : Rat) : sv*su-su*sv=0 := by grind

theorem resolventDiagonalConstant (N s d cross : Rat) (h : s=d+cross) :
    (d+N)+(cross+(N*N-N))=s+N*N := by grind

theorem cotangentProductCleared (u v k : Rat) (h : k*(v-u)=u*v+1) :
    u*v=k*(v-u)-1 := by grind

theorem wedgeLoopExpansion (G U V Au Av duv dvu dG1 dG2 : Rat) :
    G*(V*Au-U*Av+duv-dvu)+dG1-dG2 =
    G*V*Au-G*U*Av+G*duv-G*dvu+dG1-dG2 := by grind

end Bgs.NativeScreenedWardLoopFinite
#print axioms Bgs.NativeScreenedWardLoopFinite.pairEndpoint
#print axioms Bgs.NativeScreenedWardLoopFinite.oppositeMode
#print axioms Bgs.NativeScreenedWardLoopFinite.originWedgeConstant
#print axioms Bgs.NativeScreenedWardLoopFinite.simpleWedgeScreened
#print axioms Bgs.NativeScreenedWardLoopFinite.resolventDiagonalConstant
#print axioms Bgs.NativeScreenedWardLoopFinite.cotangentProductCleared
#print axioms Bgs.NativeScreenedWardLoopFinite.wedgeLoopExpansion
