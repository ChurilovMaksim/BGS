import Std
namespace Bgs.NativeCriticalShellGuard

theorem affine_cosine_reduction (x : Rat) :
    (3/2)*(1-2*x)-(1-4*x)*(3/2+x)=2*x+4*x*x := by grind

theorem shallow_rational_bounds :
    (10 : Rat)/(4096-10) < 1/400 ∧
    (55 : Rat)/10 + (1+42/10)/(7/5)<10 ∧
    (2 : Rat)+200*(400/399)^2<204 ∧
    180*((1 : Rat)/200+204/21000)=927/350 ∧
    (927 : Rat)/350 < 8/3 := by decide +kernel

theorem log_two_cutoff_taylor :
    (1 : Rat)+7/10+(7/10)^2/2+(7/10)^3/6+(7/10)^4/24>2 := by decide +kernel

end Bgs.NativeCriticalShellGuard

#print axioms Bgs.NativeCriticalShellGuard.shallow_rational_bounds
#print axioms Bgs.NativeCriticalShellGuard.log_two_cutoff_taylor
