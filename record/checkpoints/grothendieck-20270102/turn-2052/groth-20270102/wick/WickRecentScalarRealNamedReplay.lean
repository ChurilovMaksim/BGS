import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Fresh named real companion retaining all original statements and proofs, but narrow imports. -/


-- Bounded scalar checks only; no formalization of native dynamics or matrix trace.
theorem wick_real_1_1 (ar ai pr pi : ℝ) :
    2 * (ai * pr - ar * pi) = 2 * (ai * pr + (-ar) * pi) := by ring

theorem wick_real_1_2 (m n a b p : ℝ) (hn : n ≠ 0) :
    2*m*(2*(a+b*p)/n^2 - 2*b*p/n^2) = 4*m*a/n^2 := by
  ring

theorem wick_real_1_3 (m n c : ℝ) (hn : n ≠ 0) (hm : m ≠ 0) :
    (1/n^2)*(n/m)*(4*m/n^2*c)/4 = c/n^3 := by
  field_simp <;> ring

theorem wick_real_1_4 (a b x y : ℝ) :
    (a+b+x+y)+(a+b-x-y)+(a+b+x-y)+(a+b-x+y) = 4*(a+b) := by ring



-- Elementary bounded algebra only (not the native stationary composition).
theorem wick_real_2_1 (a b c d : ℝ) :
  (a+b+c)^2 + (a+b-c)^2 - 2*(a+b)^2 = 2*c^2 := by ring

theorem wick_real_2_2 (x y v : ℝ) : ((x+v)+x-y-(y+v))/2=x-y := by ring

theorem wick_real_2_3 (a b c : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    (a*b/c)*(c/(a*b))=1 := by field_simp <;> ring

theorem wick_real_2_4 (m n a b : ℝ) (hn : n ≠ 0) :
    2*m*(2*a/n^2+2*b/n^2)-4*m*b/n^2=4*m*a/n^2 := by ring



-- Bounded scalar checks only (not spectral asymptotics).
theorem wick_real_3_1 (A a b c d : ℝ) :
  2*A-(A-a+c)-(A-b+d)=a+b-c-d := by ring

theorem wick_real_3_2 (p q n : ℝ) : 2*p*q-(n*p+n*p)=2*p*q-2*n*p := by ring

theorem wick_real_3_3 (A B C : ℝ) : ((A+B+C)+(A-B+C))/2=A+C := by ring



-- Bounded scalar checks only; no native spectral asymptotic formalization.
theorem wick_real_4_1 (A a b c d : ℝ) :
  2*A-(A-a+c)-(A-b+d)=a+b-c-d := by ring

theorem wick_real_4_2 (x : ℝ) :
  256*((x-5/4)^2-(x-7/4)^2-(x-3/2))=0 := by ring

theorem wick_real_4_3 (s h : ℝ) :
  256*((s-h)^2+(s+h)^2)/2-256*s^2=256*h^2 := by ring

theorem wick_real_4_4 (a b c d e k : ℝ) :
  (a+b+c+d+e)*k-a*k-b*k-c*k-d*k-e*k=0 := by ring

#print axioms wick_real_1_1
#print axioms wick_real_1_2
#print axioms wick_real_1_3
#print axioms wick_real_1_4
#print axioms wick_real_2_1
#print axioms wick_real_2_2
#print axioms wick_real_2_3
#print axioms wick_real_2_4
#print axioms wick_real_3_1
#print axioms wick_real_3_2
#print axioms wick_real_3_3
#print axioms wick_real_4_1
#print axioms wick_real_4_2
#print axioms wick_real_4_3
#print axioms wick_real_4_4
