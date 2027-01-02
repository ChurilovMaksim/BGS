import Mathlib

-- Bounded scalar checks only; no formalization of native dynamics or matrix trace.
example (ar ai pr pi : ℝ) :
    2 * (ai * pr - ar * pi) = 2 * (ai * pr + (-ar) * pi) := by ring

example (m n a b p : ℝ) (hn : n ≠ 0) :
    2*m*(2*(a+b*p)/n^2 - 2*b*p/n^2) = 4*m*a/n^2 := by
  ring

example (m n c : ℝ) (hn : n ≠ 0) (hm : m ≠ 0) :
    (1/n^2)*(n/m)*(4*m/n^2*c)/4 = c/n^3 := by
  field_simp <;> ring

example (a b x y : ℝ) :
    (a+b+x+y)+(a+b-x-y)+(a+b+x-y)+(a+b-x+y) = 4*(a+b) := by ring
