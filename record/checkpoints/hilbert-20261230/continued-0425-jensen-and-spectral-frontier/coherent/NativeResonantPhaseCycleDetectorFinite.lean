import Lean

/-! Finite algebraic constituents, not the analytic diffraction/UI equivalence. -/
namespace Bgs.NativeResonantPhaseCycleDetectorFinite

/-- On the canonical closed band only the translated harmonic j=-1 can be within
one of the origin when the limiting carrier is 3/2. All quantities are integer
numerators with a common even denominator; no divisibility assumption is needed. -/
theorem unique_resonant_sideband (m n j : Int) (hn : 0<n)
    (lo : 5*n ≤ 4*m) (hi : 4*m ≤ 7*n) (notres : j ≠ -1) :
    4*n ≤ 4*m + 6*(n*j) ∨ 4*m + 6*(n*j) ≤ -4*n := by
  by_cases hj : 0 ≤ j
  · have hnj := Int.mul_nonneg (show 0≤n by omega) hj
    left;omega
  · have hj' : 0≤ -j-2 := by omega
    have q := Int.mul_nonneg (show 0≤n by omega) hj'
    simp [Int.mul_sub, Int.mul_neg] at q
    right;omega

/-- At the zero mode of the resonant cycle, the old zero coefficient is observed
from physical date k and side index -1, not removed as a constant background. -/
theorem zero_mode_read_from_carrier (m k : Int) : m+(-1)*k=0 ↔ m=k := by omega

/-- Regular q-gons cannot change lower positive power sums. -/
def polygonGate (q h : Nat) (v : Int) : Int := if q ∣ h then v else 0
theorem polygon_preserves_lower (q h : Nat) (v : Int) (hh : 0<h) (hq : h<q) :
    polygonGate q h v=0 := by
  have hn : ¬q ∣ h := fun hd => (Nat.not_le_of_lt hq) (Nat.le_of_dvd hh hd)
  simp [polygonGate,hn]
theorem polygon_hits_own_degree (q : Nat) (v : Int) : polygonGate q q v=v := by
  simp [polygonGate]

/-- The subcritical correction fits into its quadratic divisor envelope; this
is the integer version of 1 + .65·24 ≤ 24 with room for the h-gon overhead. -/
theorem divisor_budget_invariant (n old cap : Int)
    (c : 0≤cap) (hn : n≤7*cap+old) (ho : 20*old≤13*(24*cap)) :
    n≤24*cap := by omega

theorem two_free_fillers (r h : Nat) (hr : 2*h+2≤r) :
    h<h+1 ∧ h<r-(h+1) ∧ (h+1)+(r-(h+1))=r := by omega

/-- Explicit low-frequency constants in the text, expressed using exact rationals. -/
theorem bessel_lowfloor_arithmetic :
    (1/8:Rat) < (11/40:Rat)/2 - (13/40:Rat)^3/16 := by grind
theorem bessel_bandfloor_arithmetic :
    (9/10:Rat) < (1-(7/20:Rat)^2/4)^2 := by grind
theorem window_floor_coefficient : 4*(1/8:Rat)^2=(1/16:Rat) := by grind
theorem test_window_normalization : (1/1024:Rat)*8^2=(1/16:Rat) := by grind

/-- Direct positive-measure accounting, independent of how each defect is
distributed within its support, for both original band and escaping counts. -/
theorem joint_excess_bookkeeping (band low total tail : Rat)
    (hl : 0≤low) (hb : 0≤band) (h : 9*band/10+low/1024≤total)
    (ht : tail≤4*low) : 9*band≤10*total ∧ tail≤4096*total := by
  grind

/-- After a J-fold replication the observed frequencies are exactly the cell
frequencies: cross-multiplied normalization is unchanged. -/
theorem repeated_cell_scale (h j m : Int) (eq : h=j*m) (p : Int) :
    p*h=(j*p)*m := by grind

end Bgs.NativeResonantPhaseCycleDetectorFinite
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.unique_resonant_sideband
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.zero_mode_read_from_carrier
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.polygon_preserves_lower
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.polygon_hits_own_degree
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.divisor_budget_invariant
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.two_free_fillers
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.bessel_lowfloor_arithmetic
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.bessel_bandfloor_arithmetic
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.window_floor_coefficient
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.test_window_normalization
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.joint_excess_bookkeeping
#print axioms Bgs.NativeResonantPhaseCycleDetectorFinite.repeated_cell_scale
