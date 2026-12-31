import Lean

theorem main_nonfinal_quotient_count (m k j : Nat) (hkm : k ≤ m)
    (hjk : j ≤ k) : m-(k-j) = m-k+j := by omega

theorem final_visits_at_most_blocks (m k j f : Nat) (hm : k ≤ m)
    (hj : j ≤ k) (hf : f ≤ k-j) : m-k+j ≤ m-f := by omega

theorem physical_macro_degree_budget (p m r : Nat) (h : r*m ≤ p) :
    p < r*m → False := by omega

theorem deterministic_chain_mark_visit_count (a b c : Nat) :
    a+b+c = (a+b)+c := by omega

theorem dual_alias_scale (d L : Nat) :
    (d*L)*(d*L) = (d*d*L)*L := by ac_rfl

theorem color_partition_cardinality (d L : Nat) :
    (d*d)*((d*L)*(d*L)) = (d*d*L)*(d*d*L) := by ac_rfl

theorem pooled_two_shore_degree (a b c d : Nat) :
    (a+c)+(b+d) = (a+b)+(c+d) := by omega

theorem separate_profile_total (m₁ m₂ n₁ n₂ : Nat) (h₁ : m₁=n₁) (h₂ : m₂=n₂) :
    m₁+m₂=n₁+n₂ := by omega

#print axioms main_nonfinal_quotient_count
#print axioms final_visits_at_most_blocks
#print axioms physical_macro_degree_budget
#print axioms deterministic_chain_mark_visit_count
#print axioms dual_alias_scale
#print axioms color_partition_cardinality
#print axioms pooled_two_shore_degree
#print axioms separate_profile_total
