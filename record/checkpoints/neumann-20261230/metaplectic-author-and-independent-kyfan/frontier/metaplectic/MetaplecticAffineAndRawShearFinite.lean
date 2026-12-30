import Lean
/- Finite algebra/arithmetic in the metaplectic classification and shear locality comparison.
   No assertion of formal verification of analytic asymptotics. -/
namespace Bgs.MetaplecticAffineAndRawShearFinite
theorem gaussian_gram_det (a b c d : Int) :
 (1+a^2+c^2)*(1+b^2+d^2)-(a*b+c*d)^2 =
 1+a^2+b^2+c^2+d^2+(a*d-b*c)^2 := by grind
theorem det_one_gram (a b c d : Int) (h : a*d-b*c=1) :
 (1+a^2+c^2)*(1+b^2+d^2)-(a*b+c*d)^2 =2+a^2+b^2+c^2+d^2 := by
 rw [gaussian_gram_det,h]; omega
theorem shear_det_profile (k : Int) : (2+(2*k)^2)*2-(2*k)^2=4*(1+k^2) := by grind
theorem exact_chirp_phase (j a m : Int) : m*((j+a)^2-j^2)=2*m*a*j+m*a^2 := by grind
theorem form_factor_bilinear (j k : Int) : j^2-k^2=(j-k)*(j+k) := by grind
theorem prime_digit_expansion (x t h : Int) :
 (x+t*h)^2-x^2=h*(2*x*t+h*t^2) := by grind
theorem valuation_pair_doubles (r : Nat) : r+r=2*r := by omega
theorem one_shell_p_weight (p n : Int) : p*n-n=(p-1)*n := by grind
theorem residue_carry_acts_transitively (n x y : Int) : (x+(y-x))+n=y+n := by omega
def rootCount (n a : Nat) : Nat := ((List.range n).filter (fun j => (j*j)%n==a)).length
theorem root41_1_exact : rootCount 41 1 = 2 := by decide
theorem root41_3_empty : rootCount 41 3 = 0 := by decide
theorem zero_lift_exception : rootCount 25 0 = 5 := by decide
theorem simple_two_digit_unit : rootCount 49 1 = 2 := by decide
theorem multiple_stacks_at_even_valuation : rootCount 125 25 = 10 := by decide
#print axioms gaussian_gram_det
#print axioms det_one_gram
#print axioms shear_det_profile
#print axioms exact_chirp_phase
#print axioms form_factor_bilinear
#print axioms prime_digit_expansion
#print axioms valuation_pair_doubles
#print axioms one_shell_p_weight
#print axioms residue_carry_acts_transitively
#print axioms root41_1_exact
#print axioms root41_3_empty
#print axioms zero_lift_exception
#print axioms simple_two_digit_unit
#print axioms multiple_stacks_at_even_valuation
end Bgs.MetaplecticAffineAndRawShearFinite
