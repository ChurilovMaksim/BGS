import Lean

/-! Finite integer-grid components of the genuine spectral quadrature and
critical determinant offset. No assertion about alias/carrier limits in Lean. -/
namespace Bgs.IntegerBraggPredictorFinite

def retain (w : Nat) (ds : List Nat) : Nat :=
  (ds.map (fun d => min d w)).sum

def lost (w : Nat) (ds : List Nat) : Nat :=
  (ds.map (fun d => w-d)).sum

theorem quadratureDecomposition (w : Nat) (ds : List Nat) :
    retain w ds + lost w ds = ds.length*w := by
  induction ds with
  | nil => simp [retain, lost]
  | cons d ds ih =>
    simp only [retain, lost, List.map_cons, List.sum_cons,List.length_cons,Nat.succ_mul] at *
    omega

theorem chargedMissingMass (w : Nat) (ds : List Nat) (err : Nat)
    (h : err≤2*lost w ds) : err + 2*retain w ds ≤ 2*(ds.length*w) := by
  rw [← quadratureDecomposition w ds, Nat.mul_add]; omega

theorem carrierOffsetExpansion (q n i a j : Int) :
    (q*n+j)*(i+a)=q*n*i + q*n*a+j*i+j*a := by
  simp [Int.add_mul, Int.mul_add, Int.mul_assoc]; omega

end Bgs.IntegerBraggPredictorFinite
#print axioms Bgs.IntegerBraggPredictorFinite.quadratureDecomposition
#print axioms Bgs.IntegerBraggPredictorFinite.chargedMissingMass
#print axioms Bgs.IntegerBraggPredictorFinite.carrierOffsetExpansion
