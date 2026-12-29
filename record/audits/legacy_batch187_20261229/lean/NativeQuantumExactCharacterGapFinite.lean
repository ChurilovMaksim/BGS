import Lean

/-! Finite algebraic kernels for TRACE-2049: ordinary-half seam exponent,
dyadic geometric budget and convex cutoff comparisons. Not a formalization
of scaled Egorov, the invariant angular measure or a quantum gap. -/
namespace Bgs.NativeQuantumExactCharacterGapFinite

/-- The extra ordinary midpoint phase upon shifting both labels by
multiples of N is an integer multiple of pi, not identically zero. -/
theorem ordinary_wrap (a b u v x N : Int) :
    2*(b+N*v)*x+(b+N*v)*(a+N*u) - (2*b*x+b*a) =
      N*(2*v*x+b*u+v*a+N*u*v) := by grind

/-- Ordinary midpoint product exponent, before residue normalization. -/
theorem ordinary_product (a b c d x : Int) :
    (2*b*x+b*a)+(2*d*(x+a)+d*c) - (2*(b+d)*x+(b+d)*(a+c)) = a*d-b*c := by grind

/-- Geometric dyadic sum after the smallest scale, or in reverse order
from the largest scale. Uniform bound independent of number of shells. -/
def geomHalf : Nat → Rat
  | 0 => 0
  | n+1 => 1 + geomHalf n / 2

theorem geomHalf_bound (n : Nat) : geomHalf n ≤ 2 := by
  induction n with
  | zero => simp [geomHalf]; grind
  | succ n ih => simp only [geomHalf]; grind

def geomQuarter : Nat → Rat
  | 0 => 0
  | n+1 => 1 + geomQuarter n / 4

theorem geomQuarter_bound (n : Nat) : geomQuarter n ≤ (4:Rat)/3 := by
  induction n with
  | zero => simp [geomQuarter]; grind
  | succ n ih => simp only [geomQuarter]; grind

/-- Neighboring-weight cancellation: after differentiating a partition
identity, an arbitrary constant weight can be subtracted. -/
theorem partition_cancel (v w c a b : Rat) (h : a+b=0) :
    v*a+w*b=(v-c)*a+(w-c)*b := by grind

/-- A fixed positive prefix of norm can be stripped without making a
small residual uncontrollably large. Squared scalar version. -/
theorem projected_loss (loss normSq lim err : Rat)
    (hn : lim ≤ normSq) (he : loss ≤ err*lim) (he0 : 0 ≤ err) :
    loss ≤ err*normSq := by
  have h := Rat.mul_le_mul_of_nonneg_left hn he0
  grind

end Bgs.NativeQuantumExactCharacterGapFinite

#print axioms Bgs.NativeQuantumExactCharacterGapFinite.ordinary_wrap
#print axioms Bgs.NativeQuantumExactCharacterGapFinite.ordinary_product
#print axioms Bgs.NativeQuantumExactCharacterGapFinite.geomHalf_bound
#print axioms Bgs.NativeQuantumExactCharacterGapFinite.geomQuarter_bound
#print axioms Bgs.NativeQuantumExactCharacterGapFinite.partition_cancel
#print axioms Bgs.NativeQuantumExactCharacterGapFinite.projected_loss
