import Lean

/-! Scoped finite two-root Fourier algebra, rerooting arithmetic and
positive box sandwich. No actual harmonic cap, thermodynamic or spectral
limit is formalized. -/
namespace Bgs.NativeMultirootHarmonicDetectorFinite

theorem fourierTwo (a b c d : Rat) :
    (a*c+b*d)+(a*d+b*c)=(a+b)*(c+d) := by grind

theorem fourierMinus (a b c d : Rat) :
    (a*c+b*d)-(a*d+b*c)=(a-b)*(c-d) := by grind

theorem powerReroot (u v w : Int) :
    (u-v)+(v-w)=u-w := by omega

theorem boxUpper (a b u v : Rat) (ha : 0≤a) (hb : 0≤b)
    (hu : a≤u) (hv : b≤v) : a*b≤u*v := by
  have hh : 0≤u := by grind
  have h1 := Rat.mul_le_mul_of_nonneg_right hu hb
  have h2 := Rat.mul_le_mul_of_nonneg_left hv hh
  grind

theorem boxDeficitIdentity (a b u v : Rat) :
    u*v-a*b=(u-a)*v+a*(v-b) := by grind

theorem boxLower (a b u v l m : Rat)
    (ha : 0≤a) (hb : 0≤b) (hu : a≤u) (hv : b≤v)
    (hl : l≤a) (hm : m≤b) :
    u*v-(u-l)*v-u*(v-m)≤a*b := by
  have huv : 0≤u := by grind
  have hvv : 0≤v := by grind
  have h₁ : u-a≤u-l := by grind
  have h₂ : v-b≤v-m := by grind
  have hh : 0≤v-b := by grind
  have p := Rat.mul_le_mul_of_nonneg_right h₁ hvv
  have q := Rat.mul_le_mul_of_nonneg_right hu hh
  have t := Rat.mul_le_mul_of_nonneg_left h₂ huv
  have id := boxDeficitIdentity a b u v
  grind

theorem nonzeroAnchor (a b c : Rat) (ha : a≤b) (hc : 0≤c) :
    a*c≤b*c := Rat.mul_le_mul_of_nonneg_right ha hc

end Bgs.NativeMultirootHarmonicDetectorFinite
