import Std
namespace Bgs.NativeHighOrderFlatActionGuard

def coefficients22 : List Int := [-2,0,18,32,18,0,-2]
def coefficients32 : List Int := [-2,-12,-15,8,90,180,231,180,90,8,-15,-12,-2]
def coefficients33 : List Int :=
  [6,60,195,180,-360,-1548,-1800,900,7650,15000,18483,15000,7650,900,
   -1800,-1548,-360,180,195,60,6]
def moment (a : List Int) (origin K residue : Int) (n : Nat) : Int :=
  ((List.range a.length).foldl
    (fun s i =>
      let ell := Int.ofNat i - origin
      if ell % K == residue then s + a[i]! * ell ^ n else s) 0)
def lanes (a : List Int) (origin K : Int) (residues : List Int) (orders : Nat) : List (List Int) :=
  residues.map (fun d => (List.range orders).map (moment a origin K d))
theorem twoSecondOrder :
    lanes coefficients22 3 2 [0,1] 4 = [[32,0,0,0],[32,0,0,0]] := by decide
theorem threeSecondOrder :
    lanes coefficients32 6 3 [0,1,2] 4 = [[243,0,0,0],[243,0,0,0],[243,0,0,0]] := by decide
theorem threeThirdOrder :
    lanes coefficients33 10 3 [0,1,2] 6 =
      [[19683,0,0,0,0,0],[19683,0,0,0,0,0],[19683,0,0,0,0,0]] := by decide
end Bgs.NativeHighOrderFlatActionGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeHighOrderFlatActionGuard.twoSecondOrder
#print axioms Bgs.NativeHighOrderFlatActionGuard.threeSecondOrder
#print axioms Bgs.NativeHighOrderFlatActionGuard.threeThirdOrder
