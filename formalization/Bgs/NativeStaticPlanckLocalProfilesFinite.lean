import Lean
/-! Exact finite schedule, density and participation controls. -/
namespace Bgs.NativeStaticPlanckLocalProfilesFinite
theorem symm_difference_intervals (m d : Nat) : 2*(m-(m-d))=2*min m d := by omega
theorem overlap_to_coherence (r : Rat) (m d : Nat) :
 r^(2*(m-(m-d)))=r^(2*min m d) := by rw [symm_difference_intervals]
theorem zero_lag (r : Rat) (m : Nat) : r^(2*min m 0)=1 := by simp
theorem disjoint_lag (m d : Nat) (h : m≤d) : min m d=m := by omega
theorem trace_center_identity (a b t : Rat) : a - b*t - b*t + t^2 = a-2*b*t+t^2 := by grind
theorem Selberg_product (a b f g : Rat) : a*b-f*g=(a-f)*b+f*(b-g) := by grind
theorem Selberg_envelope_excess (a b f g : Rat) : (a-f)*b+a*(b-g)-(a*b-f*g)=(a-f)*(b-g) := by grind
theorem projected_norm_decomposition (a b c d : Rat) : ((a-c)^2+(b-d)^2)=a^2+b^2+c^2+d^2-2*(a*c+b*d) := by grind
theorem linewidth_normalization : ((1:Rat)/2)/2=1/4 := by grind
theorem Poisson_factor (r : Rat) : 1-r^2=(1-r)*(1+r) := by grind
theorem grouped_cross_term (a b : Rat) : (a+b)^2-a^2-b^2=2*a*b := by grind
theorem cyclic_net_two_word (k m : Int) : k+m-m=k := by omega
#print axioms symm_difference_intervals
#print axioms overlap_to_coherence
#print axioms zero_lag
#print axioms disjoint_lag
#print axioms trace_center_identity
#print axioms Selberg_product
#print axioms Selberg_envelope_excess
#print axioms projected_norm_decomposition
#print axioms linewidth_normalization
#print axioms Poisson_factor
#print axioms grouped_cross_term
#print axioms cyclic_net_two_word
end Bgs.NativeStaticPlanckLocalProfilesFinite
