import Lean

/-! Finite algebra of tagged lost mass and saturated analytic moments.
The Fourier tail lemma, singular boundary theorem, and limiting BGS problem
are not established by this finite file. -/
namespace Bgs.OneSidedTaggedDrift

theorem missing_splits (sing smooth represented : Rat) :
 (sing+smooth)-represented = sing+(smooth-represented) := by grind

theorem saturated_removes_only_diffuse_loss (sing smooth represented : Rat)
 (h : smooth=represented) : sing+smooth-represented=sing := by grind

theorem tagged_linear (p s₁ s₂ r₁ r₂ : Rat) :
 p*(s₁+s₂-r₁-r₂) = p*(s₁-r₁)+p*(s₂-r₂) := by grind

theorem square_moment_complex_real (h f m e : Rat) (sat : f=m) :
 (h*h-f*f)-(h*h-e) = e-m*m := by grind

theorem isotropic_moment_deduced (EW2 ER2 f P : Rat)
 (h : EW2-P*P*ER2= -(P*P*f*f)) : EW2=P*P*(ER2-f*f) := by grind

theorem centered_second_imaginary (p r cov : Rat) (hp : p≠0)
 (h : 2*p*cov = 0*r) : cov=0 := by
 have eq : p*cov=0 := by grind
 have h' := Rat.mul_eq_zero.mp eq
 grind

theorem cutoff_sign_split (positive negative ptotal : Rat)
 (h : positive+negative=ptotal) : (positive-negative)+2*negative=ptotal := by grind

theorem two_opposite_jumps_cancel (x y w : Rat) : (x-y)*w+(y-x)*w=0 := by grind

theorem variance_two_point (x y : Rat) :
 2*(x*x+y*y)-(x+y)*(x+y) = (x-y)*(x-y) := by grind

theorem circle_rotation_quadrature (a b : Rat) :
 (a*b)+((-b)*a)+((-a)*(-b))+(b*(-a))=0 := by grind

theorem uniform_partial_mass (big small rem : Nat) (h : small≤big)
 (hr : rem=big-small) : small+rem=big := by omega

theorem weighted_cutoff_stability (p a b e : Rat) (hp : 0≤p) (h : a≤b+e) :
 p*a≤p*b+p*e := by
 have z:=Rat.mul_nonneg hp (show 0≤b+e-a by grind)
 grind
end Bgs.OneSidedTaggedDrift
#print axioms Bgs.OneSidedTaggedDrift.missing_splits
#print axioms Bgs.OneSidedTaggedDrift.saturated_removes_only_diffuse_loss
#print axioms Bgs.OneSidedTaggedDrift.tagged_linear
#print axioms Bgs.OneSidedTaggedDrift.square_moment_complex_real
#print axioms Bgs.OneSidedTaggedDrift.isotropic_moment_deduced
#print axioms Bgs.OneSidedTaggedDrift.centered_second_imaginary
#print axioms Bgs.OneSidedTaggedDrift.cutoff_sign_split
#print axioms Bgs.OneSidedTaggedDrift.two_opposite_jumps_cancel
#print axioms Bgs.OneSidedTaggedDrift.variance_two_point
#print axioms Bgs.OneSidedTaggedDrift.circle_rotation_quadrature
#print axioms Bgs.OneSidedTaggedDrift.uniform_partial_mass
#print axioms Bgs.OneSidedTaggedDrift.weighted_cutoff_stability
