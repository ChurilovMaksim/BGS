import Std
/-! Proof kernels for ed7307bc. The analytic input LW, native simplicity and the functional
identity theorem are explicitly NOT formalized in this core-only file. -/
namespace NativeBunchedFinite

theorem positiveDifferenceDecomposition (a b d : Int) :
   (d*b+b*b)-(d*a+a*a)=d*(b-a)+(b-a)*(b+a) := by grind

theorem pairDeterminedBySumDifference (a b c d : Int) (h : b-a=d-c) (s : b+a=d+c) :
  a=c ∧ b=d := by omega

theorem integerSeparatedBands (w c d u v : Int) 
    (h : 2*w < d-c) (hu : u ≤ w) (hv : -w ≤ v) : c+u < d+v := by omega

theorem zeroBandIsolation (w d u v : Int) 
    (h : 2*w < d) (hu : u ≤ w) (hv : -w ≤ v) : u < d+v := by omega

theorem noTagVanishingCoefficient (a : Int) (hi : a ≤ 1) : a - 2 ≠ 0 := by omega


theorem decodeCarrierRadix (k r d : Int) (hr : 0 ≤ r) (hlt : r<d) :
    (d*k+r)/d=k ∧ (d*k+r)%d=r := by
  have hd : d≠0 := by omega
  constructor
  · rw [Int.mul_add_ediv_left _ _ hd, Int.ediv_eq_zero_of_lt hr hlt, Int.add_zero]
  · rw [Int.mul_add_emod_self_left, Int.emod_eq_of_lt hr hlt]

theorem fullOrderedCarrierInjection
  (D a b c d : Int) (hab : a<b)
  (r₁ : 0≤(b-a)*(b+a)) (s₁ : (b-a)*(b+a)<D)
  (r₂ : 0≤(d-c)*(d+c)) (s₂ : (d-c)*(d+c)<D)
  (he : (D*b+b*b)-(D*a+a*a)=(D*d+d*d)-(D*c+c*c)) : a=c ∧ b=d := by
  rw [positiveDifferenceDecomposition, positiveDifferenceDecomposition] at he
  obtain ⟨k₁,p₁⟩ := decodeCarrierRadix (b-a) ((b-a)*(b+a)) D r₁ s₁
  obtain ⟨k₂,p₂⟩ := decodeCarrierRadix (d-c) ((d-c)*(d+c)) D r₂ s₂
  rw [he,k₂] at k₁
  rw [he,p₂, k₁] at p₁
  have hz : (d-c)*((b+a)-(d+c))=0 := by grind
  have hc := Int.mul_eq_zero.mp hz
  omega

def offsets (n d : Nat) : List Nat :=
    (List.range n).flatMap fun b => (List.range b).map fun a => (d*b+b*b)-(d*a+a*a)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 600000 in
theorem eightCarrierDistinct : (offsets 8 65).Nodup := by decide

theorem eightCarrierCardinality : (offsets 8 65).length = 28 := by decide

def bandRadius (m r : Nat) : Nat := m*r
theorem floorIntegerMargin (m r : Nat) : 2 * bandRadius m r < (2*m*r+1) := by
   unfold bandRadius
   grind

theorem relativeRankOneDiscriminant (n s : Int) :
  n*(s*s-2*s+n)-(n-1)*(s*s)=(s-n)^2 := by grind

theorem signedQuadraturesDetermine (u v p q : Int) (s : u+v=p+q) (h : u-v=p-q) :
  u=p ∧ v=q := by omega

theorem positiveNegativeClockCoprime (m : Int) : (m+1)-m=1 := by omega

#print axioms positiveDifferenceDecomposition
#print axioms pairDeterminedBySumDifference
#print axioms integerSeparatedBands
#print axioms zeroBandIsolation
#print axioms noTagVanishingCoefficient
#print axioms decodeCarrierRadix
#print axioms fullOrderedCarrierInjection
#print axioms eightCarrierDistinct
#print axioms eightCarrierCardinality
#print axioms floorIntegerMargin
#print axioms relativeRankOneDiscriminant
#print axioms signedQuadraturesDetermine
#print axioms positiveNegativeClockCoprime
end NativeBunchedFinite
