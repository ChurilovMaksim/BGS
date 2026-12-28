import Std.Tactic

/-! Exact finite gates in TRACE1854's mesoscopic mixing-scale comparison.
These arithmetic and support lemmas are not a formalization of TRACE1313,
quantum propagation, spectral functional calculus, or the full native tower. -/
namespace Bgs.SuperlinearMesoscopicSieveFinite

/-- Finite coordinatewise matrix product over an explicit finite list. -/
def entryOn {ι : Type} (A B : ι → ι → Rat) (i j : ι) : List ι → Rat
  | [] => 0
  | t :: ts => A i t * B t j + entryOn A B i j ts

/-- Matrices supported on consecutive distinct physical color blocks multiply
to zero entrywise. Repeating this in cycle traces deletes non-singleton cycles. -/
theorem disjoint_block_product {ι : Type} (color : ι → Nat) (r s : Nat)
    (hrs : r ≠ s) (A B : ι → ι → Rat)
    (hA : ∀ i t, color t ≠ r → A i t = 0)
    (hB : ∀ t j, color t ≠ s → B t j = 0)
    (i j : ι) (ts : List ι) : entryOn A B i j ts = 0 := by
  induction ts with
  | nil => rfl
  | cons t ts ih =>
    simp only [entryOn, ih]
    by_cases h : color t = r
    · have h' : color t ≠ s := by grind
      have hh := hB t j h'
      grind
    · have hh := hA i t h
      grind

/-- Trace correction in its physical block; the coefficient times the
block mass equals the original trace, so the corrected block is traceless. -/
theorem trace_correct_in_block (trace coef mass : Rat)
    (h : coef*mass=trace) : trace-coef*mass=0 := by grind

/-- Direct estimate on the mass outside a half-threshold eigenprojection
from the positive mask's deficit. Apply on finite nonnegative eigenweights. -/
theorem half_threshold_budget (mu miss deficit : Rat)
    (h : mu/2≤miss) (h' : miss≤deficit) : mu≤2*deficit := by grind

/-- From support-overlap and its Choi term to a mean-square defect floor. -/
theorem choi_overlap_floor (overlap small outside energy : Rat)
    (hs : overlap ≤ small+outside) (he : 2-2*overlap≤energy) :
    2-2*small-2*outside≤energy := by grind

/-- The soft range has tiny squared winding cost and the complement
costs at most four, giving the weaker half-mass tail calibration. -/
theorem tail_mass (p s eps avg : Rat) (hp : 0≤p) (he : 0≤eps)
    (h1 : 2-2*s ≤ avg) (h2 : avg ≤ 4*p + eps*(1-p)) :
    2-2*s-eps ≤ 4*p := by
  have hh := Rat.mul_nonneg hp he
  grind

/-- Compare the two separately tested fixed anchor errors with their maximum
over a library containing them. No linear-span lower follows. -/
theorem two_anchors_max (time a b maxc c : Rat)
    (ht : 0≤time) (ha : a≤maxc) (hb : b≤maxc)
    (h : c≤time+a+b) : c≤2*(time+maxc) := by grind

/-- With M=N^(u/4) the square root of the number of cells costs exponent
u/8; uniform mesoscopic normalized-HS cost uses exponent 2u. -/
theorem library_exponent_saving (u gamma : Rat) (hu : 0<u)
    (h : 10*u<gamma) : u/8 + 2*u < gamma := by grind

/-- The physical localization radius shrinks faster than the whole-array
Cauchy cost; simultaneously the rank fraction vanishes. -/
theorem physical_exponent_saving (u : Rat) (hu : 0<u) :
    u/8 < u/2 ∧ u/4 < u := by grind

#print axioms disjoint_block_product
#print axioms trace_correct_in_block
#print axioms half_threshold_budget
#print axioms choi_overlap_floor
#print axioms tail_mass
#print axioms two_anchors_max
#print axioms library_exponent_saving
#print axioms physical_exponent_saving
end Bgs.SuperlinearMesoscopicSieveFinite
