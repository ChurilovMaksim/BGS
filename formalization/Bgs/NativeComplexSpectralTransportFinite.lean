import Lean

/-! Full finite additive telescoping for the Schur-normal-form conjugator,
and rational kernels for determinant, planar and escaped-mass estimates.
Analytic matrix asymptotics, the Egorov input and convergence in law are not
formalized by these constituents. -/
namespace Bgs.NativeComplexSpectralTransport

def nrat : Nat → Rat
  | 0 => 0
  | n+1 => nrat n+1

def sumFirst (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => sumFirst f n + f n

def triangular (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => triangular f n + sumFirst f n

theorem shift_prefix (f : Nat → Rat) (n : Nat) :
    sumFirst f n - sumFirst (fun j => f (j+1)) n = f 0 - f n := by
  induction n with
  | zero => simp only [sumFirst]; grind
  | succ n ih =>
    simp only [sumFirst]
    grind

theorem exact_all_times_coboundary (f : Nat → Rat) (n : Nat) :
    triangular f n - triangular (fun j => f (j+1)) n =
      nrat n * f 0 - sumFirst f n := by
  induction n with
  | zero => simp [triangular, nrat, sumFirst]
  | succ n ih =>
    have h := shift_prefix f n
    simp only [triangular, nrat, sumFirst]
    grind

theorem linear_similarity_sign (A B DB av : Rat) (h : B-DB=A-av) :
    -B + A + DB = av := by grind

theorem opposite_sign_residual (A B DB av : Rat) (h : B-DB=A-av) :
    (B+A-DB)-av = 2*(A-av) := by grind

theorem determinant_schur_from_scalar_logs (s m r logs : Rat) (h : m+logs ≤ r) :
    s+m-2*r ≤ s-m-2*logs := by grind

theorem projected_radial_part (diagonal remainder total : Rat)
    (h : diagonal+remainder=total) (hr : 0≤remainder) : diagonal≤total := by grind

theorem reduced_singular_deficit (x : Rat) :
    x*x-1-2*(x-1)=(x-1)*(x-1) := by grind

theorem doubly_stochastic_mass (a b p : Rat) :
    p*a+(1-p)*a+b=a+b := by grind

theorem finite_planar_cost (a b d : Rat) (ha : a*a ≤ 27*d*d) (hb : b*b ≤ 20*d*d) :
    a*a+b*b≤47*d*d := by grind

theorem common_origin_interpolation (cx cy dx dy : Rat) :
    cx*dx+cy*dy=(cx-cy)*dx+cy*(dx+dy) := by grind

theorem infinity_compensator_numerator (x z zstar : Rat) :
  (1+x*x)*((x-zstar)-(x-z)) - (z-zstar)*(x-z)*(x-zstar) =
   (z-zstar)*(1+x*(z+zstar)-z*zstar) := by grind

theorem escaping_both_faces_gives_one_slope (p q z zstar : Rat) :
    p*(z-zstar)+q*(z-zstar)=(p+q)*(z-zstar) := by grind

theorem a_nonzero_residue_survives_affine_addition (r a x : Rat)
    (hr : r ≠ 0) : r+(a*x)*0 ≠ 0 := by grind

theorem similarity_time_error_budget (h v rest : Rat) :
    2*(h*v+rest)=2*h*v+2*rest := by grind
end Bgs.NativeComplexSpectralTransport

#print axioms Bgs.NativeComplexSpectralTransport.shift_prefix
#print axioms Bgs.NativeComplexSpectralTransport.exact_all_times_coboundary
#print axioms Bgs.NativeComplexSpectralTransport.linear_similarity_sign
#print axioms Bgs.NativeComplexSpectralTransport.opposite_sign_residual
#print axioms Bgs.NativeComplexSpectralTransport.determinant_schur_from_scalar_logs
#print axioms Bgs.NativeComplexSpectralTransport.projected_radial_part
#print axioms Bgs.NativeComplexSpectralTransport.reduced_singular_deficit
#print axioms Bgs.NativeComplexSpectralTransport.doubly_stochastic_mass
#print axioms Bgs.NativeComplexSpectralTransport.finite_planar_cost
#print axioms Bgs.NativeComplexSpectralTransport.common_origin_interpolation
#print axioms Bgs.NativeComplexSpectralTransport.infinity_compensator_numerator
#print axioms Bgs.NativeComplexSpectralTransport.escaping_both_faces_gives_one_slope
#print axioms Bgs.NativeComplexSpectralTransport.a_nonzero_residue_survives_affine_addition
#print axioms Bgs.NativeComplexSpectralTransport.similarity_time_error_budget
