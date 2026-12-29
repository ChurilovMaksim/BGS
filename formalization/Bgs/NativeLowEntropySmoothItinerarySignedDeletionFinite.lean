import Lean

namespace NativeLowEntropySmoothItinerarySignedDeletionFinite

theorem graphExpansionCleared : (299 : Nat)*100+399*65 > 11*5000 := by decide

theorem convolutionMarginCleared : (2 : Nat)^2*11 < 5^2*2 := by decide

theorem floorLower (r s : Nat) (hs : 0 < s) :
    r < s * (r/s) + s := by
  have hm := Nat.mod_lt r hs
  have hd := Nat.mod_add_div r s
  omega

theorem floorUpper (r s : Nat) : s * (r/s) ≤ r := by
  have hd := Nat.mod_add_div r s
  omega

end NativeLowEntropySmoothItinerarySignedDeletionFinite
