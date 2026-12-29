import Std
/-! Narrow finite kernel: an unphased product, simple-support saturation and safe pole coefficient. -/
namespace Bgs.CausalPhaseless

def cmul (a b : Int × Int) : Int × Int :=
  (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def conj (a : Int × Int) : Int × Int := (a.1,-a.2)
def quarter (a : Int × Int) : Int × Int := (-a.2,a.1)
theorem quarterIntensity (x y : Int) :
    cmul (quarter (x,y)) (conj (quarter (x,y))) = cmul (x,y) (conj (x,y)) := by
  simp [cmul, quarter, conj]; grind

def mass : List Nat → Nat
 | [] => 0
 | x::xs => x + mass xs
def supportMass : List Nat → Nat
 | [] => 0
 | x::xs => (if x=0 then 0 else 1)+supportMass xs
def excess : List Nat → Nat
 | [] => 0
 | x::xs => (x-1)+excess xs

theorem aggregateMass (xs : List Nat) : mass xs = supportMass xs + excess xs := by
 induction xs with
 | nil => rfl
 | cons x xs ih =>
   simp only [mass,supportMass,excess,ih]
   split <;> omega
theorem noHiddenMultiplicity (xs : List Nat) (h : mass xs ≤ supportMass xs) : excess xs = 0 := by
 have b := aggregateMass xs; omega

theorem nonzeroPoleNorm (w o : Nat) (hw : w≠0) (ho : o≠0) : w*o≠0 := by
 exact Nat.mul_ne_zero hw ho

theorem equalSupportAfterSaturation (t m s : Nat) (hm : m≤t) (hs : t=s) (hr : s≤m) :
    m=s := by omega
theorem selfOppositeFactor (a : Nat) (ha : 0<a) : 0<(2*a)*(2*a) := by
 exact Nat.mul_pos (by omega) (by omega)

end Bgs.CausalPhaseless
#print axioms Bgs.CausalPhaseless.quarterIntensity
#print axioms Bgs.CausalPhaseless.aggregateMass
#print axioms Bgs.CausalPhaseless.noHiddenMultiplicity
#print axioms Bgs.CausalPhaseless.nonzeroPoleNorm
#print axioms Bgs.CausalPhaseless.equalSupportAfterSaturation
#print axioms Bgs.CausalPhaseless.selfOppositeFactor
