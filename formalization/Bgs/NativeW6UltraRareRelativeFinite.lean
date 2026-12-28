import Lean

/-! Finite foreground identities and uniform weighted second-moment certificates
for the relative W6 statement; the physical asymptotic is not formalized. -/
namespace Bgs.NativeW6UltraRareRelativeFinite

theorem singleChargeOnly (base foreground e : Rat) :
    (base+(1+e)*foreground)-(base+foreground)=e*foreground := by grind

theorem markedNormalization (signed total : Rat) :
    1+signed-(1+total)*(1+signed-total)=total*(total-signed) := by grind

theorem quadraticNormalizationCost (h s : Rat) (hh : 0≤h) (hs : 0≤s) (hit : h≤s) :
    0≤1+h-(1+s)*(1+h-s) ∧ 1+h-(1+s)*(1+h-s)≤s*s := by
  have H := Rat.mul_nonneg hs (by grind : (0:Rat)≤s-h)
  have J := Rat.mul_le_mul_of_nonneg_left (by grind : s-h≤s) hs
  grind

structure Atom where
  p : Rat
  t : Rat

def first : List Atom → Rat
 | [] => 0
 | x::xs => x.p*x.t+first xs
def second : List Atom → Rat
 | [] => 0
 | x::xs => x.p*x.t*x.t+second xs
def bounded (B : Rat) : List Atom → Prop
 | [] => True
 | x::xs => 0≤x.p ∧ 0≤x.t ∧ x.t≤B ∧ bounded B xs

/-- Handles the high-r branch without using an unrestricted base supremum
for the first moment: only one of the two T factors is paid in sup norm. -/
theorem oneSupFactor (xs : List Atom) (B : Rat) (h : bounded B xs) :
    second xs ≤ B*first xs := by
  induction xs with
  | nil => simp only [first,second]; grind
  | cons x xs ih =>
    obtain ⟨hp,ht,hb,hr⟩ := h
    have H := Rat.mul_le_mul_of_nonneg_left hb (Rat.mul_nonneg hp ht)
    have J := ih hr
    simp only [first,second]
    grind

theorem inflatedSecondMoment (r T : Rat) : (r*T)*(r*T)=r*r*(T*T) := by grind

/-- No empty-schedule approximation: replacing the whole partition with a
relative-perturbed one adds an extra full e even at zero foreground. -/
theorem improperEmptyFee (e s : Rat) : (1+e)*(1+s)-(1+(1+e)*s)=e := by grind

#print axioms singleChargeOnly
#print axioms markedNormalization
#print axioms quadraticNormalizationCost
#print axioms oneSupFactor
#print axioms inflatedSecondMoment
#print axioms improperEmptyFee
end Bgs.NativeW6UltraRareRelativeFinite
