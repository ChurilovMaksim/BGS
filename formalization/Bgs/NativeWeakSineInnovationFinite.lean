import Lean

/-! Exact finite Gram, residual and cluster-tail arithmetic; not a formalization
of Sine weak convergence or of the continuum extremal problem. -/
namespace Bgs.NativeWeakSineInnovationFinite

def residual (c : Rat) : Rat := (13+12*c+7*c*c)/24

theorem symbolFactor (u : Rat) : (1-u)*(4+u)/12 =
 7/24-u/4-(2*u*u-1)/24 := by grind

theorem optimized (c : Rat) :
 residual c-55/168=(7/24)*(c+6/7)^2 := by unfold residual; grind

theorem selfConsistentEdge : residual (-2/3)=73/216 := by unfold residual; grind

theorem selfCost (c : Rat) :
 residual c-73/216=(c+2/3)*(7*c+22/3)/24 := by unfold residual; grind

theorem finiteGram (n a b : Rat) :
 (n*b-a*a)*(n+b-2*a)=
 n*(b-a)^2+2*a*(b-a)*(n-a)+b*(n-a)^2 := by grind

theorem finiteRightSides (n a b : Rat) :
 n*(b-a)+a*(n-a)=n*b-a*a ∧
 a*(b-a)+b*(n-a)=n*b-a*a := by grind

theorem squaredTail (q M S : Nat) (hq : 2*M<q)
 (h : q*q ≤ M*S+M*q) : q*q ≤ 2*M*S := by
 have hp : 2*M*q ≤ q*q := Nat.mul_le_mul_right q (Nat.le_of_lt hq)
 rw [Nat.mul_assoc] at hp
 rw [Nat.mul_assoc]
 omega

end Bgs.NativeWeakSineInnovationFinite
