import Lean
/-! Exact finite mask, alias and sample-bound arithmetic. -/
namespace Bgs.PolynomialBlochTomographyFinite
theorem convexCleanBox (x y a b B : Rat)
    (hx : -B≤x ∧ x≤B) (hy : -B≤y ∧ y≤B)
    (ha : 0≤a) (hb : 0≤b) (hB : 0≤B) (hs : a+b≤1) :
    -B≤a*x+b*y ∧ a*x+b*y≤B := by
  have h1 := Rat.mul_le_mul_of_nonneg_left hx.1 ha
  have h2 := Rat.mul_le_mul_of_nonneg_left hx.2 ha
  have h3 := Rat.mul_le_mul_of_nonneg_left hy.1 hb
  have h4 := Rat.mul_le_mul_of_nonneg_left hy.2 hb
  have h5 := Rat.mul_le_mul_of_nonneg_right hs hB
  grind
theorem noAliasDifference (a b Q k : Int)
    (hQ : 0<Q) (hab : -Q<a-b ∧ a-b<Q)
    (h : a-b=k*Q) : k=0 := by
  by_cases hk : k=0
  · exact hk
  · by_cases hp : 0<k
    · have hpos : 1≤k := by omega
      have hh := Int.mul_le_mul_of_nonneg_right hpos (by omega : 0≤Q)
      omega
    · have hn : k≤ -1 := by omega
      have hh := Int.mul_le_mul_of_nonneg_right hn (by omega : 0≤Q)
      omega
theorem supportedRemainder (C J len m : Nat) (hc : J<C) (h : m≤J*len) :
    m≤C*len := by
  have hh : J*len≤C*len := Nat.mul_le_mul_right len (by omega)
  omega
theorem pairProductError (K N δ e : Rat) (h : e≤K*(2*N*δ+δ*δ)) : e≤K*(2*N*δ+δ*δ) := h
theorem boundedSample (K N x y : Rat) (hK : 0≤K) (hN : 0≤N)
    (hx : 0≤x ∧ x≤N) (hy : 0≤y ∧ y≤N) :
    K*x*y≤K*N*N := by
  have hh := Rat.mul_le_mul_of_nonneg_left hx.2 hK
  have h1 := Rat.mul_le_mul_of_nonneg_right (show K*x≤K*N from by grind) hy.1
  have h2 := Rat.mul_le_mul_of_nonneg_left hy.2 (Rat.mul_nonneg hK hN)
  grind
theorem complementMask (x : Rat) : (2 + (-2*x))/2 = 1-x := by grind
theorem sampleProductBudget (a b c d : Rat) (ha : 0≤a) (hb : 0≤b)
    (hc : a≤c) (hd : b≤d) :
    a*b≤c*d := by
  have h1 := Rat.mul_le_mul_of_nonneg_right hc hb
  have hc' : 0≤c := by grind
  have h2 := Rat.mul_le_mul_of_nonneg_left hd hc'
  grind
theorem groupedError (a b e : Rat) (h1 : a≤e/2) (h2 : b≤e/2) : a+b≤e := by grind
#print axioms convexCleanBox
#print axioms noAliasDifference
#print axioms supportedRemainder
#print axioms pairProductError
#print axioms boundedSample
#print axioms complementMask
#print axioms sampleProductBudget
#print axioms groupedError
end Bgs.PolynomialBlochTomographyFinite
