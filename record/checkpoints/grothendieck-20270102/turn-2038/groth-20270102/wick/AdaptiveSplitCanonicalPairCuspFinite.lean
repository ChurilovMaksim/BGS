import Mathlib

-- Bounded scalar checks only; no native spectral asymptotic formalization.
example (A a b c d : ℝ) :
  2*A-(A-a+c)-(A-b+d)=a+b-c-d := by ring

example (x : ℝ) :
  256*((x-5/4)^2-(x-7/4)^2-(x-3/2))=0 := by ring

example (s h : ℝ) :
  256*((s-h)^2+(s+h)^2)/2-256*s^2=256*h^2 := by ring

example (a b c d e k : ℝ) :
  (a+b+c+d+e)*k-a*k-b*k-c*k-d*k-e*k=0 := by ring
