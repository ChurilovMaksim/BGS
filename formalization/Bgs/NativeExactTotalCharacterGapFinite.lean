import Std
/-! Scoped centered-grid alias and finite projector loss kernels.
The smooth classical operator gap, Egorov and capped-log argument are
proved in the mathematical file and are not axiomatized here. -/
namespace Bgs.NativeExactTotalCharacterGapFinite

/-- A nonzero alias of a centered representative is at least half the
corresponding lattice winding. This gives the uniform Sobolev tail. -/
theorem aliasPositive (N w k : Int) (hN: 0<N)
    (hw : -N≤2*w) (hk : 0<k) :
    N*k≤2*(w+N*k) := by
  have hn : (1:Int)≤k := by omega
  have hp := Int.mul_le_mul_of_nonneg_left hn (show 0≤N by omega)
  simp at hp
  have hi : N*k+N*k=2*(N*k) := by omega
  grind

theorem aliasNegative (N w k : Int) (hN : 0<N)
    (hw : 2*w≤N) (hk : k<0) :
    N*(-k)≤ -2*(w+N*k) := by
  have hh : -N≤2*(-w) := by omega
  have hp := aliasPositive N (-w) (-k) hN hh (by omega)
  rw [Int.mul_neg] at hp ⊢
  omega

/-- Under a common total character condition the last two-dimensional Weyl
label is uniquely forced by all the other tensor labels. -/
theorem lastLabel (w a c d : Int)
    (hx : a+c=w) (hy : a+d=w) : c=d := by omega

/-- Algebraic positive two-block quadratic inequality after squaring
the elementary bound on cross terms. No matrix spectral theory is assumed. -/
theorem twoBlock (a b k : Int) (hk : 0≤k) :
    2*k*a*b ≤ k*(a^2+b^2) := by
  have hp := Int.mul_nonneg hk (Int.sq_nonneg (a-b))
  grind

/-- The diagonal root-of-unity projector only sees a nonzero multiple of
N when it is a genuine alias, rather than a bounded unrelated index. -/
theorem centeredNoAlias (N a b k : Int) (hN : 0<N)
    (ha : -N<2*a ∧ 2*a<N) (hb : -N<2*b ∧ 2*b<N)
    (h : a-b=N*k) : a=b := by
  by_cases hk : k=0
  · simp [hk] at h; omega
  · by_cases hp : 0<k
    · have h₁ : (1:Int)≤k := by omega
      have hh := Int.mul_le_mul_of_nonneg_left h₁ (show 0≤N by omega)
      simp at hh; omega
    · have h₁ : k≤(-1:Int) := by omega
      have hh := Int.mul_le_mul_of_nonneg_left h₁ (show 0≤N by omega)
      simp at hh; omega

end Bgs.NativeExactTotalCharacterGapFinite
#print axioms Bgs.NativeExactTotalCharacterGapFinite.aliasPositive
#print axioms Bgs.NativeExactTotalCharacterGapFinite.aliasNegative
#print axioms Bgs.NativeExactTotalCharacterGapFinite.twoBlock
#print axioms Bgs.NativeExactTotalCharacterGapFinite.centeredNoAlias
