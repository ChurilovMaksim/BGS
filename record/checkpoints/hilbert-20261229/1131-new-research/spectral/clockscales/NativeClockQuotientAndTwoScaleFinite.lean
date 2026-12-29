import Lean
/-! Finite algebraic margins only, not a formalization of an LDP, Brownian convergence or Poisson sampling. -/
namespace Bgs.ClockQuotientScales

/-- The measured difference of affine-related clocks is the original labelled angle. -/
theorem trueQuotient (x d : Int) : (d+1)*x-d*x=x := by grind

/-- Two masses at least ninety percent force their intersection to exceed a twenty-percent cap. -/
theorem farFromTwoLarge (N A B both cap : Nat) (Npos : 0<N) (hA : 9*N≤10*A)
 (hB : 9*N≤10*B) (hlo : A+B≤N+both) (hcap : 5*cap≤N) : cap<both := by omega

/-- One rare row replacement changes every unnormalized cumulative count by at most one. -/
theorem rowReplacement (common : Nat) (a b : Nat) (ha : a≤1) (hb : b≤1) :
  common+a≤common+b+1 ∧ common+b≤common+a+1 := by omega

/-- For the scalar two-cell table both row and column margins are respected when moving around a rectangle. -/
theorem tableMargins (a b c d t : Int) :
 (a+t)+(b-t)=a+b ∧ (c-t)+(d+t)=c+d ∧ (a+t)+(c-t)=a+c ∧ (b-t)+(d+t)=b+d := by omega

/-- Dyadic fourth moment control leaves a summable scale power after union over the dyadic mesh. -/
theorem dyadicBudget (k : Nat) : 2^(2*k)=2^k*2^k := by
 have h : 2*k=k+k := by omega
 rw [h,Nat.pow_add]
end Bgs.ClockQuotientScales
#print axioms Bgs.ClockQuotientScales.trueQuotient
#print axioms Bgs.ClockQuotientScales.farFromTwoLarge
#print axioms Bgs.ClockQuotientScales.rowReplacement
#print axioms Bgs.ClockQuotientScales.tableMargins
#print axioms Bgs.ClockQuotientScales.dyadicBudget
