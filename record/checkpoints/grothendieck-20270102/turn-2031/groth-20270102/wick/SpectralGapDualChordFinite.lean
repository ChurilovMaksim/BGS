import Mathlib

-- Bounded scalar checks only (not spectral asymptotics).
example (A a b c d : ℝ) :
  2*A-(A-a+c)-(A-b+d)=a+b-c-d := by ring

example (p q n : ℝ) : 2*p*q-(n*p+n*p)=2*p*q-2*n*p := by ring

example (A B C : ℝ) : ((A+B+C)+(A-B+C))/2=A+C := by ring
