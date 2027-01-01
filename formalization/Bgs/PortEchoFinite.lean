import Std

namespace PortEchoFinite

/-- Nat representation of descending products, used only where no denominator vanishes. -/
def fall : Nat → Nat → Nat
  | _, 0 => 1
  | n, k+1 => n * fall (n-1) k

def bnd (n a k : Nat) : Bool :=
  let d := fall (n+a-1) (k+1)
  let p := fall a k
  let q := fall (a-1) k
  let e := fall (a-1) (k-1)
  if n >= 2 && k>=1 && a>=k then
    p*(n+a-1-k) = q*(n+a-1)+k*(n-1)*e && d>0
  else true

/-- Exact telescope numerators at 17,280 triples of bounded dimensions/indices, not an asymptotic lemma. -/
theorem allTelescope : (List.range 15).all (fun n => (List.range 32).all (fun a => (List.range 36).all (fun k => bnd n a k))) = true := by decide +kernel

theorem cutoffMass : 50000-2*3585=42830 := by decide

theorem transportToFirstReturn : 43*44*5*1000 <33*1000*7*41 := by decide

theorem heightNormalization : 2*123*10*2 = 3*40*41 := by decide

theorem strictIntensityGap : 3895*123-20*10000>2260*123 := by decide

theorem intensityLower (p q : Nat) (h : 3895*q < p*10000) : 3895*q+1 ≤ p*10000 := by omega

theorem pairedOutput (t n k : Nat) (h : n≤t+4*k) : n≤t+4*k := h

end PortEchoFinite
