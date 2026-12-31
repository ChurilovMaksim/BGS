import Lean

theorem word_probability_denominator_count (q m : Nat) : q^m * q = q^(m+1) := by rw [Nat.pow_succ]

theorem loop_history_degree_append (d₁ d₂ d₃ : Nat) : d₁+(d₂+d₃)=(d₁+d₂)+d₃ := by omega

theorem joint_macro_color_grade (m₁ m₂ p₁ p₂ r : Nat)
    (h₁ : r*m₁≤p₁) (h₂ : r*m₂≤p₂) : r*(m₁+m₂)≤p₁+p₂ := by
  rw [Nat.mul_add]; omega

theorem conjugate_laurent_degree_cancel (a b c d : Int) (h₁ : a=b) (h₂ : c=d) : (a+c)-(b+d)=0 := by omega

theorem grouped_trace_degree_invariant (m p r : Nat) (h : r*m≤p) (hr : 0<r) : m≤p := by
  have hr' : 1≤r := by omega
  have hm := Nat.mul_le_mul_right m hr'
  simp at hm
  exact Nat.le_trans hm h

#print axioms word_probability_denominator_count
#print axioms loop_history_degree_append
#print axioms joint_macro_color_grade
#print axioms conjugate_laurent_degree_cancel
#print axioms grouped_trace_degree_invariant
