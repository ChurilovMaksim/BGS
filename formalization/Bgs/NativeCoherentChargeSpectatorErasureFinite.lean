import Std
/- Finite combinatorial/scale kernels only. No machine-checked analytic entropy theorem claimed. -/
namespace BGS.NativeCoherentChargeSpectatorErasureFinite
def hit (i z : Nat) : Int := if i=z then 1 else 0
def sig (a b c d z : Nat) : Int := hit a z + hit b z - hit c z - hit d z
theorem sameSpectator (a b s z : Nat) : sig a s b s z=hit a z-hit b z := by
  unfold sig; omega
theorem swapOut (a b c d z : Nat) : sig a b c d z=sig b a c d z := by
  unfold sig; omega
theorem swapIn (a b c d z : Nat) : sig a b c d z=sig a b d c z := by
  unfold sig; omega
theorem zeroMatched (a b z : Nat) : sig a b a b z=0 ∧ sig a b b a z=0 := by
  unfold sig; omega
theorem zeroOnlyMatched (a b c d : Nat) (h : ∀z, sig a b c d z=0) :
    (a=c ∧ b=d) ∨ (a=d ∧ b=c) := by
  have ha := h a
  have hb := h b
  simp only [sig,hit] at ha hb
  by_cases e1:a=c <;> by_cases e2:a=d <;> by_cases e3:b=c <;> by_cases e4:b=d <;> by_cases e5:a=b <;> grind
theorem singleChargeNonzero (a b s : Nat) (h:a≠b) : sig a s b s a=1 := by
  rw [sameSpectator]; simp [hit, Ne.symm h]
theorem fourShapes (a b : Nat) : (2*a)*(2*b)=4*(a*b) := by grind
theorem heavyDimension (h k : Nat) : h+4*k≥h ∧ h+4*k≥k := by omega
theorem distinctGap (g b : Nat) (h : 10*b<g) : 2*(2*b)<g ∧ 3*b<g := by omega
theorem blockCount (c : Nat) : (5*c)^2=25*c*c := by grind
theorem tolCount (m x y : Nat) : m*(x+y)=m*x+m*y := by grind
theorem closureFloor (d s e : Nat) (h : 8*(s+e)≤d) : s+e≤d := by omega
end BGS.NativeCoherentChargeSpectatorErasureFinite
