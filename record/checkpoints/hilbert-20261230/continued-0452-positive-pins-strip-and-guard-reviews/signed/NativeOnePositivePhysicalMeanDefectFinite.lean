import Lean

/-! Sharp excess algebra, shared-bulk identities and exact finite coupling comparison.
No formal claim about the infinite dimensional compactness or native pressure inputs. -/
namespace Bgs.NativeOnePositivePhysicalMeanDefect

def vsum : List Rat → Rat
 | [] => 0
 | x::xs => x+vsum xs

def bulk (x y : Rat) : Rat := 2*x*y-y*y
def energy (a : List Rat) := vsum (a.map (fun x => x*x))
def subE : List Rat → List Rat → Rat
 | x::xs,y::ys => (x-y)*(x-y)+subE xs ys
 | _,_ => 0
def bulkE : List Rat → List Rat → Rat
 | x::xs,y::ys => bulk x y+bulkE xs ys
 | _,_ => 0

theorem singleBulk (x y : Rat) : (x-y)*(x-y) = x*x-bulk x y := by
 unfold bulk
 grind

theorem sharedVectorEnergy (xs ys : List Rat) (h : xs.length=ys.length) :
    subE xs ys = energy xs-bulkE xs ys := by
 induction xs generalizing ys with
 | nil => cases ys <;> simp_all [energy,subE,bulkE,vsum] <;> grind
 | cons x xs ih =>
   cases ys with
   | nil => simp at h
   | cons y ys =>
     simp only [List.length_cons, Nat.succ.injEq] at h
     simp only [subE,bulkE]
     rw [ih ys h, singleBulk]
     simp only [energy,List.map_cons,vsum]
     grind

theorem truncationBulk (z c : Rat) :
    bulk z (c*z)=(2*c-c*c)*(z*z) := by unfold bulk; grind

theorem excessAfterCenter (v a b k : Rat)
    (centered : v-b ≤ k*(a-b)) : v ≤ b+k*(a-b) := by grind

theorem saturation (e a v k : Rat) (lower : e≤v) (ceiling : a=e)
    (upper : v≤e+k*(a-e)) : v=e := by grind

theorem rareSpikeAddedEnergy (e g : Rat) :
   ((e+g)*(e+g)+(e-g)*(e-g))/2=e*e+g*g := by grind

theorem positiveCapacitySplit (c s2 a2 bulk : Rat)
    (h : c=1+s2/a2+bulk) : c-1=s2/a2+bulk := by grind

theorem interiorJetSquare (a s : Rat) :
    s*s*s*s+2*a*a*s*s+a*a*a*a=(a*a+s*s)*(a*a+s*s) := by grind

theorem normalizedHalfLines (right left c : Rat)
    (h : 2*right=c) (j : 2*left=c) : right+left=c := by grind

theorem threeTermTransfer (x y u v e : Rat) (h : x≤u+e) (j : u≤v+e) (k : v≤y+e) :
    x≤y+3*e := by grind

end Bgs.NativeOnePositivePhysicalMeanDefect
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.singleBulk
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.sharedVectorEnergy
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.truncationBulk
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.excessAfterCenter
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.saturation
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.rareSpikeAddedEnergy
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.positiveCapacitySplit
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.interiorJetSquare
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.normalizedHalfLines
#print axioms Bgs.NativeOnePositivePhysicalMeanDefect.threeTermTransfer
