import Std
namespace Bgs.NativeMultiLevelActionInversionFinite

-- The two scalar contractions of a three-level mask; the middle gate is negative.
theorem fundamentalHarmonic (n : Int) :
  2*n - 5*(2*n+1)+2*(4*n+3)=1 := by omega
theorem loadIsMinusOne (t : Int) : 2*t-5*t+2*t = -t := by omega
-- Cleared exact formula for the residual reciprocal; used without field divisions.
theorem reciprocalNumerator (n : Int) :
  2*(2*n+1)*(4*n+3)-5*n*(4*n+3)+2*n*(2*n+1)=7*n+6 := by grind
theorem oddAnchor (a k : Nat) :
  a*(2*k+2) = 2*(a*(k+1)) := by grind
-- Recursive scaled/additive list identities prove the general mask evaluation;
-- weights and all evaluation nodes are integral, with reciprocal tests cleared.
def dot (xs : List (Int × Int)) : Int := xs.foldr (fun p t => p.1*p.2 + t) 0
def coeffSum (xs : List (Int × Int)) : Int := xs.foldr (fun p t => p.1 + t) 0
theorem affineDot (xs : List (Int × Int)) (n : Int) :
 dot (xs.map (fun p => (p.1,p.2*(n+1)-1)))=dot xs*(n+1)-coeffSum xs := by
 induction xs with
 | nil => simp [dot,coeffSum]
 | cons x xs h =>
   rcases x with ⟨a,b⟩
   simp only [List.map_cons, dot, coeffSum, List.foldr_cons] at *
   grind
theorem primitiveMask (xs : List (Int × Int)) (n : Int) (hz : dot xs=0) (ho : coeffSum xs = -1) :
 dot (xs.map (fun p => (p.1,p.2*(n+1)-1)))=1 := by
 rw [affineDot,hz,ho]; simp
theorem joinMasks (a b u v x y : Int) (h : a*u+b*v=1) (hx : x=a) (hy : y=b):
 u*x+v*y=1 := by grind
-- If two slopes annihilate both the direct and the cleared reciprocal load,
-- then the first weight times the difference of the squared slopes vanishes.
theorem twoLevelObstruction (a b x y : Int) (h : a*x+b*y=0) (k : b*x+a*y=0) :
 (a*a-b*b)*x=0 := by grind
theorem equalSlopeEven (a b x : Int) :
 x*(2*a+1)-x*(2*b+1)=2*(x*(a-b)) := by grind
theorem r2Radices : (-21: Int)*3+2*32=1 := by decide
theorem nonzeroWithin (t : Int) (ht : -1<t) : 0<1+t := by omega
end Bgs.NativeMultiLevelActionInversionFinite
#print axioms Bgs.NativeMultiLevelActionInversionFinite.fundamentalHarmonic
#print axioms Bgs.NativeMultiLevelActionInversionFinite.loadIsMinusOne
#print axioms Bgs.NativeMultiLevelActionInversionFinite.reciprocalNumerator
#print axioms Bgs.NativeMultiLevelActionInversionFinite.oddAnchor
#print axioms Bgs.NativeMultiLevelActionInversionFinite.affineDot
#print axioms Bgs.NativeMultiLevelActionInversionFinite.primitiveMask
#print axioms Bgs.NativeMultiLevelActionInversionFinite.joinMasks
#print axioms Bgs.NativeMultiLevelActionInversionFinite.twoLevelObstruction
#print axioms Bgs.NativeMultiLevelActionInversionFinite.equalSlopeEven
#print axioms Bgs.NativeMultiLevelActionInversionFinite.r2Radices
#print axioms Bgs.NativeMultiLevelActionInversionFinite.nonzeroWithin
