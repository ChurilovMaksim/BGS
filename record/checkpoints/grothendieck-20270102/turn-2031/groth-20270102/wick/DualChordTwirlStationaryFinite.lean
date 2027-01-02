import Mathlib

-- Elementary bounded algebra only (not the native stationary composition).
example (a b c d : ℝ) :
  (a+b+c)^2 + (a+b-c)^2 - 2*(a+b)^2 = 2*c^2 := by ring

example (x y v : ℝ) : ((x+v)+x-y-(y+v))/2=x-y := by ring

example (a b c : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) :
    (a*b/c)*(c/(a*b))=1 := by field_simp <;> ring

example (m n a b : ℝ) (hn : n ≠ 0) :
    2*m*(2*a/n^2+2*b/n^2)-4*m*b/n^2=4*m*a/n^2 := by ring
