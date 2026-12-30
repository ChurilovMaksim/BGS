import Lean
/-! Finite algebraic kernels only. The physical plane and asymptotic tensor
support estimates remain analytic. -/
namespace Bgs.NativeSynchronousTensorSupportFinite

theorem normMul (a b c d : Int) :
    (a*c-b*d)*(a*c-b*d)+(a*d+b*c)*(a*d+b*c)=(a*a+b*b)*(c*c+d*d) := by grind

theorem conjugateReal (a b : Int) : a*a-b*(-b)=a*a+b*b := by grind

theorem conjugateImag (a b : Int) : a*(-b)+b*a=0 := by grind

theorem quotientExponent (m k l : Nat) (h : l≤k) (h' : k≤m) :
    m-k+(k-l)=m-l := by omega

theorem commonCompositeDistinctWitness :
    ((0:Fin 2),(0:Fin 2)) ≠ (0,1) ∧
    ((0:Fin 2),(0:Fin 2)) ≠ (1,0) ∧
    ((0:Fin 2),(1:Fin 2)) ≠ (1,0) := by decide

theorem separateCoordinateFails :
    ((0:Fin 2),(0:Fin 2)).1 = ((0:Fin 2),(1:Fin 2)).1 := by decide

theorem prescribedAlignmentInverse {α : Type} (f g : α → α)
    (h : ∀ a, g (f a)=a) (a b : α) :
    (g (f a),g (f b))=(a,b) := by simp [h]

theorem jointRepresentativeCount (m k : Nat) (h : k≤m) :
    k+(m-k)=m := by omega

theorem weightedMobiusThree (t : Rat) :
    1+3*t+2*t*t=(1+t)*(1+2*t) := by grind

#print axioms normMul
#print axioms conjugateReal
#print axioms conjugateImag
#print axioms quotientExponent
#print axioms commonCompositeDistinctWitness
#print axioms separateCoordinateFails
#print axioms prescribedAlignmentInverse
#print axioms jointRepresentativeCount
#print axioms weightedMobiusThree
end Bgs.NativeSynchronousTensorSupportFinite
