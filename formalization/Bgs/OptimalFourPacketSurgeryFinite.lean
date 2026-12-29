import Lean

/-! Finite Bloch-Gram diagram, sharp layer budget, angular separation
    constants and the finite N=41^48 raw-kick certificate. -/
namespace Bgs.OptimalFourPacketSurgeryFinite

theorem tetraReadout (a b c d : Rat) :
 (1/2)*((a+b+c+d)/2+(3/2)*(a-(b+c+d)/3))=a := by grind

theorem trineReadout (a b c : Rat) :
 (2/3)*((a+b+c)/2+a-(b+c)/2)=a := by grind

theorem tetraMixedVertex :
 ((3:Rat)/2)^2*((4/3)*4-((2:Rat)^2)/3)=9 ∧
 ((3:Rat)/2)^2*((4/3)*4-0)=12 := by constructor <;> grind

theorem layerRank (m n : Nat) (h : n≤m) :
 2*n+(m-n)=m+n := by omega

theorem orientedArcGain (a b old future : Int)
 (h : future=old+a+b) : future-old=a+b := by omega

theorem nativeLevel :
 2*101*26*41^48*128 < (100*25*10^80 : Nat) ∧
 26*41^48*1000 < (3*25*10^80 : Nat) ∧
 (32*48+1 : Nat)=1537 ∧ (16*48+1 : Nat)=769 := by decide

theorem radiusReserve :
 ((16:Rat)*47)/(15*64)=47/60 ∧ (47:Rat)/60<1 ∧
 ((1:Rat)/2+47/120)<1 := by constructor <;> grind

end Bgs.OptimalFourPacketSurgeryFinite
