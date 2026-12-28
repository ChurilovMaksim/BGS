import Lean

/-! Exact algebra behind the normalized moving central coordinates. Neither a
physical trace distribution nor an asymptotic central limit is formalized. -/
namespace Bgs.NativeW6SignedCentralProfilesFinite

/-- Cleared exact unbalanced companion: the naive pure rotation misses this
first-difference term even on a central block. -/
theorem rotationResidual (n x c cur prev nxt : Rat)
    (h : (n+1)*nxt=(2*n+1-x)*cur-n*prev)
    (hc : 2*(n+1)*c=2*(n+1)-x) :
    (n+1)*(nxt-(2*c*cur-prev))=prev-cur := by
  have H := congrArg (fun y : Rat => y*cur) hc
  grind

/-- Two consecutive zero Laguerres would propagate backwards. -/
theorem backwardZero (n x a b z : Rat) (hn : 0<n)
    (h : (n+1)*z=(2*n+1-x)*a-n*b) (ha : a=0) (hz : z=0) : b=0 := by
  grind

/-- Rational exact identity for any unit-circle plane rotation. -/
theorem euclideanRotation (c s x y : Rat) (unit : c*c+s*s=1) :
    (c*x+s*y)^2+(c*y-s*x)^2=x^2+y^2 := by
  have H := congrArg (fun z : Rat => z*(x*x+y*y)) unit
  grind

/-- Weighted angular chart stores the true squared norm without an
uncontrolled inverse sine when its numerator is a first difference. -/
theorem rotationMetric (c a b : Rat) :
    (1-c*c)*a*a+(c*a-b)^2=a*a+b*b-2*c*a*b := by grind

theorem normalizedDifference (s c a w b : Rat) (h : s*w=c*a-b) :
    a-b=(1-c)*a+s*w := by grind

def maxZero (a : Rat) : Rat := if a<0 then 0 else a

/-- ± strata are obtained from absolute and alternating mass with a factor
one-half, not from half the sum of absolute masses at both parities blindly. -/
theorem signedParityParts (a : Rat) :
    maxZero a-maxZero (-a)=a ∧ maxZero a+maxZero (-a)=(if a<0 then -a else a) := by
  unfold maxZero
  split <;> split <;> grind

/-- The first negative pair in the dominated series deciding existence of a
true moving low Laguerre root. -/
theorem lowRootSeriesWitness : (36-72+36-8+1 : Int)<0 := by decide

#print axioms rotationResidual
#print axioms backwardZero
#print axioms euclideanRotation
#print axioms rotationMetric
#print axioms normalizedDifference
#print axioms signedParityParts
#print axioms lowRootSeriesWitness
end Bgs.NativeW6SignedCentralProfilesFinite
