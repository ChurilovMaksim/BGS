import Std.Tactic

/-- Scalar phase-distance Fourier identity's polynomial comparison after clearing π. -/
theorem short_angle_quadratic (p d : Nat) (h : d≤p) :
    p*d ≤ 2*p*d-d*d := by
  have hh : d*d≤p*d := Nat.mul_le_mul_right d h
  rw [Nat.mul_assoc]
  omega

/-- The order-two centered Abel identity. -/
theorem centered_abel_two (x₁ x₂ y₁ y₂ : Int)
    (h : x₁+x₂=y₁+y₂) :
    (y₁*y₁+y₂*y₂)-(x₁*x₁+x₂*x₂)
      = (y₁-x₁)*((y₁+x₁)-(y₂+x₂)) := by
  have hh : y₂ = x₁+x₂-y₁ := by omega
  rw [hh]
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have hxy : x₁*y₁=y₁*x₁ := Int.mul_comm _ _
  have hx₂y : x₂*y₁=y₁*x₂ := Int.mul_comm _ _
  have hxx : x₂*x₁=x₁*x₂ := Int.mul_comm _ _
  omega

/-- Scalar radial chord distance versus angular plus radial discrepancy. -/
theorem microscopic_split (a b c : Int) : a-c=(a-b)+(b-c) := by omega

#print axioms short_angle_quadratic
#print axioms centered_abel_two
#print axioms microscopic_split
