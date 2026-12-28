import Std
import Std.Tactic

/-! Finite algebraic guards for the extremal W6 information barrier.
Analytic Fejér bounds, the cluster correction theorem, primitive rephasing,
and the physical BGS problem are NOT formalized in this file. -/
namespace Bgs.W6ClusterExtremalFinite

/-- A grid of size larger than twice the signed support cannot identify two
supported exponents (the common translation by D only changes the residue). -/
theorem gridAliasNoCollision (D M m k : Int) (hm : -D ≤ m) (hm' : m ≤ D)
    (hk : -D ≤ k) (hk' : k ≤ D) (hM : 2*D < M)
    (h : (m+D)%M=(k+D)%M) : m=k := by
  have hm0 : 0 ≤ m+D := by omega
  have hmM : m+D < M := by omega
  have hk0 : 0 ≤ k+D := by omega
  have hkM : k+D < M := by omega
  rw [Int.emod_eq_of_lt hm0 hmM, Int.emod_eq_of_lt hk0 hkM] at h
  omega

/-- The nonnegative Fejér diagonal and Cauchy mass inequality imply the
stated lower bound after subtracting the zero clock, in the finite
cluster model's notation. -/
theorem diagonalEnergyLower (N M S E : Rat) (hS : 0 ≤ S)
    (hC : N^2 ≤ M*S) (hF : (2*M+1)*S ≤ N^2+2*E) :
    N^2 ≤ 2*E := by
  have hc : 2*N^2 ≤ 2*(M*S) := Rat.mul_le_mul_of_nonneg_left hC (by decide)
  have he : (2*M+1)*S = 2*(M*S)+S := by grind
  rw [he] at hF
  grind

/-- Off-diagonal row-sum majorization is bilinear in nonnegative masses;
this pointwise square inequality is the algebraic step. -/
theorem pairMassMajorization (a b : Rat) : 2*a*b ≤ a^2+b^2 := by
  rcases (Rat.le_total : a ≤ b ∨ b ≤ a) with h | h
  · have hh : 0 ≤ b-a := by grind
    have hs := Rat.mul_nonneg hh hh
    grind
  · have hh : 0 ≤ a-b := by grind
    have hs := Rat.mul_nonneg hh hh
    grind

#print axioms gridAliasNoCollision
#print axioms diagonalEnergyLower
#print axioms pairMassMajorization

end Bgs.W6ClusterExtremalFinite
