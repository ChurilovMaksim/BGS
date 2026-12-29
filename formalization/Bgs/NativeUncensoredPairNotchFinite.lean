import Lean

/-! Exact finite notch/variance arithmetic and comparator bounds.  These are
not a formalization of the CUE/Sine laws or of the analytic spectral inputs. -/
namespace Bgs.NativeUncensoredPairNotchFinite

theorem crossingDefect (a b : Rat) : a^2+b^2-(a-b)^2=2*a*b := by grind

theorem varianceToNotch (c t v j : Rat)
 (h : c=1+v-j) (h₂ : t^2≤j) : c≤1+v-t^2 := by grind

theorem doubleEndpoint (j : Nat) (h : 2≤j) : 2+(j-2)=j := by omega

theorem triangleCap (N L : Rat) (h : L≤N) : 2*L-N≤L := by grind

theorem firstOddLog (D N : Nat) : 41*(D+N)=41*D+41*N := by grind

theorem varianceBudgets :
 (((348/100:Rat)+(1415/1000)*(1329/100))/41)^2<30/100 ∧
 (((194/100:Rat)+(1415/1000)*(2373/100))/(1681/5))^2<12/1000 := by grind

theorem nativeNotchNumbers :
 (1+30/100:Rat)-(9249/10000)^2<45/100 ∧
 (1+12/1000:Rat)-(9249/10000)^2<16/100 := by grind

theorem referenceNotchNumbers :
 (1-2/41:Rat)>95/100 ∧ (1-2/(1681/5):Rat)>994/1000 := by grind

end Bgs.NativeUncensoredPairNotchFinite
