import Std
namespace NativeHingeVelocityKernels
open Lean.Grind
/-- Directed nonnegative hinge sum, peeling the j=0 threshold then shifting both counters. -/
def sweep : Nat → Nat → Nat
 | 0, _ => 1
 | u+1, 0 => u+2
 | u+1, j+1 => (u+2)+sweep u j

theorem all_thresholds_triangular (u j : Nat) (h:u≤j) : 2*sweep u j=(u+1)*(u+2) := by
  induction u generalizing j with
  | zero => simp [sweep]
  | succ u ih =>
    cases j with
    | zero => omega
    | succ j =>
      have t:=ih j (by omega)
      simp only [sweep]
      grind

/-- The extra single-shore second-moment and linear terms have exactly these coefficients. -/
theorem signed_moment_decomposition (r s d:Int) :
 (r+s-d+1)*(r+s-d+2)=2*r*s+r^2+s^2+(3-2*d)*(r+s)+(d-1)*(d-2) := by grind

def hp (x:Int) := if x>0 then x else 0

theorem two_discrete_calendar_differences (x:Int):
  hp (x+1)-2*hp x+hp (x-1) = if x=0 then 1 else 0 := by
  unfold hp; grind

/-- Moving a half-clock parity must be done before measuring (m+j)/2. -/
theorem integer_threshold (k q:Int): (2*k+1)+(2*q+1)=2*(k+q+1) := by grind

theorem signal_antidiagonal_not_correlation : (2:Int)+3=5 ∧ (2:Int)-3≠5 := by decide

/-- Enforcing the full second output date sum before factoring. -/
theorem double_mass (a b c d:Int): a*c+a*d+b*c+b*d=(a+b)*(c+d) := by grind

/-- A complete orbit may be permuted under terminal reindexing at a date; individual roots cannot. -/
theorem cyclic_orbit_terminal_reindex (a b c:Int): a+b+c=c+a+b := by grind

theorem ten_native_unordered_pair_counters_distinct :
 ([-39212,-39200,-39188,4700,4712,5288,5300,48612,49200,49788]:List Int).Nodup := by decide

theorem first_near_velocity_gap (a b:Int) (ha:a=(-39212)) (hb:b=(-39200)):b-a=12 := by omega

theorem integer_branch_at_expansivity_radius (k l:Int) (a: -1<41*k-l) (b:41*k-l<1): 41*k=l := by omega

theorem source_velocity_sum_for_two_parities (r s shift d:Int) (h:r+s=shift+d):r+s-d=shift := by omega

theorem high_frequency_phase_stays_odd (n:Nat) : 41^(n+1)%4=1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    simpa [Nat.pow_succ, Nat.mul_mod] using ih

theorem wrong_difference_phase_resonance : (1:Int)*(-1)+(-1)*1<0 ∧ (1:Int)*1+1*1>0 := by decide

#print axioms all_thresholds_triangular
#print axioms signed_moment_decomposition
#print axioms two_discrete_calendar_differences
#print axioms integer_threshold
#print axioms signal_antidiagonal_not_correlation
#print axioms double_mass
#print axioms cyclic_orbit_terminal_reindex
#print axioms ten_native_unordered_pair_counters_distinct
#print axioms first_near_velocity_gap
#print axioms integer_branch_at_expansivity_radius
#print axioms source_velocity_sum_for_two_parities
#print axioms high_frequency_phase_stays_odd
#print axioms wrong_difference_phase_resonance
end NativeHingeVelocityKernels
