import Lean

/-! Exact rational/integer identities in the comb conductor and returning gauge proof;
not a formalization of the entire analytic/cyclotomic theorem. -/
namespace Bgs.BlochBoundaryConductorFinite

theorem rawExtremeWeylPair : (3:Int)*(-5)= -15 := by decide
theorem rawExtremeSymplectic : (-1:Int)*(-9)-(-8)*0=9 := by decide
theorem noExtremeAlias (d u : Int) (hd:41≤d) (hu: -17≤u) (hv:u≤17) :
    u< -17+d ∧ -17-d<u := by omega
theorem outputGridIdentity (p r a w : Int) (h:p=3*r+4*a+w) :
    3*p^2-2*p*r+3*r^2=24*r^2+16*r*(4*a+w)+3*(4*a+w)^2 := by grind
theorem normalizedCombPhase (k r a w : Int) :
    3*(8*k+1)*w^2-(3*(3*r+4*a+w)^2-2*(3*r+4*a+w)*r+3*r^2)
      =8*(3*k*w^2-3*r^2-2*r*(4*a+w)-3*a*w-6*a^2) := by grind
theorem twoConductorScalars (d h : Int) :
    6*((-3)*d*h)-((-17)*d*h)= -(d*h) := by grind
theorem witnessValues : ((3:Int)*1+8*0*1+6*0^2,(3:Int)*1+8*1*1+6*1^2)=(3,17) := by decide
theorem noAliasedConductors : (41:Nat)*41^2≠41*41 := by decide
theorem pellSquare (a b : Int) :
    (a^2+2*b^2)^2-2*(2*a*b)^2=(a^2-2*b^2)^2 := by grind
theorem pellEven (u v : Int) (h:u^2-2*v^2=1) :
    u^2+2*v^2-1=4*v^2 := by omega
theorem pellOdd (u v : Int) (h:u^2-2*v^2= -1) :
    u^2+2*v^2-1=2*u^2 := by omega
theorem singleScalarOrders (e : Int) (h:2≤e) : e≤2*e-2 := by omega
theorem rationalMinusOneCase : Nat.lcm 2 ((41*2^2)/Nat.gcd 12 (41*2^2))%2=0 := by decide
theorem conductorTameBound (a c b : Nat) (h:a≤8*c*c) (hc:c≤b) :
    a≤8*b*b := by
  calc a ≤ 8*c*c := h
       _ ≤ 8*b*c := Nat.mul_le_mul_right c (Nat.mul_le_mul_left 8 hc)
       _ ≤ 8*b*b := Nat.mul_le_mul_left (8*b) hc
theorem twoWrapMinor (u v c d : Int) (h₁:c≠0) (h₂:d≠0)
    (hu:u*c=0) (hv:v*d=0) : u=0 ∧ v=0 := by
  exact ⟨(Int.mul_eq_zero.mp hu).resolve_right h₁,(Int.mul_eq_zero.mp hv).resolve_right h₂⟩
theorem primeOverlapWrongDenominators : Nat.gcd 35 (8*13^2*41^2)=1 := by decide

end Bgs.BlochBoundaryConductorFinite
