import Std
/-! Exact rational polynomial kernels of the complex scalar inverse test.
No claim of a formal complex measure/dynamical theorem or transcendental
stability proof. The algebra is checked over Rat with explicit exclusions. -/
namespace Bgs.CoherentPhasePermanentFinite

theorem pair_root_factor (R : Rat) :
    1+4*R+R^2-6=(R-1)*(R+5) := by grind

theorem pair_exclude_signed_root (R : Rat) (h : 1+4*R+R^2=6)
    (exc : R ≠ -5) : R=1 := by grind

theorem reciprocal_triangle_winding_polynomial (q v : Rat) (h : q*v=1) :
    384+160*(q+v)+8*(q^2+v^2)-720 =
       8*(q+v-2)*(q+v+22) := by grind

theorem reciprocal_square (q v : Rat) (h : q*v=1) :
    q*(q+v-2)=(q-1)^2 := by grind

theorem triangle_exclude_exceptional_sum (q v : Rat) (h : q*v=1)
    (test : 384+160*(q+v)+8*(q^2+v^2)=720)
    (exc : q+v ≠ -22) : q=1 := by
  have hp := reciprocal_triangle_winding_polynomial q v h
  have hr : q+v-2=0 ∨ q+v+22=0 := by grind
  have hs : q+v=2 := by grind
  have hsq := reciprocal_square q v h
  grind

/-- S=2cos θ obeys -2≤S≤2, so the exact six-label deficit
has one allowed root and quantitative coefficient at least 2/9. -/
theorem arc_phase_deficit (S : Rat) (lo : -2 ≤ S) (hi : S ≤ 2) :
    (2-S)*(20:Rat) ≤ (2-S)*(S+22) := by
  have h0 : 0 ≤ 2-S := by grind
  have h1 : 0 ≤ S+2 := by grind
  have h := Rat.mul_nonneg h0 h1
  grind

theorem forbidden_extra_sum : ¬((-2:Rat)≤-22) := by grind

theorem mixed_reference_phase (v : Rat) (h : (1+v)/2=1) : v=1 := by grind

end Bgs.CoherentPhasePermanentFinite
#print axioms Bgs.CoherentPhasePermanentFinite.pair_root_factor
#print axioms Bgs.CoherentPhasePermanentFinite.pair_exclude_signed_root
#print axioms Bgs.CoherentPhasePermanentFinite.reciprocal_triangle_winding_polynomial
#print axioms Bgs.CoherentPhasePermanentFinite.reciprocal_square
#print axioms Bgs.CoherentPhasePermanentFinite.triangle_exclude_exceptional_sum
#print axioms Bgs.CoherentPhasePermanentFinite.arc_phase_deficit
#print axioms Bgs.CoherentPhasePermanentFinite.forbidden_extra_sum
#print axioms Bgs.CoherentPhasePermanentFinite.mixed_reference_phase
