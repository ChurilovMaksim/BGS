import Std
theorem windowContainsFull (l a b c : Nat) (hab : a ≤ b) (hbc : b ≤ c)
    (h1 : b-a ≤ 2*l) (h2 : c-b ≤ 2*l) : c ≤ a+4*l := by omega
theorem gridGap (L G H : Nat) (hG : G ≤ 64*L) (hH : H ≤ 64*L) :
    G+H ≤ 128*L := by omega
theorem gridPrefix (g t : Nat) (ht : 0 < t) (h : g*t ≤ 8*t) : g ≤ 8 := by
    exact Nat.le_of_mul_le_mul_right h ht
theorem degreeBound (l X : Nat) (h : X ≤ 10*(8*l)) : X+1 ≤ 80*l+1 := by omega
#print axioms windowContainsFull
#print axioms gridGap
#print axioms gridPrefix
#print axioms degreeBound
