import Std

/-! Exact finite ingredients in seven-letter identity-component discovery.
The primitive-root field evaluation, algebraic-time transfer, and global
compact-group/third-observer identification are proved in the mathematical file. -/
namespace Bgs.NativeSevenThirdObserverFinite

/-- If a tuple fixes its first parameter up to involution and fixes each
preimage within a parameter, no triple fibre contains three distinct labels.
No characteristic-zero inference is hidden in this elementary lemma. -/
theorem fibreAtMostTwo {I T V : Type} (t : I → T) (inv : T → T) (out : I → V)
    (pair : ∀ i j, out i=out j → t i=t j ∨ t i=inv (t j))
    (inj : ∀ i j, out i=out j → t i=t j → i=j)
    (x y z : I) (hy : out y=out x) (hz : out z=out x) :
    x=y ∨ x=z ∨ y=z := by
  rcases pair y x hy with hy₁ | hy₂
  · exact Or.inl (inj y x hy hy₁).symm
  · rcases pair z x hz with hz₁ | hz₂
    · exact Or.inr (Or.inl (inj z x hz hz₁).symm)
    · exact Or.inr (Or.inr (inj y z (hy.trans hz.symm) (hy₂.trans hz₂.symm)))

/-- Two unequal edge ratios separate any two nonzero weights: the determinant
of the matrix of the two filtered edge coefficients. -/
theorem twoStripeDet (g h z w : Int) :
    g*(w*h)-h*(z*g)=g*h*(w-z) := by grind

theorem determinantSlope (c h j : Int) :
    (c+(j+4)*h^2)-(c+j*h^2)=4*h^2 := by grind

/-- A nonzero integer constant across a block of at least three cannot fit
within the two positive / two negative units of a difference of two roots. -/
theorem noPositiveConstant (h m : Int) (hh : 3≤h) (hm : 0<m)
    (bound : h*m≤2) : False := by
  have hn : (1:Int)≤m := by omega
  have hb := Int.mul_le_mul_of_nonneg_left hn (show 0≤h by omega)
  simp at hb; omega

theorem noNegativeConstant (h m : Int) (hh : 3≤h) (hm : m<0)
    (bound : h*(-m)≤2) : False :=
  noPositiveConstant h (-m) hh (by omega) bound

/-- Elementary arithmetic excluding order 2, 28 in the primitive-root
comparison at all higher dimensions N=7h, h odd and ≥3. -/
theorem sevenNotDivides28 (t k : Int) (ht : 1≤t) :
    (7*(2*t+1))*k ≠ 28 := by
  intro h
  have hp : (2*t+1)*k=4 := by
    have hh : 7*((2*t+1)*k)=28 := by simpa [Int.mul_assoc] using h
    omega
  have hh : 3≤2*t+1 := by omega
  by_cases hk : k≤0
  · have hb := Int.mul_le_mul_of_nonneg_left hk (show 0≤2*t+1 by omega)
    simp at hb; omega
  · by_cases hk₁ : k=1
    · simp [hk₁] at hp; omega
    · have h₂ : (2:Int)≤k := by omega
      have hb := Int.mul_le_mul_of_nonneg_left h₂ (show 0≤2*t+1 by omega)
      have hm : 2*(2*t+1) = (2*t+1)*2 := Int.mul_comm _ _
      omega

end Bgs.NativeSevenThirdObserverFinite
#print axioms Bgs.NativeSevenThirdObserverFinite.fibreAtMostTwo
#print axioms Bgs.NativeSevenThirdObserverFinite.noPositiveConstant
#print axioms Bgs.NativeSevenThirdObserverFinite.sevenNotDivides28
