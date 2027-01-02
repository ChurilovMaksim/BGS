import Std.Tactic

/-- Elementary telescoping identity behind the uniform sectorial product. -/
theorem productDeficit (a b : Int) : (1-a)+a*(1-b) = 1-a*b := by
  simp only [Int.mul_sub, Int.mul_one]
  omega

theorem occupancyPatch (inside outside q : Nat) (hi : inside ≤ q)
    (ho : outside = 0) : inside+outside ≤ q := by omega

theorem marginPair (x y r : Int) (hr : 0 < r) (hx : x < 5*r) (hy : y < 5*r) : x+y < 20*r := by omega

theorem floorPlusMargin (q x : Int) (h : x ≤ q) : x < q+1 := by omega

#print axioms productDeficit
#print axioms occupancyPatch
#print axioms marginPair
#print axioms floorPlusMargin
