import Lean

/-! Bounded arithmetic for the compact Fourier obstruction and exact finite
literal spike enclosure, not the analytic weak limit, quantum Duhamel,
or arithmetic orbit classification. -/
namespace Bgs.NativeBraggSpikeFinite

theorem supportBound : (4744 : Nat) < 8000 := by decide

theorem commutatorBudget : (8 : Nat)/2 + (8+16)/2 = 16 := by decide

theorem bareClockProportion : (5 : Nat)*8 < 41 := by decide

theorem finiteN29Enclosure :
  let N := (58983677299744401560074115672359981890669066761 : Nat)
  let T := (7193131378017609946350501911263412425691349605 : Nat)
  let s := (14378949266059266 : Nat)
  500*T*(2*N*10^80+16*N*N*(s+1)*s) < 10^160*s := by decide

theorem finiteN29SquareRoot :
    (14378949266059266 : Nat)^2 ≤ 206754181995906310061406095028281 ∧
       206754181995906310061406095028281 < (14378949266059267 : Nat)^2 := by decide

theorem scalarExponentBudget :
    (287+5740+2200+70 : Nat)<8610 := by decide

theorem scalarGapNumerator :
    (499^2*1681 : Nat)-50*27*500^2=81070681 := by decide

theorem scalarGapDenominator :
    (800*27*500^2*1681 : Nat)=9077400000000 := by decide

theorem scalarGapPositive :
    (81070681 : Nat)*120000>9077400000000 := by decide

theorem refinedExponentBudget :
    (287+5740+2200+70 : Nat)<(29*287) := by decide

theorem expBudgetRatio :
    (11^3*10*32 : Nat)=605*4^3*11 := by decide

theorem first32TraceLower :
    (185099 : Nat)*2000>1511*245000 := by decide

theorem all33ScalarGap :
    (2000000 : Nat)*(1511^2*32*1681-50*605*2000^2)>
         800*605*2000^2*1681 := by decide

theorem n33ScalarGap :
    (75000 : Nat)*(9249^2*1681-50*21*10000^2)>
         800*21*10000^2*1681 := by decide

#print axioms supportBound
#print axioms commutatorBudget
#print axioms bareClockProportion
#print axioms finiteN29Enclosure
#print axioms finiteN29SquareRoot
#print axioms scalarExponentBudget
#print axioms scalarGapNumerator
#print axioms scalarGapDenominator
#print axioms scalarGapPositive
#print axioms refinedExponentBudget
#print axioms expBudgetRatio
#print axioms first32TraceLower
#print axioms all33ScalarGap
#print axioms n33ScalarGap
end Bgs.NativeBraggSpikeFinite
