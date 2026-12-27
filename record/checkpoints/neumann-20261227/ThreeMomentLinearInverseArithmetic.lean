import Std
/-! Exact scalar and parity guards for the three-moment linear
inverse. The general real-Hilbert rank-one estimate and the quantum
probe/tensor-operator argument are mathematical proofs, not encoded. -/
namespace Bgs.ThreeMomentLinearInverse

theorem parity_product (a b c : Bool) (h : (a ^^ b) ^^ c = false) :
    c = (a ^^ b) := by
  cases a <;> cases b <;> cases c <;> simp_all

theorem native_inverse_constant :
    (1+6*1000 + 10*(1+6*10^2*1000)*1000^3 : Nat) < 7*10^15 := by decide

theorem native_probe_error_constant :
    (3*700^2*10*6 : Nat) < 9*10^7 := by decide

theorem native_absorption :
    (2*21*(7*10^15)*10^2*(9*10^7) : Nat) < 10^80 := by decide

theorem degree_one_tensor_factor :
    ((2^1-1)^2*2^1 : Nat) ≤ 16^1 := by decide
theorem degree_two_tensor_factor :
    ((2^2-1)^2*2^2 : Nat) ≤ 16^2 := by decide
theorem degree_three_tensor_factor :
    ((2^3-1)^2*2^3 : Nat) ≤ 16^3 := by decide

end Bgs.ThreeMomentLinearInverse
#print axioms Bgs.ThreeMomentLinearInverse.parity_product
#print axioms Bgs.ThreeMomentLinearInverse.native_inverse_constant
#print axioms Bgs.ThreeMomentLinearInverse.native_probe_error_constant
#print axioms Bgs.ThreeMomentLinearInverse.native_absorption
#print axioms Bgs.ThreeMomentLinearInverse.degree_three_tensor_factor

