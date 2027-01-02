import Std
-- Exact finite arithmetic of cyclic gaps, including the seam.
theorem cyclicGapTwo (a b L : Nat) (hab : a ≤ b) (hb : b ≤ L) :
    (b-a)+(L-b+a)=L := by omega
theorem cyclicGapThree (a b c L : Nat) (hab : a ≤ b) (hbc : b ≤ c) (hc : c ≤ L) :
    (b-a)+(c-b)+(L-c+a)=L := by omega
theorem firstSuccessTrunc (g K : Nat) :
    (if g ≤ K then g else K) = min g K := by
  split <;> omega
theorem residualCountFloor (q k u : Nat) (hk : k+k ≤ q) (hu : q ≤ u) :
    q ≤ (u-k)+(u-k) := by omega
theorem residualSuccessFloor (m n b : Nat) (h : b*m+b*m ≤ n) :
    n ≤ (n-b*m)+(n-b*m) := by omega
#print axioms cyclicGapTwo
#print axioms cyclicGapThree
#print axioms firstSuccessTrunc
#print axioms residualCountFloor
#print axioms residualSuccessFloor
