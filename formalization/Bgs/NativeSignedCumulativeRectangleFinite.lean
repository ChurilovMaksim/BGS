import Lean

namespace NativeSignedCumulativeRectangleFinite

theorem finiteCornerSum (a b c d e f g h : Int) :
    (a-b-c+d)+(b-e-d+f)+(c-d-g+h) = a-e-g+f+h-d := by omega

theorem dyadicPrefixTwoByTwo (a b c d A B C D : Int) :
    A*a+B*b+C*c+D*d =
      (A-B-C+D)*a+(B-D)*(a+b)+(C-D)*(a+c)+D*(a+b+c+d) := by
  simp only [Int.sub_mul, Int.mul_add, Int.add_mul]
  omega

end NativeSignedCumulativeRectangleFinite
