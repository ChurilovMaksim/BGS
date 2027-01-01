import Std
import Std.Tactic

/-! Finite algebra of the exact matrix-log intensity identity, Haar
stationary Gram constants and contact-weight compactization. Analytic
matrix Poisson and Hardy conservation are written, not Lean-formalized. -/
namespace Bgs.MatrixScatteringConservation

theorem twoChannelDefect (a b : Rat) :
  2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind

theorem threeChannelDefect (a b c : Rat) :
  3*(a^2+b^2+c^2)-(a+b+c)^2=(a-b)^2+(a-c)^2+(b-c)^2 := by grind

theorem blockTraceSplit (a b c d : Rat) :
  a^2+d^2+b^2+c^2=((a+d)^2)/2+(((a-d)^2)/2+b^2+c^2) := by grind

/-- The conditional sphere second moment numerator of intensity overlaps. -/
theorem conditionalSphereSquare (s2 s3 : Rat) :
  (1-s2)^2+(s2-2*s3+s2^2)=1-s2-2*s3+2*s2^2 := by grind

/-- Exact Dirichlet moment variance after a common denominator. -/
theorem rowVarianceNumerator (n : Int) :
  4*(n+5)*(n+1)-4*(n+2)*(n+3)=4*(n-1) := by grind

/-- E Tr B_c^2 arithmetic, after common denominator. -/
theorem gramSquareNumerator (n : Int) :
   4*(n+5)*(n+2)-2*(n+2)*(n+3)-12*(n+3)=2*(n-1)*(n+4) := by grind


/-- Mean off-diagonal entry centered against the stationary row average. -/
theorem offDiagonalCenter (d h n : Rat) (h1 : n≠0) (h2 : n-1≠0) :
    (d-h)/(n-1)-d/n = (d/n-h)/(n-1) := by grind

/-- Removing the complete first-arrival log restores the exact clock factor. -/
theorem compactWeight (m n a w : Rat) (hm : m≠0) (hn : n≠0) :
   (a/m)*(m/n)*w/n = a*w/(n*n) := by grind

theorem stationarityMassWitness : (3:Rat)/4-1/4=1/2 ∧
   ((1:Rat)/2)^2/16=1/64 := by grind

#print axioms threeChannelDefect
#print axioms gramSquareNumerator
#print axioms compactWeight
end Bgs.MatrixScatteringConservation
