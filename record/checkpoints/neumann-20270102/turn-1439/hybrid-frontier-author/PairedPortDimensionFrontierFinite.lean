import Std
/-! Exact finite dimension, simultaneous net budget, restriction and rate-floor logic.
No assertion of formal analytic concentration or native semiclassical propagation. -/
namespace Bgs.PairedPortDimensionFrontier

def budget : List Nat → Nat
 | [] => 0
 | x::xs => x+budget xs

theorem total_at_least_uniform_trace (xs : List Nat) (c : Nat)
    (h : ∀ a ∈ xs, c≤a) : xs.length*c≤budget xs := by
  induction xs with
  | nil => simp [budget]
  | cons a xs ih =>
    have ha : c≤a := h a (by simp)
    have hi := ih (fun z hz => h z (by simp [hz]))
    simp only [List.length_cons, Nat.add_mul, Nat.one_mul, budget]
    omega

theorem trace_rank_ceiling (xs : List Nat) (q success physical : Nat)
    (h : ∀ a ∈ xs, success*q≤a) (ht : budget xs≤physical) :
    xs.length*(success*q)≤physical := by
  exact Nat.le_trans (total_at_least_uniform_trace xs (success*q) h) ht

theorem exact_packing_at_composite_level : 41*41=1681 := by decide
theorem nondivisible_packing_prime : 3*13≤41 ∧ 41<3*14 := by decide
theorem wrong_sidechannel_rank_assumption : ¬(2*41≤41) := by decide

theorem simultaneous_bad_budget (s directions one net_total count space : Nat)
    (hn : count≤s*directions) (hp : one*net_total<space) (hd : s*directions≤net_total) :
    count*one<space := by
  have hc : count≤net_total := Nat.le_trans hn hd
  calc count*one ≤ net_total*one := Nat.mul_le_mul_right one hc
       _ = one*net_total := Nat.mul_comm _ _
       _ < space := hp

theorem simultaneous_net_two_errors (target pair first second : Nat)
    (h : target≤pair+first+second) (hp : 4*first≤target) (hq : 4*second≤target) :
    target≤2*pair := by omega

theorem intermediate_room (s K N : Nat) (h : (s+1)*K≤N) :
    s*K+K≤N := by simpa [Nat.add_mul] using h

theorem table_subspace_in_same_room (s K q N : Nat) (h : (s+1)*K≤N) (g : q≤K) :
    (s+1)*q ≤ N := by
  exact Nat.le_trans (Nat.mul_le_mul_left (s+1) g) h

theorem log_slack_product (s q f K N : Nat)
    (hq : q*f≤K) (hk : K*(s*f)≤N) : (s*q)*(f*f)≤N := by
  have e := Nat.mul_le_mul_right (s*f) hq
  calc (s*q)*(f*f) = (q*f)*(s*f) := by grind
       _ ≤ K*(s*f) := e
       _ ≤ N := hk

theorem markov_exponent_rescaling (k mu y u s : Int)
    (hq : s*2≥k) (ht : u>4*mu+16*y) (hm : k≥1) (hu : 0≤u) :
    (s*2)*u>4*mu*k+16*y*k := by
  have z := Int.mul_lt_mul_of_pos_right ht (by omega : 0<k)
  calc 4*mu*k+16*y*k = (4*mu+16*y)*k := by grind
       _ < u*k := z
       _ = k*u := Int.mul_comm _ _
       _ ≤ (s*2)*u := Int.mul_le_mul_of_nonneg_right hq hu

theorem rounded_half_distance (z : Nat) :
    z+1≤4*((max 1 z-1)/2+1) := by omega

theorem rounded_hamming_distance (z : Nat) :
    z+1≤4*((max 1 z+1)/2) := by omega

theorem quantum_first_uncorrected_fraction (a b m z : Nat)
    (h : a*m<b*(z+1)) :
    a*m≤b*(4*((max 1 z-1)/2+1)) := by
  exact Nat.le_trans (Nat.le_of_lt h) (Nat.mul_le_mul_left b (rounded_half_distance z))

theorem classical_first_bad_fraction (a b m z : Nat)
    (h : a*m<b*(z+1)) :
    a*m≤b*(4*((max 1 z+1)/2)) := by
  exact Nat.le_trans (Nat.le_of_lt h) (Nat.mul_le_mul_left b (rounded_hamming_distance z))

theorem exact_rate_cost_of_rounding (b k m a : Int)
    (hk : b*k+b≥b*m-4*(a*m)) (hs : 2*b≤a*m) (hb : 0≤b) :
    b*k≥b*m-5*(a*m) := by omega

theorem close_GV_exponent (m k d b a : Int)
    (hk : b*k≤b*m-4*(a*m)) (hd : b*d≤a*m) (hb : 0≤b) :
    b*m+b*k+2*(b*(d-1))≤2*(b*m)-2*(a*m) := by
  have q : b*(d-1)=b*d-b := by grind
  omega

#print axioms total_at_least_uniform_trace
#print axioms trace_rank_ceiling
#print axioms exact_packing_at_composite_level
#print axioms nondivisible_packing_prime
#print axioms wrong_sidechannel_rank_assumption
#print axioms simultaneous_bad_budget
#print axioms simultaneous_net_two_errors
#print axioms intermediate_room
#print axioms table_subspace_in_same_room
#print axioms log_slack_product
#print axioms markov_exponent_rescaling
#print axioms rounded_half_distance
#print axioms rounded_hamming_distance
#print axioms quantum_first_uncorrected_fraction
#print axioms classical_first_bad_fraction
#print axioms exact_rate_cost_of_rounding
#print axioms close_GV_exponent
end Bgs.PairedPortDimensionFrontier
