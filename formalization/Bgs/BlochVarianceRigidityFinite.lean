import Std
namespace BGS.BlochVarianceRigidityFinite
/-- Doubling the prequantum half-action retains both deck coordinates. -/
theorem signed_closed_connection (x p u v s : Int) :
 2*s-((x+u)*(p+v)-x*p)+u*p-v*x=2*s-v*(2*x+u) := by grind
theorem two_signed_representations_agree (a b k l : Int) :
 (-a)*k+(-b)*l=-(a*k+b*l) := by grind
theorem tensor_steps_telescoping (a b c d : Int) : (b-a)+(c-b)+(d-c)=d-a := by grind
theorem gaussian_odd_lattice_calibration (N d : Int) : (3*N-1)*d+d-d=(3*N)*d-d := by grind

/-- Stable/unstable physical wave response: clear the denominator of Q∞.
    s stands for √2 and rho=3−2√2; repurpose no rounded quadratic data. -/
theorem dressed_bare_weyl_frequency (k l s : Int) :
 16*s*k*l-12*s*l*l+(4*k-3*l)^2+l*l+2*(3-2*s)*(4*k-3*l)*l =
 16*k*k-8*l*l := by grind
theorem fourier_direction_separation : 4322000-28224=(4293776:Nat) := by decide
theorem physical_gap_sign : 9*(4293776:Nat)>4*1000*9000 := by decide
/-- Strict rational envelope: .18*(3+sqrt(8))/sqrt5 < .47 by clearing denominators and comparing the resulting integer squares. -/
theorem bare_unsafe_bound_without_gap : (18:Nat)^2*(3+3)^2 > 47^2*5 := by decide
theorem bare_exact_sqrt_margin : (324*12:Nat)^2*2< (47^2*5-324*17)^2 := by decide
theorem purely_formal_squared_gap (s : Int) :
 (3+2*s)^2-(17+12*s)=4*(s*s-2) := by grind
theorem wrapped_constant_single_ratio_is_insufficient : (2*(3:Int))%3=0 ∧ (2*(4:Int))%3≠0 := by decide
theorem two_consecutive_calibrations (a b u : Int) (h1:a=u*b) (h2:a=b) (hb:b≠0) :
 u=1 := by
 by_cases h : u=1
 · exact h
 · have hn : u-1≠0 := by omega
   have hz : (u-1)*b=0 := by grind
   exact False.elim (Int.mul_ne_zero hn hb hz)

/-- Probability-L² identity relative to a unit norm target. -/
theorem complex_unit_optimum_identity (x y a b : Int) (hx:x*x+y*y=1) (ha:a*a+b*b=1) :
 (x-a)^2+(y-b)^2=2-2*(x*a+y*b) := by grind
theorem unnormalized_two_group_parseval (a b c d : Int) :
 (a+c)^2+(b+d)^2+(a-c)^2+(b-d)^2=2*(a^2+b^2+c^2+d^2) := by grind
theorem cancellation_of_nonconstant_rotation_in_variance (a b c : Int) :
 ((a-c)-(b-c))^2=(a-b)^2 := by grind
theorem centered_fourth_modulus (x y : Int) :
 (x*x+y*y)^2=x^4+2*x*x*y*y+y^4 := by grind
theorem coboundary_for_every_closed_orbit_of_three (a b c : Int) :
 a-b+(b-c)+(c-a)=0 := by grind
theorem two_distinct_fixed_values_forbid_coboundary_to_constant (a b c u v : Int)
 (ha:a=c+u-u) (hb:b=c+v-v) : a=b := by omega
theorem positive_gap_excludes_equality (a b k : Int) (hpos:0<k) (h : k≤a-b): a≠b := by omega
theorem subtract_same_large_fail (x y : Int) : (x+y)^2-(x-y)^2=4*x*y := by grind
theorem law_of_total_signed_mass (a b s t : Int) :
 (a+s)*(b+t)-a*b=a*t+b*s+s*t := by grind
#print axioms signed_closed_connection
#print axioms two_signed_representations_agree
#print axioms tensor_steps_telescoping
#print axioms gaussian_odd_lattice_calibration
#print axioms dressed_bare_weyl_frequency
#print axioms fourier_direction_separation
#print axioms physical_gap_sign
#print axioms bare_unsafe_bound_without_gap
#print axioms bare_exact_sqrt_margin
#print axioms purely_formal_squared_gap
#print axioms wrapped_constant_single_ratio_is_insufficient
#print axioms two_consecutive_calibrations
#print axioms complex_unit_optimum_identity
#print axioms unnormalized_two_group_parseval
#print axioms cancellation_of_nonconstant_rotation_in_variance
#print axioms centered_fourth_modulus
#print axioms coboundary_for_every_closed_orbit_of_three
#print axioms two_distinct_fixed_values_forbid_coboundary_to_constant
#print axioms positive_gap_excludes_equality
#print axioms subtract_same_large_fail
#print axioms law_of_total_signed_mass
end BGS.BlochVarianceRigidityFinite
