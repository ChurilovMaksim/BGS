import Lean

/-! Finite algebraic checks for the mixed-hook Casimir shell.
The representation and Haar integration statements remain mathematical. -/
namespace Bgs.NativeRationalCharacterCasimirShellFinite

theorem hookCasimir (p r n : Int) :
 (p-r)*(p-r+n-1)+r*(n-r-1)=p*(p+n-1-2*r) := by grind

theorem mixedHook (p r s n : Int) :
 p*(p+n-1-2*r)+p*(p+n-1-2*s)=2*p*(p+n-1-r-s) := by grind

theorem shellClock (p q L n : Int) (h : q=p+n-1-L) :
 2*p*(p+n-1-L)=2*p*q := by grind

theorem capProduct (p q a b : Rat) (h1 : 0≤a) (h2 : a≤p) (h3 : 0≤b) (h4 : b≤q) :
 a*b≤p*q := by
  have h := Rat.mul_le_mul_of_nonneg_right h2 h3
  have hh := Rat.mul_le_mul_of_nonneg_left h4 (Rat.le_trans h1 h2)
  exact Rat.le_trans h hh

end Bgs.NativeRationalCharacterCasimirShellFinite
