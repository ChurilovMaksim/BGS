/- Exact arithmetic guards for the direct damped two-shore block argument.
The semiclassical FUP and chart support statements are analytic. -/
import Std
namespace Bgs.NativeDirectDampedHardShoreFinite

/-- Enough inverse marking dates when there is an extra buffer in length. -/
theorem inverseMarkIncluded (stop extra j L : Nat)
    (hL : stop+extra+2≤L) (hj : j≤stop+extra) :
    j<L := by omega

theorem forwardMarkIncluded (stop extra j L : Nat)
    (hL : stop+extra+2≤L) (hj : j≤stop+extra) :
    j≤L := by omega

/-- Dividing any finite word into its complete and incomplete blocks. -/
theorem blockDivision (n J : Nat) :
    n % J + J*(n/J)=n := Nat.mod_add_div n J

theorem remainderShort (n J : Nat) (h : 0<J) : n%J<J :=
  Nat.mod_lt n h

/-- Connected excursion chronological indices use length j−i+1, the
two outside vacuum factors, and the previous date i−1. -/
theorem chronologicalKernel (v j i : Nat) (hi : 1≤i)
    (hij : i<j) (hjv : j≤v) :
    (v-j)+(j-i+1)+(i-1)=v := by omega

/-- Absorption of an incomplete kernel with exponent ξ<1/4 still leaves
a true negative exponent when multiplied by the N^-1 excursion scale. -/
theorem exponentMargin (q d : Int) (hd : 0<d) (_hq : 0≤q)
    (h : 4*q<d) : 0<d-q := by omega

end Bgs.NativeDirectDampedHardShoreFinite
