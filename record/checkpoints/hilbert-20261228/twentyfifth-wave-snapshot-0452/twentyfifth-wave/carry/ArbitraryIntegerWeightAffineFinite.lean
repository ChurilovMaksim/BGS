import Std
/-! Narrow exact primitive harmonic, weight and nonunit rank ingredients.
Native pair rigidity, positive drift and operator gap are analytic. -/
namespace Bgs.ArbitraryIntegerWeightAffineFinite

theorem primitiveMode (s : Int) (h : s=1 ∨ s= -1) :
  2*(-4*s)+7*s= -s ∧ 2*(3*s)-5*s=s := by omega

theorem bracketDet : ((-4 : Int)*(-5)-3*7) = -1 := by decide

theorem returnW (a b c d : Int) :
  (2*a+c)-(a+c)=a ∧ (2*b+d)-(b+d)=b := by omega

theorem signedEffective (s B m : Int) (h : s=1 ∨ s= -1) :
  (s*B)*(s*m)=B*m := by
  rcases h with h | h <;> subst s <;> grind

theorem largerKernel (A m : Int) : A*m-A*m=0 := by omega

theorem noIntegerRatio (A B m : Int) (hA : 0<A) (hB : 0<B) (hlt : B<A) :
  A*m≠B := by
  intro h
  by_cases hm : m≤0
  · have hh := Int.mul_nonpos_of_nonneg_of_nonpos (by omega : 0≤A) hm
    omega
  · have h1 : 1≤m := by omega
    have hh := Int.mul_le_mul_of_nonneg_left h1 (by omega : 0≤A)
    grind

theorem nonunitImage (g x y a b : Int) : (g*a)*x+(g*b)*y=g*(a*x+b*y) := by grind

theorem orientedPower (a x y z : Int) : (a*x)*(a*y)*(a*z)=a*a*a*(x*y*z) := by grind

end Bgs.ArbitraryIntegerWeightAffineFinite
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.primitiveMode
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.bracketDet
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.returnW
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.signedEffective
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.largerKernel
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.noIntegerRatio
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.nonunitImage
#print axioms Bgs.ArbitraryIntegerWeightAffineFinite.orientedPower
