import Std
/-! Exact finite arithmetic ingredients; neither an asymptotic random-matrix
theorem nor continuity of hypercontractivity is being formalized here. -/
namespace Bgs.NativeCriticalPulseSampleFinite
theorem resolventPolynomial (u r m : Int) :
   (1-u*m)*(1+r*m)-m=1-(u+1-r)*m-u*r*m*m := by grind
theorem criticalPole (u m : Int) :
   (1-u*m)*(1+m)-m=1-u*m-u*m*m := by grind
theorem supercriticalReciprocal (r s A B : Int) (h : (s-r)*A=s*B) :
   s*A-r*A=s*B := by grind
theorem shiftSquare (x y b : Int) :
   (x-b)*(y-b)=x*y-b*(x+y)+b*b := by grind
theorem exactSelfIncrement (d n g x : Int) : (n*x+d*g)-n*x=d*g := by omega
theorem deficitCodimension (l d i : Nat) (h : i+d≤l) : d≤l-i := by omega
theorem twoStageRank (l d k : Nat) (hd : d≤l) (hk : d≤k) : l≤l-d+k := by omega
theorem centerTracelessScale (n h s : Nat) (hn : 2≤n) :
   h*s≤2*(h*s) := by omega
theorem biasVarianceExpansion (a b : Int) :
   (a+b)*(a+b)=a*a+2*a*b+b*b := by grind
theorem twoSampleContradiction (z k a b : Nat)
    (hz : k≤z) (ha : z≤a*b) (hb : a*b<k) : False := by omega
end Bgs.NativeCriticalPulseSampleFinite
#print axioms Bgs.NativeCriticalPulseSampleFinite.resolventPolynomial
#print axioms Bgs.NativeCriticalPulseSampleFinite.criticalPole
#print axioms Bgs.NativeCriticalPulseSampleFinite.supercriticalReciprocal
#print axioms Bgs.NativeCriticalPulseSampleFinite.shiftSquare
#print axioms Bgs.NativeCriticalPulseSampleFinite.exactSelfIncrement
#print axioms Bgs.NativeCriticalPulseSampleFinite.deficitCodimension
#print axioms Bgs.NativeCriticalPulseSampleFinite.twoStageRank
#print axioms Bgs.NativeCriticalPulseSampleFinite.centerTracelessScale
#print axioms Bgs.NativeCriticalPulseSampleFinite.biasVarianceExpansion
#print axioms Bgs.NativeCriticalPulseSampleFinite.twoSampleContradiction
