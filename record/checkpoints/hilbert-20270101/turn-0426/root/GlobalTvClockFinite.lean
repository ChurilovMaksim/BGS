import Std
/- Bounded integral witnesses of the Weyl residue and Casimir arithmetic, not
   the continuous heat theorem. -/
namespace Bgs.GlobalTvClockFinite
def casAux (n : Int) (l : List Int) : Int :=
  ((l.zipIdx).map (fun (x,j) => x*x + (n+1-2*((j:Int)+1))*x)).sum
def check (l : List Int) : Bool :=
  let n : Int := l.length
  let c := casAux n l
  let nonzero := l.any (· != 0)
  (!nonzero || c≥n) && (!nonzero || l.sum != 0 || c≥2*n)
def lists : List (List Int) := [[0,0],[1,0],[0,-1],[1,-1],[2,1,-1],
  [1,1,-1,-1],[2,0,0,-1],[-1,-1,-1],[1,1,1],[2,0,-2],[3,2,1,0,-4]]
theorem gapInstances : (lists.all check) = true := by decide
theorem basicFundamental : casAux 4 [1,0,0,0] = 4 := by decide
theorem basicAdjoint : casAux 4 [1,0,0,-1] = 8 := by decide
theorem basicDeterminant : casAux 4 [1,1,1,1] = 4 := by decide
def residues (l : List Int) : List Int :=
  let n : Int := l.length
  (l.zipIdx).map (fun (x,i) => (x+n-1-(i:Int))%n)
theorem clockZeroCharacterWitness : (residues [2,0,0]).Nodup = false := by decide
theorem clockFullCharacterWitness : (residues [1,1,1]).Nodup := by decide
end Bgs.GlobalTvClockFinite
