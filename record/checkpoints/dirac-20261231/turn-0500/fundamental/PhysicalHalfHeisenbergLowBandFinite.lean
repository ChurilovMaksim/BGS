import Lean
/-! Exact finite correlation, positivity, slope, ramp and typography controls. -/
namespace Bgs.PhysicalHalfHeisenbergLowBandFinite

theorem two_signed_expansions (a b : Rat) : (a+b)^2-(a-b)^2=4*a*b := by grind

theorem weighted_density_square (d a : Rat) : d*d*a-2*d*a+a=a*(d-1)^2 := by grind

theorem half_support_curvature (d h : Rat) (hd : 0≤d) (hh : 2*h≤1)
 (hp : 0≤h) : h-d≤h*(1-d)^2 := by
 have hs := Rat.mul_le_mul_of_nonneg_right hh hd
 have hds := Rat.mul_nonneg hp (Rat.mul_nonneg hd hd)
 grind

theorem normalized_tent_square_mass : 36*2*5=18*(4*5) := by decide

theorem exact_small_reference : 28*56-8*56=5*8*28 := by decide

theorem exact_convex_cost : 18*280-5*25=983*5 := by decide

theorem cross_band_reference : 461*56>51*5*100 := by decide

theorem edge_variance_identity (a : Rat) : 1-(1+a)/2=(1-a)/2 := by grind

theorem scalar_complement (x y b : Rat) (h : x=y+b-1) : x-b+1=y := by grind

theorem repeated_multiples (N j T : Nat) (h : N=41*T) :
 5*j*N=41*(5*j*T) := by subst N; grind

theorem bin_cauchy_pair (x : Int) : x^2=x*(x-1)+x := by grind

theorem quadratic_open_edge (c u : Rat) : c*c*u*u/4=(c*u/2)^2 := by grind

end Bgs.PhysicalHalfHeisenbergLowBandFinite
