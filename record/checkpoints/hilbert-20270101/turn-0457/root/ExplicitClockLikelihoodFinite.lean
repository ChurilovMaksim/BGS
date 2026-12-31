import Std
/- Finite Weyl residues and scalar rational likelihood identities; not full L² heat theorem. -/
namespace Bgs.ExplicitClockLikelihoodFinite
def check (a : List Int) : Bool :=
  let n : Int := a.length
  decide (((a.zipIdx).map (fun (l,i) => (l+n-1-(i:Int))%n)).Nodup)
theorem clockTrivial : check [0,0,0,0,0] = true := by decide
theorem adjointClock : check [1,0,0,0,-1] = true := by decide
theorem transpose23 : check [2,0,0,-1,-1] = true := by decide
theorem incompatible22 : check [2,0,0,0,-2] = false := by decide
theorem determinantShift : check [3,3,3,3,3] = true := by decide
theorem noPositiveNegativeCharge (n : Int) (h : 0<n) (k : Int) (hk : -n<k ∧ k<n) :
  n+k≠0 ∧ -n+k≠0 := by omega
end Bgs.ExplicitClockLikelihoodFinite
