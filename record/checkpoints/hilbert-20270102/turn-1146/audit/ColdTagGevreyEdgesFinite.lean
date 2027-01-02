import Std
/-! Finite algebra only. The conditional strong laws, Tauberian transfer and Gevrey
bounds are separate analytic arguments, not claimed formalized in this module. -/
namespace Bgs.ColdTagEdges
theorem bernoulli_complex_square (a b x y : Int) :
 (a+b*x)^2+(b*y)^2 = a^2+2*a*b*x+b^2*(x^2+y^2) := by grind
theorem bernoulli_circle_defect (a b x y : Int) (hu:x^2+y^2=1) :
 (a+b)^2-((a+b*x)^2+(b*y)^2)=2*a*b*(1-x) := by grind
theorem posterior_swap_invariant (q m : Int) : (m-q)*(m-(m-q))=q*(m-q) := by grind
theorem missing_edge_sign (x a : Int) : (x+a)-(x-a)=2*a := by omega
theorem rational_kernel_difference (x y : Int) :
 x*(1+y^2)-y*(1+x^2)=(x-y)*(1-x*y) := by grind
theorem lattice_edge_normalization (n : Int) : (6*n)^2=36*n^2 := by grind
theorem two_tail_laplace_factor (s : Int) : (2*s)^2=4*s^2 := by grind
theorem exponential_square_optimizer (a z : Int) :
 z^2-2*a*z+a^2=(z-a)^2 := by grind
theorem gaussian_coefficient_symmetric (x a : Int) : (a+x)^2+(a-x)^2=2*a^2+2*x^2 := by grind
theorem exponent_doubling (n : Nat) : 2*(n+1)=2*n+2 := by omega
#print axioms bernoulli_complex_square
#print axioms bernoulli_circle_defect
#print axioms posterior_swap_invariant
#print axioms missing_edge_sign
#print axioms rational_kernel_difference
#print axioms lattice_edge_normalization
#print axioms two_tail_laplace_factor
#print axioms exponential_square_optimizer
#print axioms gaussian_coefficient_symmetric
#print axioms exponent_doubling
end Bgs.ColdTagEdges
