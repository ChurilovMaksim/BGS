import Std.Tactic

/-- Scalar cleared version of the even-period reindexing identity. -/
theorem even_mesh_reindex_scalar (s si : Int) (h : s*si=1) :
    s*(s-si)=s*s-1 := by rw [Int.mul_sub,h]

/-- A pointwise drift lower bound over a closed three-step cycle forces reset. -/
theorem closed_cycle_reset_three
    (b0 b1 b2 a0 a1 a2 eps : Int)
    (h0 : b1-b0≥a0-eps) (h1 : b2-b1≥a1-eps)
    (h2 : b0-b2≥a2-eps) (ha1 : a1≥0) (ha2 : a2≥0) :
    3*eps≥a0 := by omega

/-- A general total-cycle inequality with one positive plateau visit. -/
theorem cycle_total_reset (total m eps c : Int)
    (h1 : total≤m*eps) (h2 : total≥c) :
    m*eps≥c := by omega

#print axioms even_mesh_reindex_scalar
#print axioms closed_cycle_reset_three
#print axioms cycle_total_reset
