import Lean

/-! Bounded polynomial/rational support checks rather than analytic Fourier
inversion, complex Herglotz positivity, or a proof of native cancellation. -/
namespace Bgs.GaugeFreeTwoClockLocalizationFinite

theorem swappedPoles (z a b c d : Rat) :
    (z-a)*(z-b)/((z-c)*(z-d)) = (z-b)*(z-a)/((z-c)*(z-d)) := by grind

theorem prefactorReciprocal (A B N : Rat) (_ha : A ≠ 0) (_hb : B ≠ 0) (_hn : N ≠ 0) :
    (B-A)/(4*N*N*A*B) = (1/A-1/B)/(4*N*N) := by grind

theorem radialModulusFloor (A C x : Rat) (hA : A ≠ 0) :
    (C/A)*(1+A*A-2*A*x)-(1+C*C-2*C*x)
      = (C-A)*(1/A-C) := by grind

theorem disjointCombined (p l : Rat) (h : l*(1-p)=0) :
    (1-l)*p = p-l := by grind

theorem compactHighSupport (M n N R : Nat) (hd : M<n+N) (hm : M≥(2*R+1)*N) :
    n>2*R*N := by
  rw [Nat.add_mul, Nat.one_mul] at hm
  omega

#print axioms swappedPoles
#print axioms prefactorReciprocal
#print axioms radialModulusFloor
#print axioms disjointCombined
#print axioms compactHighSupport
end Bgs.GaugeFreeTwoClockLocalizationFinite
