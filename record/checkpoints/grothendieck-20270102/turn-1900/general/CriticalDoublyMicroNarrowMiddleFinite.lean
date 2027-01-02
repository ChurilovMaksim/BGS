import Std.Tactic

/-- The nontrivial equality in a path with nonzero end edges is one of four. -/
theorem allowed_collision (a b c d : Int)
    (hab : a ≠ b) (hcd : c ≠ d)
    (h : a=b ∨ a=c ∨ a=d ∨ b=c ∨ b=d ∨ c=d) :
    a=c ∨ a=d ∨ b=c ∨ b=d := by omega

/-- Reachability using only the two end edges of the original path. -/
inductive EndConn (a b c d : Int) : Int → Int → Prop where
  | refl (i : Int) : EndConn a b c d i i
  | left : EndConn a b c d a b
  | leftRev : EndConn a b c d b a
  | right : EndConn a b c d c d
  | rightRev : EndConn a b c d d c
  | trans {i j k : Int} : EndConn a b c d i j → EndConn a b c d j k → EndConn a b c d i k

/-- An allowed collision connects the middle endpoints without their own edge. -/
theorem middle_not_bridge (a b c d : Int)
    (hab : a ≠ b) (hcd : c ≠ d)
    (h : a=b ∨ a=c ∨ a=d ∨ b=c ∨ b=d ∨ c=d) :
    EndConn a b c d b c := by
  rcases allowed_collision a b c d hab hcd h with h | h | h | h
  · subst c; exact .leftRev
  · subst d; exact .trans .leftRev .rightRev
  · subst c; exact .refl _
  · subst d; exact .rightRev

/-- Closing the cumulative path is the exact sum of its three clocks. -/
theorem cumulative_phase (d h e : Int) : (d+h+e)-h=d+e := by omega

#print axioms allowed_collision
#print axioms middle_not_bridge
#print axioms cumulative_phase
