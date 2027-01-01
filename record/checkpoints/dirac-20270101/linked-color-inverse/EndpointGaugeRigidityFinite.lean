import Std
/-! Exact scalar foundations of the inverse positive linked-color permanent
theorem. The finite permutation count and quantitative logarithmic estimate
remain in the written/independently replayed proof. -/
namespace Bgs.EndpointGaugeRigidityFinite

theorem four_label_deficit (r : Rat) :
    1+4*r+r^2-6=(r-1)*(r+5) := by grind

theorem four_label_positive_root (r : Rat) (h : 0<r)
    (test : 1+4*r+r^2=6) : r=1 := by
  have hf : (r-1)*(r+5)=0 := by
    calc (r-1)*(r+5) = 1+4*r+r^2-6 := (four_label_deficit r).symm
      _ = 0 := by rw [test]; grind
  have hr : r-1=0 ∨ r+5=0 := by grind
  grind

theorem negative_adverse : 1+4*(-5:Rat)+(-5:Rat)^2=6 ∧ (-5:Rat)≠1 := by grind

theorem reciprocal_triangle_deficit (q v : Rat) (h : q*v=1) :
    q*(q+v-2)=(q-1)^2 := by grind

theorem reciprocal_triangle_zero (q v : Rat) (h : q*v=1)
    (test : q+v-2=0) : q=1 := by
  have hh := reciprocal_triangle_deficit q v h
  have square : (q-1)^2=0 := by simp [test] at hh; exact hh.symm
  grind

/-- Write one reference column as g.  Directed three-cycle products equal 1,
and a reversed reference edge is reciprocal, force pairwise gauge structure. -/
theorem reference_gauge {I : Type} (w : I → I → Rat) (o : I)
    (recip : ∀ i j, w i j * w j i=1)
    (triangles : ∀ i j k, w i j * w j k * w k i=1) :
    ∀ i j, w i j * w j o = w i o := by
  intro i j
  have a := recip i o
  have b := triangles i j o
  grind

theorem mixed_reference_test (v : Rat) (h : (1+v)/2=1) : v=1 := by grind

end Bgs.EndpointGaugeRigidityFinite
#print axioms Bgs.EndpointGaugeRigidityFinite.four_label_deficit
#print axioms Bgs.EndpointGaugeRigidityFinite.four_label_positive_root
#print axioms Bgs.EndpointGaugeRigidityFinite.negative_adverse
#print axioms Bgs.EndpointGaugeRigidityFinite.reciprocal_triangle_deficit
#print axioms Bgs.EndpointGaugeRigidityFinite.reciprocal_triangle_zero
#print axioms Bgs.EndpointGaugeRigidityFinite.reference_gauge
#print axioms Bgs.EndpointGaugeRigidityFinite.mixed_reference_test
