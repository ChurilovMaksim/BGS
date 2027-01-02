import Std.Tactic

/-- A common vertex of the two end paths connects their middle endpoints
    without the middle edge, by transitivity of reachability. -/
theorem common_vertex_not_bridge {V : Type} (R : V → V → Prop)
    (trans : ∀ {i j k}, R i j → R j k → R i k)
    (left right common : V) (hl : R left common) (hr : R common right) :
    R left right := trans hl hr

/-- Exact exponent accounting for the middle non-tree small coefficient. -/
theorem narrow_middle_exponent (p q r : Int) :
    r+(p+q+1-r)-(p+q)=1 := by omega

/-- The factorized leading centered mixed term cancels, integer control. -/
theorem centered_product_cancel (c m : Int) :
    c*m*m-m*(c*m)-m*(c*m)+m*m*c=0 := by
  have h1 : m*(c*m)=c*m*m := by
    rw [Int.mul_comm m (c*m), Int.mul_assoc]
  have h2 : m*m*c=c*m*m := by rw [Int.mul_comm (m*m) c, Int.mul_assoc]
  rw [h1,h2]
  omega

#print axioms common_vertex_not_bridge
#print axioms narrow_middle_exponent
#print axioms centered_product_cancel
