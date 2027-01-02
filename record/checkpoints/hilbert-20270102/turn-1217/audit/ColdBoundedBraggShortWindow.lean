import Std
/-! All finite mass-deficit cancellation and pointwise clipping are
formalized for arbitrary scaled integer observations. This does not claim
formal verification of the sine determinant or the registered trace input. -/
namespace Bgs.ColdBoundedBragg
def net (m : Int) : List Int → Int
 | [] => 0
 | x::xs => x-m+net m xs
def surplus (m : Int) : List Int → Int
 | [] => 0
 | x::xs => max 0 (x-m)+surplus m xs
def deficit (m : Int) : List Int → Int
 | [] => 0
 | x::xs => max 0 (m-x)+deficit m xs
theorem finite_mass_cancellation (m : Int) (xs : List Int) :
    surplus m xs-deficit m xs=net m xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp only [surplus, deficit, net]; omega
theorem mass_balanced (m : Int) (xs : List Int) (hm : net m xs=0) :
    surplus m xs=deficit m xs := by
  have := finite_mass_cancellation m xs; omega
theorem actual_clip_compensation (c z m : Int) (h : z≤c) :
    z≤min z m+max 0 (c-m) := by omega
theorem bounded_witness (c z m : Int) (hz : 0≤z) (hm : 0≤m) (h : z≤c) :
    0≤min z m+max 0 (m-c) ∧ min z m+max 0 (m-c)≤m := by omega
theorem centered_clip_compensation (c z m : Int) (h : z≤c+m) :
    z≤min z (2*m)+max 0 (c-m) := by omega
theorem bounded_centered_witness (c z m : Int) (hz : 0≤z) (hm : 0≤m) (h : z≤c+m) :
    0≤min z (2*m)+max 0 (m-c) ∧ min z (2*m)+max 0 (m-c)≤2*m := by omega
theorem short_support : (697:Int)*25+70<10*70*25 := by decide
theorem exact_local_carrier : (697:Int)=17*41 := by decide
theorem native_33_trace : (5933297:Int)*1000>380*15600000 := by decide
theorem previous_trace : (10000*7-28*22:Int)*1000>991*10000*7 := by decide
theorem strict_long_gap : (380:Int)-118>260 := by decide
theorem strict_short_gap : (5933297:Int)*1000>(369+11)*15600000 := by decide
#print axioms finite_mass_cancellation
#print axioms mass_balanced
#print axioms actual_clip_compensation
#print axioms bounded_witness
#print axioms centered_clip_compensation
#print axioms bounded_centered_witness
#print axioms short_support
#print axioms exact_local_carrier
#print axioms native_33_trace
#print axioms previous_trace
#print axioms strict_long_gap
#print axioms strict_short_gap
end Bgs.ColdBoundedBragg
