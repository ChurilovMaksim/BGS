import Lean

/-! Exact signed-product parity projection for any finite list of integer
weights, a finite constituent of the balanced square-root sewing polynomial.
No analytic limit, physical relative estimate or Hultman count is asserted. -/
namespace NativeBalancedCyclicParityProductFinite

def evenOdd : List Int → Int × Int
  | [] => (1,0)
  | a::w => let e := (evenOdd w).1; let o := (evenOdd w).2
            (e+a*o,o+a*e)

def plusProduct : List Int → Int
  | [] => 1
  | a::w => (1+a)*plusProduct w

def minusProduct : List Int → Int
  | [] => 1
  | a::w => (1-a)*minusProduct w

theorem plusProjection (w : List Int) : plusProduct w = (evenOdd w).1+(evenOdd w).2 := by
  induction w with
  | nil => decide
  | cons a w ih =>
    simp only [plusProduct, evenOdd, ih, Int.add_mul, Int.mul_add, Int.one_mul]
    omega

theorem minusProjection (w : List Int) : minusProduct w = (evenOdd w).1-(evenOdd w).2 := by
  induction w with
  | nil => decide
  | cons a w ih =>
    simp only [minusProduct, evenOdd, ih, Int.sub_mul, Int.mul_sub, Int.one_mul]
    omega

theorem oddProjection (w : List Int) : plusProduct w - minusProduct w = 2*(evenOdd w).2 := by
  rw [plusProjection,minusProjection];omega

end NativeBalancedCyclicParityProductFinite
