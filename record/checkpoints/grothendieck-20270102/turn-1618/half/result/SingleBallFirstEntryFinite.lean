import Std
-- Finite telescoping identity at the scalar level for arbitrary rational gates.
theorem firstHitTwo (a b : Int) :
    1-(1-a)*(1-b)=a+(1-a)*b := by
   simp only [Int.sub_mul, Int.mul_sub]
   omega
theorem firstHitThree (a b c : Int) :
    1-(1-a)*(1-b)*(1-c)=a+(1-a)*b+(1-a)*(1-b)*c := by
   simp only [Int.sub_mul, Int.mul_sub]
   omega
#print axioms firstHitTwo
#print axioms firstHitThree
