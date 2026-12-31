import Lean

theorem monotone_two_height_bracket (F : Nat → Nat) (lo hi root level : Nat)
    (mono : ∀ a b, a ≤ b → F b ≤ F a)
    (hlo : level < F lo) (hhi : F hi < level) (heq : F root = level) :
    lo < root ∧ root < hi := by
  constructor
  · by_cases hh : root ≤ lo
    · have h := mono root lo hh
      omega
    · omega
  · by_cases hh : hi ≤ root
    · have h := mono hi root hh
      omega
    · omega

theorem target_bad_budget (a b union target : Nat)
    (hu : union ≤ a+b) (ht : target ≤ 2*union) :
    target ≤ 2*a+2*b := by omega

theorem symmetric_height_order (t e : Nat) (h : e ≤ t) :
    t-e ≤ t ∧ t ≤ t+e := by omega

theorem two_height_normalized_clock (t n h : Nat) (h1 : n*t = 2*h) :
    n*t = h+h := by omega

theorem joint_time_age (N s : Nat) (h : 0 < N) : 0 < N*(s+1) := by
  exact Nat.mul_pos h (by omega)

#print axioms monotone_two_height_bracket
#print axioms target_bad_budget
#print axioms symmetric_height_order
#print axioms two_height_normalized_clock
#print axioms joint_time_age
