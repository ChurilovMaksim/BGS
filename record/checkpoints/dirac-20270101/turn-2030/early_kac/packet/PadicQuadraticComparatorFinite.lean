import Std
namespace PadicQuadraticComparatorFinite
/-- Integer root counts for square modulo small p-powers; finite kernel only. -/
def roots (n x : Nat) : Nat := ((List.range n).filter (fun i => (i*i)%n==x)).length

def allCounts (n : Nat) : Nat := (List.range n).foldl (fun c x => c+roots n x) 0

theorem rootNormalization : (List.range 90).all (fun n => if n>0 then allCounts n==n else true)=true := by decide +kernel

theorem zeroRootPowers : roots 9 0=3 ∧ roots 27 0=3 ∧ roots 81 0=9 ∧ roots 25 0=5 ∧ roots 125 0=5 := by decide +kernel

theorem squareUnitMultiplicity : roots 49 1=2 ∧ roots 49 4=2 ∧ roots 125 1=2 ∧ roots 125 25=10 := by decide +kernel

theorem oddValuationAbsent : roots 27 3=0 ∧ roots 125 5=0 ∧ roots 49 7=0 ∧ roots 41 3=0 := by decide +kernel
/-- Numerator arithmetic of prefix floor error controlled by total totients. -/
theorem telescopingPrimePowers (p m : Nat) (h : 0<p) : p^(m+1)-p^m+p^m=p^(m+1) := by
  have h' : p^m≤p^(m+1) := by rw [Nat.pow_succ]; simpa using Nat.mul_le_mul_left (p^m) (show 1≤p by omega)
  omega
end PadicQuadraticComparatorFinite
