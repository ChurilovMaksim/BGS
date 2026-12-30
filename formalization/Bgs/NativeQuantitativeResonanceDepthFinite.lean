import Std
/- Finite arithmetic pieces only; not a formalization of Egorov,
   Anosov transversality, or the matrix functional calculus. -/
namespace BGS.NativeQuantitativeResonanceDepthFinite
theorem cubicScale (r n : Int) :
    r*(n*n+r*r*r*r)=r*n*n+r^5 := by grind
theorem covarianceTraceTelescoping (a b c d : Int) :
    a*b-c*d=(a-c)*b+c*(b-d) := by grind
theorem productDefect (a b d : Int) :
    a*b-(a-d)*b=d*b := by grind
theorem unsquaredLogBudget (m s : Int) :
    (m*s)^2=m^2*s^2 := by grind
theorem jacobianNearReturn (a b c d : Int) :
    (a-1)*(d-1)-b*c=a*d-b*c-a-d+1 := by grind
theorem transverseFrameDet (s u a b c d : Int) :
    (s-a)*(u-d)-b*c=s*u-s*d-a*u+a*d-b*c := by grind
theorem centeredMeshBudget (a b n : Int) :
    (a-b*n)^2=a^2-2*a*b*n+b^2*n^2 := by grind
theorem indicatorWindowSides (i a b : Nat) (h : i<a) (k : a≤b) : i<b := by omega
theorem exactDisplacementPower (n p : Nat) :
    n^p*n^p=n^(p+p) := by rw [Nat.pow_add]
theorem shortWindowGeometry : (3*3-2*4:Int)=1 ∧ (3+3-2:Nat)=4 := by decide
theorem angularBudgetFloor : (1:Nat)<2 ∧ (2:Nat)<4 := by decide
end BGS.NativeQuantitativeResonanceDepthFinite
