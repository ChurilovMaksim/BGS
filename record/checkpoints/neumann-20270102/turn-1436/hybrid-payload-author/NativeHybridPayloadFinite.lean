import Std
/-! Exact finite cardinal, Gram, preservation, and recovery-expansion kernels.
These do not formalize the analytic physical mixing or the outer coding theorem. -/
namespace Bgs.NativeHybridPayload

theorem square_polar_price (s : Int) :
    (1-s*s)*(1-s*s)-(1-s)*(1-s) = (1-s)*(1-s)*s*(s+2) := by grind

theorem off_diagonal_gram_identity (u v : Int) :
    2*(u*u+v*v)-(u-v)*(u-v)=(u+v)*(u+v) := by grind

theorem powers_summed (s g pin gram : Nat)
    (hp : pin ≤ s*g) (hg : gram ≤ 5*s*s*g) (hs : 1 ≤ s) :
    pin+gram ≤ 6*s*s*g := by
  have H := Nat.mul_le_mul_right (s*g) hs
  calc
    pin+gram ≤ s*g+5*s*s*g := Nat.add_le_add hp hg
    _ ≤ s*(s*g)+5*s*s*g := by simpa using Nat.add_le_add_right H (5*s*s*g)
    _ = _ := by grind

theorem expurgation_cost_means (s t b : Nat)
    (h : 2*t > s) (h0 : 0 < b) : s*b < 2*t*b := by
  exact Nat.mul_lt_mul_of_pos_right h h0

theorem complete_frame_rank (s q n : Nat) (h : (s+1)*q ≤ n) :
    s*q ≤ n-q := by
  have e : (s+1)*q=s*q+q := by grind
  omega

theorem disjoint_output_excludes_alias (p q d : Int) (hp : 2*p>d)
    (hq : 2*q>d) (h : p+q≤d) : False := by omega

theorem capped_joint_error (a b u s : Nat)
    (h : a ≤ b+u) (h' : s ≤ u) : a+s ≤ b+2*u := by omega

theorem classical_hamming_rounding (m : Nat) :
    m ≤ 16*((max 1 ((m+7)/8)+1)/2) := by omega

theorem outer_logical_dimension_floor (m : Nat) :
    m ≤ 8*(max 1 (m/4)) := by omega

theorem first_uncorrected_fraction (m : Nat) :
    m ≤ 32*((max 1 (m/8)-1)/2+1) := by omega

theorem first_full_quantum_dimension (m : Nat) (hm : 1 ≤ m) :
    max 1 (m/4) ≤ m := by omega

theorem finite_GV_exponent_budget (m k d : Nat) (hk : 4*k ≤ m)
    (hd : 8*(d-1) ≤ m) : 4*(m+k+2*(d-1))+m ≤ 7*m := by omega

theorem small_empty_distance (m : Nat) (h : m<16) :
    max 1 (m/8)=1 := by omega

/-- Inclusion/exclusion on a Boolean cube of local correction maps, in one additive coordinate. -/
def cubeDifference : Nat → (List Bool → Int) → Int
  | 0, f => f []
  | n+1, f => cubeDifference n (fun xs => f (true::xs)) -
                cubeDifference n (fun xs => f (false::xs))

theorem empty_difference_preserves (c : Int) :
    cubeDifference 0 (fun _ => c)=c := rfl

theorem positive_order_constant_cancels (n : Nat) (c : Int) :
    cubeDifference (n+1) (fun _ => c)=0 := by
  simp [cubeDifference]

theorem true_two_coordinate_difference (f : List Bool → Int) :
    cubeDifference 2 f = f [true,true]-f [true,false]-f [false,true]+f [false,false] := by
  simp [cubeDifference]
  omega

theorem swapped_physical_endpoints_strict : (3:Int)-(-4) ≠ (-4)-3 := by decide

#print axioms square_polar_price
#print axioms off_diagonal_gram_identity
#print axioms powers_summed
#print axioms expurgation_cost_means
#print axioms complete_frame_rank
#print axioms disjoint_output_excludes_alias
#print axioms capped_joint_error
#print axioms classical_hamming_rounding
#print axioms outer_logical_dimension_floor
#print axioms first_uncorrected_fraction
#print axioms first_full_quantum_dimension
#print axioms finite_GV_exponent_budget
#print axioms small_empty_distance
#print axioms empty_difference_preserves
#print axioms positive_order_constant_cancels
#print axioms true_two_coordinate_difference
#print axioms swapped_physical_endpoints_strict
end Bgs.NativeHybridPayload
