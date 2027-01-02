import Std.Tactic

/-- The arithmetic content of the exact signed unit transfer. -/
theorem transferDelta (a b : Int) : (a-1)*(a-1)+(b+1)*(b+1) - (a*a+b*b) = 2*(b-a+1) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_one, Int.one_mul]
  omega

theorem squareOptimalLocal (a b : Int)
    (h : a*a+b*b ≤ (a-1)*(a-1)+(b+1)*(b+1)) : a ≤ b+1 := by
  have hd := transferDelta a b
  omega

/-- Any marginal of a discrete convex cost along a donor path is dominated. -/
theorem marginalOrdering (g : Nat → Int) (hm : ∀ i j, i ≤ j → g i ≤ g j)
    (a b i j : Nat) (hab : a ≤ b+1) (hi : i ≤ a) (hj : b+1 ≤ j) : g i ≤ g j := by
  exact hm i j (by omega)

/-- The cut lower bound with capacity accounting. -/
theorem cutLower (n y cap out inn k excess : Int)
    (hbal : y = n + inn - out) (hout : out ≤ cap) (hin : 0 ≤ inn)
    (hex : y-k ≤ excess) : n-k-cap ≤ excess := by omega

/-- Keeping unused source flow creates a legal bin count, and its excess is bounded. -/
theorem keepUnused (n u v di doo K : Int) (hbal : n-u+di = v+doo)
    (hv : 0 ≤ v) (hu : 0 ≤ u) (hK : v ≤ K) :
    n+di-doo = v+u ∧ 0 ≤ n+di-doo ∧ n+di-doo-K ≤ u := by omega

#print axioms transferDelta
#print axioms squareOptimalLocal
#print axioms marginalOrdering
#print axioms cutLower
#print axioms keepUnused
