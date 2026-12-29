import Lean

/-! Finite algebraic kernels for the absolute canonical strain estimates.
No claim to formalize the native logarithmic arc theorem or BGS universality. -/
namespace Bgs.NativeAbsoluteCanonicalStrainFinite

-- A difference between two lifts is unchanged by a common rotation.
theorem pair_common_rotation (x y b : Rat) : (x+b)-(y+b)=x-y := by grind

-- First Taylor terms cancel prior to absolute value for the centered pair.
theorem symmetric_second_difference (base linear rp rm : Rat) :
  (base+linear+rp)+(base-linear+rm)-2*base=rp+rm := by grind

-- Positive/negative controls with arbitrary probabilities and exactly
-- centered signed increment in a given pair.
theorem centered_first_term (p q h k f j rp rm : Rat) (norm : p+q=1)
    (hc : p*h+q*k=0) :
    p*(f+h*j+rp)+q*(f+k*j+rm)-f=p*rp+q*rm := by grind

-- Cleared scalar kernel bounds: u/(1+u)^2 and u^2/(1+u)^2 <= 1.
theorem kernel_linear_taper (u : Nat) : u≤(1+u)*(1+u) := by grind

theorem kernel_second_taper (u : Nat) : u*u≤(1+u)*(1+u) := by grind

-- One near-bin conditional probability times the per-pair Taylor bound,
-- plus the unrestricted far mass. Its sum uses probability, not fixed counts.
theorem near_far_split (p cap a d : Rat) (h0 : 0≤p) (hp : p≤cap)
    (ha : 0≤a) (hd : 0≤d) : p*a+(1-p)*d≤cap*a+d := by
  have hx := Rat.mul_nonneg (a:=cap-p) (b:=a) (by grind) ha
  have hy := Rat.mul_nonneg h0 hd
  grind

-- Distinct labels in two piles count both orientations, including multiplicity.
theorem ordered_cross_pairs (x y : Nat) : (x+y)*(x+y)-x*x-y*y=2*x*y := by grind

-- For an odd number 2s+1 of labels, the two nearly equal piles give
-- 2s(s+1)/(2s+1)^2, with a precise finite defect from one half.
theorem odd_pile_defect (s : Nat) : (2*s+1)*(2*s+1)=4*s*(s+1)+1 := by grind

-- Native weight near its central cusp: 16(1-4s)^2=16-128s+256s^2.
theorem weight_component (s : Rat) : 16*(1-4*s)*(1-4*s)=16-128*s+256*s*s := by grind

theorem cusp_slope_jump : ((-128:Int)-128)=(-256:Int) := by decide

theorem paired_boundary_coefficient : 2*128=256 := by decide

end Bgs.NativeAbsoluteCanonicalStrainFinite
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.pair_common_rotation
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.symmetric_second_difference
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.centered_first_term
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.kernel_linear_taper
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.kernel_second_taper
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.near_far_split
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.ordered_cross_pairs
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.odd_pile_defect
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.weight_component
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.cusp_slope_jump
#print axioms Bgs.NativeAbsoluteCanonicalStrainFinite.paired_boundary_coefficient
