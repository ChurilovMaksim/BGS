import Lean

theorem pooled_transition_degree (aa ab ba bb : Nat) :
  (aa+ab)+(ba+bb) = (aa+ba)+(ab+bb) := by omega

theorem two_color_balance (aa ab ba : Nat) (h : aa+ab=aa+ba) : ab=ba := by omega

theorem directed_cycle_degree (q k : Nat) : q*k=k*q := Nat.mul_comm q k

theorem soft_augmentation_degree (m n a b : Nat) (hm : m=a+b) (hn : n=m) : n=a+b := by omega

theorem dual_frequency_alias_arithmetic (M d N k : Nat) (h : N=M*d) : N*k=M*(d*k) := by rw [h]; ac_rfl

theorem kronecker_dimension_arithmetic (q N s : Nat) : s*(q*N)=(s*q)*N := by ac_rfl

#print axioms pooled_transition_degree
#print axioms two_color_balance
#print axioms directed_cycle_degree
#print axioms soft_augmentation_degree
#print axioms dual_frequency_alias_arithmetic
#print axioms kronecker_dimension_arithmetic
