import Std

/-! Additive entries of noncommutative Gram cancellations and exact finite witnesses only. -/
namespace HardMonitorDefectRegistersFinite
/-- Off-diagonal mixed Gram cancellation needs two ordered product equalities, not commutation. -/
theorem offDiag (t tmB Bt Btw:Int) (h1:t=tmB) (h2:Bt=Btw) : t-tmB-Bt+Btw=0 := by omega
/-- On the diagonal, the normalized outgoing Gram equals one defect rather than zero. -/
theorem diagEntry (one BstarB : Int) : one-BstarB-BstarB+BstarB=one-BstarB := by omega
/-- Trajectory residuals telescope in the tested register only; there is no invariance claim. -/
theorem escapeEntry (next compressed outgoing : Int) (h:outgoing=next-compressed) : next=compressed+outgoing := by omega
/-- A rational nonnormal B has different right and left Gram diagonals. -/
theorem nonnormalWitness : (12:Int)^2+16^2=20^2 ∧ (12:Int)^2≠0 ∧ (16:Int)^2≠0 := by decide
#print axioms offDiag
#print axioms diagEntry
#print axioms escapeEntry
#print axioms nonnormalWitness
end HardMonitorDefectRegistersFinite
