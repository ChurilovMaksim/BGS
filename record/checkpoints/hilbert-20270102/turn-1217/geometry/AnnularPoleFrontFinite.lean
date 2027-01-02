import Lean

/-! Exact Vandermonde and digit guards supporting the new higher-dimensional angular argument.
Analytic pole extraction and the LW bridge are separate, explicit mathematical proofs. -/
namespace Bgs.AnnularPoleFront
theorem vandermonde3 (a b c : Int) :
 (b-a)*(c-a)*(c-b) = a*b^2+b*c^2+c*a^2-a*c^2-b*a^2-c*b^2 := by grind

/-- After multiplying norm-one reciprocal columns by their entries, eliminate the other two columns.
All integer instances of the Vandermonde interpolation identity, no floating-point positivity. -/
theorem killFirst (x y z A B C : Int) (hxy : x≠y) (hxz : x≠z)
    (h0 : A+B+C=0) (h1 : A*x+B*y+C*z=0) (h2 : A*x^2+B*y^2+C*z^2=0) : A=0 := by
  have hh : A*(x-y)*(x-z)=0 := calc
    A*(x-y)*(x-z) =
      (A*x^2+B*y^2+C*z^2)-(y+z)*(A*x+B*y+C*z)+(y*z)*(A+B+C) := by grind
    _ = 0 := by simp [h0,h1,h2]
  rcases Int.mul_eq_zero.mp hh with h | h
  · rcases Int.mul_eq_zero.mp h with h | h
    · exact h
    · omega
  · omega

theorem homogeneousTriple (x y z A B C : Int) (hxy : x≠y) (hxz : x≠z) (hyz : y≠z)
    (h0 : A+B+C=0) (h1 : A*x+B*y+C*z=0) (h2 : A*x^2+B*y^2+C*z^2=0) :
       A=0 ∧ B=0 ∧ C=0 := by
  have ha := killFirst x y z A B C hxy hxz h0 h1 h2
  have hb := killFirst y z x B C A hyz (by omega) (by omega) (by omega) (by omega)
  exact ⟨ha,hb,by omega⟩

theorem doublePoleDifference (j a b : Int) :
    ((j+2)*a^2+b)-((j+1)*a^2+b)=a^2 := by grind
theorem normalizedPoleExponent (k q a : Int) :
  k-(2*a+1)*(k+q)= -(2*a*k)-(2*a+1)*q := by grind
theorem dominantDigit (leader tail bound : Int) (ht : -bound<tail ∧ tail<bound)
    (h : bound≤leader ∨ leader≤ -bound) : leader+tail≠0 := by omega
theorem reciprocalCharacteristicAdverse (x : Int) :
 (x-1)*(x^2-6*x+1)=x^3-7*x^2+7*x-1 := by grind
theorem digitRelationHasDegreeEight : 7+1=8 ∧ (-1:Int)+7-7+1=0 := by decide
#print axioms vandermonde3
#print axioms killFirst
#print axioms homogeneousTriple
#print axioms doublePoleDifference
#print axioms normalizedPoleExponent
#print axioms dominantDigit
#print axioms reciprocalCharacteristicAdverse
#print axioms digitRelationHasDegreeEight
end Bgs.AnnularPoleFront
