import Lean

/-! Finite algebra of the hard-PV/type theorem, including integration by parts
for an arbitrary finite weighted array of successive partial sums. This does
not formalize ergodic Hilbert transforms or asymptotic analytic growth. -/
namespace Bgs.NativePrincipalValueMinimalType

-- Each sample is a (weight, partial sum) pair. Boundary increments in both
-- terms telescope to the difference of the endpoint products.
def jump (prev : Rat × Rat) : List (Rat × Rat) → Rat
 | [] => 0
 | q::xs => q.1*(q.2-prev.2)+jump q xs

def correction (prev : Rat × Rat) : List (Rat × Rat) → Rat
 | [] => 0
 | q::xs => prev.2*(q.1-prev.1)+correction q xs

def finalProduct (prev : Rat × Rat) : List (Rat × Rat) → Rat
 | [] => prev.1*prev.2
 | q::xs => finalProduct q xs

theorem finite_stieltjes (p : Rat × Rat) (xs : List (Rat × Rat)) :
 jump p xs+correction p xs=finalProduct p xs-p.1*p.2 := by
 induction xs generalizing p with
 | nil => simp [jump,correction,finalProduct];grind
 | cons q qs ih =>
   have h:=ih q
   simp only [jump,correction,finalProduct]
   grind

-- Numerators after clearing x*(x²+Y²) in the two regimes.
theorem inner_hard_abel (x y : Rat) : (x*x+y*y)-y*y=x*x := by grind

theorem outer_odd_numerator (x y : Rat) : (-x)*(x*x+y*y)=-(x*(x*x+y*y)) := by grind

theorem support_square (u v a b : Rat) :
 (a*a+b*b)*(u*u+v*v)-(a*u+b*v)*(a*u+b*v)=(a*v-b*u)*(a*v-b*u) := by grind

theorem sq_nonneg (x : Rat) : 0 ≤ x*x := by
 by_cases hx : 0 ≤ x
 · exact Rat.mul_nonneg hx hx
 · have hnx : 0 ≤ -x := by grind
   have h:=Rat.mul_nonneg hnx hnx
   grind

theorem support_upper (u v a b : Rat) (hc:u*u+v*v=1) :
 (a*u+b*v)*(a*u+b*v) ≤ a*a+b*b := by
 have h:=support_square u v a b
 have hn:=sq_nonneg (a*v-b*u)
 rw [hc] at h
 grind

theorem type_excess_factor (rho xi : Rat) :
 rho*rho+(1-rho)*(1-rho)*xi*xi-1 = (1-rho)*((1-rho)*xi*xi-(1+rho)) := by grind

theorem collapsed_type_square (xi : Rat) : (1-(0:Rat))^2*xi^2+0^2=xi^2 := by grind

theorem two_ray_density (p d : Rat) : (p+d)+(p-d)=2*p := by grind

theorem two_ray_slope (p d : Rat) : (p+d)-(p-d)=2*d := by grind
end Bgs.NativePrincipalValueMinimalType

#print axioms Bgs.NativePrincipalValueMinimalType.finite_stieltjes
#print axioms Bgs.NativePrincipalValueMinimalType.inner_hard_abel
#print axioms Bgs.NativePrincipalValueMinimalType.outer_odd_numerator
#print axioms Bgs.NativePrincipalValueMinimalType.support_square
#print axioms Bgs.NativePrincipalValueMinimalType.sq_nonneg
#print axioms Bgs.NativePrincipalValueMinimalType.support_upper
#print axioms Bgs.NativePrincipalValueMinimalType.type_excess_factor
#print axioms Bgs.NativePrincipalValueMinimalType.collapsed_type_square
#print axioms Bgs.NativePrincipalValueMinimalType.two_ray_density
#print axioms Bgs.NativePrincipalValueMinimalType.two_ray_slope
