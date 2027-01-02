import Std
-- Four times the determinant of sym(u v^t), with p=u1*v2 and q=u2*v1.
theorem symmetricDyadDet (p q : Int) :
    4*p*q - (p+q)*(p+q) = -(p-q)*(p-q) := by
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.neg_mul]
    rw [Int.mul_comm q p]
    rw [Int.mul_assoc 4 p q]
    omega
-- At phase exponent order j, K-degree j+2 has parity j,
-- and at feedback degree j-2 the same parity holds.
theorem terminalDegreeParity (j : Nat) :
    (j+2)%2=j%2 := by omega
theorem terminalFeedbackDegreeParity (j : Nat) (h : j≥2) :
    (j-2)%2=j%2 := by omega
-- Diagonal correction j+l odd disappears under K↦−K;
-- after excluding order 1, every positive even total degree is at least 2.
theorem positiveEvenDiagonalOrder (j l : Nat) (h : j+l>0)
    (hp : (j+l)%2=0) : j+l≥2 := by omega
#print axioms symmetricDyadDet
#print axioms terminalDegreeParity
#print axioms terminalFeedbackDegreeParity
#print axioms positiveEvenDiagonalOrder
