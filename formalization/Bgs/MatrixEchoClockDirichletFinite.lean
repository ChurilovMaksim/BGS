import Std
import Std.Tactic

/-! Finite algebra of the two-energy echo identities and actual stationary
rank law. Analytic circle winding, cyclicity and asymptotic tail
bounds are not claimed formalized. -/
namespace Bgs.MatrixEchoClockDirichlet

theorem exactFullCoincidence (N k : Rat) (h : N≠0) :
  k*(N*N)/N=k*N := by grind

theorem subsetDark (N b : Int) : N*N-(N-b)=N*N-N+b := by grind

theorem oneShoreMean (N k r : Rat) (h : N≠0) (hr : r≠0) :
  k*N*N/(r*N)=k*N/r := by grind

theorem cyclicTrace2x (a b c d e f g h : Rat) :
  (a*e+b*g)+(c*f+d*h)=(e*a+f*c)+(g*b+h*d) := by grind

theorem diagonalDirichlet (d k : Rat) (h : k≠0) :
  (1/k)^2*(k*d)=d/k := by grind

theorem logProjectionSplit (b d p q : Rat) : b*p+d*q-(b*p)=d*q := by grind

theorem harmonicTailStep (k : Rat) (h : k>0) :
  1/k-1/(k+1)=1/(k*(k+1)) := by grind

theorem fejerMinmaxArithmetic (T v : Rat) :
  (1+v)/T=1/T+v/T := by grind

theorem gaussFlatComparator (m : Nat) (h : m≥1) : 2*m≤3^m := by
  induction m with
  | zero => omega
  | succ k ih =>
    by_cases hk : k≥1
    · have h2 := ih hk
      simp [Nat.pow_succ]; omega
    · have hk0 : k=0 := by omega
      simp [hk0]

#print axioms exactFullCoincidence
#print axioms diagonalDirichlet
#print axioms gaussFlatComparator
end Bgs.MatrixEchoClockDirichlet
