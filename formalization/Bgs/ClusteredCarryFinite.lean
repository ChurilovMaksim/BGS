import Std
/-! Finite rational/arithmetic kernels for the clustered carry proof.
No formalization of exact native Weyl Dyson, Gibbs, Fourier or BGS. -/
namespace Bgs.ClusteredCarryFinite

theorem dyson_exponent_guard : (11 : Nat)^162 < 4^162 * 10^72 := by decide

/-- The enlarged aperture, clearing the conservative √2<3/2. -/
theorem enlarged_no_alias (N J R : Nat) (hN : 840 < N)
    (hJ : 25*J ≤ N) (hR : R=2*(J+4)) : 3*(7*R+J)<2*N := by omega

theorem enlarged_weight_radius (N J R : Nat) (hN : 840 < N)
    (hJ : 25*J ≤ N) (hR : R=2*(J+4)) : 8*R<N := by omega

/-- Cleared .006N+1.415J<R after three-vertex interpolation. -/
theorem uncentered_projection_radius (N J R : Nat) (hJ : N<25*(J+1))
    (hR : R=2*(J+4)) : 6*N+1415*J<1000*R := by omega

theorem trim_budget (m K q L B : Nat) (h₁ : m-K≤L) (h₂ : L-6*q≤B) :
    m-K-6*q≤B := by omega

/-- Strict entropy bounds scaled by 10^5, using proved rational log brackets.
The two pre-Heisenberg rows have D=1/4, the first two D=2. -/
theorem four_entropy_rows :
    53740+4000<182952 ∧ 53740<71000 ∧ 53740<86700 ∧
    49580+4000<62370 ∧ 49580<71000 ∧ 49580<86700 ∧
    132850+4000<145530 ∧ 132850<568000 ∧
    84505+4000<168399 ∧ 84505<568000 ∧ 84505<86700 := by decide

theorem primitive_excision_ratio : (415 : Nat)*415*2415<420*1000*1000 := by decide

end Bgs.ClusteredCarryFinite
#print axioms Bgs.ClusteredCarryFinite.dyson_exponent_guard
#print axioms Bgs.ClusteredCarryFinite.enlarged_no_alias
#print axioms Bgs.ClusteredCarryFinite.enlarged_weight_radius
#print axioms Bgs.ClusteredCarryFinite.uncentered_projection_radius
#print axioms Bgs.ClusteredCarryFinite.trim_budget
#print axioms Bgs.ClusteredCarryFinite.four_entropy_rows
#print axioms Bgs.ClusteredCarryFinite.primitive_excision_ratio
