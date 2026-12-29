import Std
/-! Raw symplectic winding, mixed-row independence and actual signed compensation. -/
namespace Bgs.W6ActualSpiral
def omega (q p a b : Int) := q*b-p*a

theorem primitiveWinding (q p : Int) :
    omega (q+1) p 0 1 - omega q p 0 1 = 1 := by simp [omega];omega

theorem cyclicInverseLoss (q p a b : Int) :
    omega q p (-a) (-b) = -omega q p a b := by
  simp [omega,Int.mul_neg] <;> omega

theorem triangularRank (x y v d : Int) (hd : d≠0)
    (hy : d*y=0) (hx : x+v*y=0) : x=0 ∧ y=0 := by
  have hh : y=0 := by
    rcases Int.mul_eq_zero.mp hy with c|c
    · exact False.elim (hd c)
    · exact c
  simp [hh] at hx
  exact ⟨hx,hh⟩

theorem forcedCompensation (chosen exterior total : Int)
    (eq : chosen+exterior=total) (positive : 0≤total) : -chosen≤exterior := by omega

theorem endpointOffset (N : Nat) (odd : N%2=1) :
   7*N-4*(7*N/4)=1 ∨ 7*N-4*(7*N/4)=3 := by omega
end Bgs.W6ActualSpiral
#print axioms Bgs.W6ActualSpiral.primitiveWinding
#print axioms Bgs.W6ActualSpiral.cyclicInverseLoss
#print axioms Bgs.W6ActualSpiral.triangularRank
#print axioms Bgs.W6ActualSpiral.forcedCompensation
#print axioms Bgs.W6ActualSpiral.endpointOffset
