import Std
/-! Narrow fixed-K finite spectral alias, calibration and native stripe determinant arithmetic only. -/
namespace Bgs.FixedKDiscreteAliasFourierEliminationFinite

theorem aliasShift (c K l : Int) : (c+K*l)-c=K*l := by omega

theorem discreteNotContinuous : (3:Nat)%3=0 ∧ (3:Nat)≠0 := by decide

def cross (a b c d : Int) : Int := a*d-b*c

theorem nativeStripeDeterminants : cross 7 (-5) 3 (-2)=1 ∧
    cross (-4) 3 7 (-5) = -1 ∧ cross (-4) 3 3 (-2) = -1 := by decide

/-- The nonzero literal linear coefficient margin exceeds the small
quadratic flow remainder; integer-scaled arithmetic after clearing powers. -/
theorem literalRemainderMargin : (200*10^32:Nat)*4000 < 10^80 := by decide

/-- A nonzero integer multiple of fixed subgroup spacing has numerator at
least one; product numerator cannot provide arbitrary small shifts. -/
theorem nonzeroGridNumerator (a b : Nat) (ha : 1≤a) (hb : 1≤b) : 1≤a*b := by
  calc 1 = 1*1 := by simp
       _ ≤ a*b := Nat.mul_le_mul ha hb

theorem fullToCoarseAlias (K h N m : Nat) (hN : N=K*h) : N*m=K*(h*m) := by rw [hN,Nat.mul_assoc]

end Bgs.FixedKDiscreteAliasFourierEliminationFinite
#print axioms Bgs.FixedKDiscreteAliasFourierEliminationFinite.aliasShift
#print axioms Bgs.FixedKDiscreteAliasFourierEliminationFinite.discreteNotContinuous
#print axioms Bgs.FixedKDiscreteAliasFourierEliminationFinite.nativeStripeDeterminants
#print axioms Bgs.FixedKDiscreteAliasFourierEliminationFinite.literalRemainderMargin
#print axioms Bgs.FixedKDiscreteAliasFourierEliminationFinite.nonzeroGridNumerator
#print axioms Bgs.FixedKDiscreteAliasFourierEliminationFinite.fullToCoarseAlias
