import Std
import Std.Tactic

/-! Finite algebra of the two-sided Cayley pencil, rank restriction and
finite-field orbit counts. Analytic minmax, discrepancy and Gaussian
sums are not formally proved here. -/
namespace Bgs.CayleyPencilRank

theorem cayleyScalarCancel (a z : Rat) (h : a≠0) (h1 : a=1-z) (h2 : z≠0) :
  -(1-z⁻¹)/a=z⁻¹ := by grind

theorem realDampingSplit (S K z : Rat) :
  (S+K)+z*(S-K)=(1+z)*S+(1-z)*K := by grind

theorem completeTraceBudget (N W F : Rat) (h : N≠0) :
  (N*W+N*F)/(N*N)=(W+F)/N := by grind

theorem complementRank (n b : Int) : (n*n-b)-b=n*n-2*b := by omega

theorem commonRestrictionCodim (r u v w : Nat) (hu : u≤r) (hv : v≤r) (hw : w≤u+v) : w≤2*r := by omega

theorem countInterlace (a b r : Nat) (h : a≤b+r) : a-b≤r := by omega

/-- Root multiplicity orbit count, with one extra fixed zero label. -/
theorem finiteFieldDifferenceMultiplicity (H K : Int) :
  (H*K+1)^2=H*(H*K*K+2*K)+1 := by grind

theorem quadraticShiftDifference (a x y d : Int) (h : x=y+d) : a*x*x-a*y*y=a*d*d+2*a*d*y := by grind

theorem tangentRational (s c r : Rat) (h : s+c=1) :
   (1+r)^2*s+(1-r)^2*c=1+r^2+2*r*(s-c) := by grind

#print axioms cayleyScalarCancel
#print axioms finiteFieldDifferenceMultiplicity
#print axioms commonRestrictionCodim
end Bgs.CayleyPencilRank
