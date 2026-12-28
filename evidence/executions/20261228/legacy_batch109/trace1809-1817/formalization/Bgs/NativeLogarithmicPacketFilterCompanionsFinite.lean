import Std
/-! Narrow integer/arithmetic guards for phase-uniform packet and bilateral
conditional entropy rank companions. No entropy convergence, disintegration,
Gram Schur or native Egorov formalization is claimed. -/
namespace NativeLogarithmicPacketFilterCompanions
set_option maxHeartbeats 0
set_option maxRecDepth 20000

theorem affineCharacter (a b c d u v w z : Int) :
  a*u+b*v-c*w-d*(u+v-w-z) = (a-d)*u+(b-d)*v+(d-c)*w+d*z := by
  simp only [Int.mul_add, Int.mul_sub, Int.sub_mul]
  omega

theorem bilateralWindow (n j : Int) (_hn : 0≤n) (hj : -n≤j ∧ j≤n) :
  0≤j+n ∧ j+n≤2*n := by omega

theorem expandedFactorWindow (m n j i : Int) (_hm : 0≤m)
    (hj : 0≤j ∧ j<n) (hi : -m≤i ∧ i≤m) :
    -m-j≤i ∧ i≤n-1+m-j := by omega

def badCount : List Bool → Nat
  | [] => 0
  | true::xs => 1+badCount xs
  | false::xs => badCount xs

def nameCount (M : Nat) : List Bool → Nat
  | [] => 1
  | true::xs => M*nameCount M xs
  | false::xs => nameCount M xs

theorem badDateNameCount (M : Nat) (xs : List Bool) :
    nameCount M xs=M^(badCount xs) := by
  induction xs with
  | nil => simp [nameCount,badCount]
  | cons a xs ih =>
    cases a with
    | false => simp [nameCount,badCount,ih]
    | true => simp [nameCount,badCount,ih,Nat.pow_add]

def bNum : Nat := 10^70
def bDen : Nat := 10^70+1
def hDen : Nat := 10^155
def hNum : Nat := hDen-2
def betaDen : Nat := 10^69
def betaNum : Nat := betaDen-1
def epsDen : Nat := 10^72
def thetaNum : Nat := bNum*(epsDen-2)-2*bDen
def thetaDen : Nat := 2*epsDen*bDen
def slackNum : Nat := hNum*epsDen-2*hDen
def slackDen : Nat := hDen*epsDen

-- Exact cross-multiplied positive-denominator rational comparisons.
theorem nearCubicMargin : betaNum*bDen*hDen < betaDen*bNum*hNum := by decide

theorem bilateralRadiusMargin : 0<thetaNum ∧ thetaNum<bNum*(epsDen-2) := by decide

theorem entropySlackMargin : betaNum*thetaDen*slackDen < betaDen*2*thetaNum*slackNum := by decide

#print axioms affineCharacter
#print axioms bilateralWindow
#print axioms expandedFactorWindow
#print axioms badDateNameCount
#print axioms nearCubicMargin
#print axioms bilateralRadiusMargin
#print axioms entropySlackMargin
end NativeLogarithmicPacketFilterCompanions
