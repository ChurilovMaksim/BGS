import Std.Tactic
theorem aligned_three_entry (b0 b1 b2 b3 : Int) :
  (b0-b1)+(b1-b2)+(b2-b3)=b0-b3 := by grind
theorem clean_gap_order (m n a b t1 t2 : Int) :
  (m+b-a+t2-t1)-b=m-a+t2-t1 ∧
  (n+a-b+t1-t2)-a=n-b+t1-t2 := by grind
theorem two_compressed_defects (a b c d : Int) :
  (a-b)+(b-c)+(c-d)=a-d := by grind
#print axioms aligned_three_entry
#print axioms clean_gap_order
#print axioms two_compressed_defects
