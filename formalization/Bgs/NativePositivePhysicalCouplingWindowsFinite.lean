import Lean

/-! Exact finite algebra for the physical coupling-window bridge.
No formalization of semiclassical entropy, Fourier inversion or the Sobolev extension is claimed. -/
namespace Bgs.NativePositivePhysicalCouplingWindows

theorem jacksonPlateau (s t : Rat) :
    (1-3*s/2+3*t/4) - 12*(1-3*s/8+3*t/32)
      + 32*(1-3*s/32+3*t/256) = 21 := by grind

theorem jacksonTwoPositiveLaws (a b c : Rat) :
    (a-12*b+32*c)/21 = (11/7)*((a+32*c)/33)-(4/7)*b := by grind

theorem boundedAbsoluteAmplification : (11/7:Rat)+(4/7:Rat)=15/7 := by grind

def ws (w x : List Rat) : Rat :=
  match w, x with
  | a::r,b::s => a*b + ws r s
  | _,_ => 0

def zipLin (a b c : List Rat) : List Rat :=
  match a,b,c with
  | x::xs,y::ys,z::zs => (x-12*y+32*z)::zipLin xs ys zs
  | _,_,_ => []

theorem linearWholeBand (w a b c : List Rat) (h : w.length=a.length)
    (k : w.length=b.length) (j : w.length=c.length) :
    ws w (zipLin a b c) = ws w a - 12*ws w b + 32*ws w c := by
  induction w generalizing a b c with
  | nil => simp [ws]; grind
  | cons x xs ih =>
    cases a with
    | nil => simp at h
    | cons y ys =>
      cases b with
      | nil => simp at k
      | cons z zs =>
        cases c with
        | nil => simp at j
        | cons d ds =>
          simp only [List.length_cons, Nat.succ.injEq] at h k j
          simp only [zipLin,ws]
          rw [ih ys zs ds h k j]
          grind

theorem flatFunctionalExact (w v a b c : List Rat)
    (h : w.length=a.length) (k : w.length=b.length) (j : w.length=c.length)
    (flat : ws w (zipLin a b c) = 21 * ws w v) :
    (ws w a - 12*ws w b+32*ws w c)/21 = ws w v := by
  rw [linearWholeBand w a b c h k j] at flat
  grind

theorem halfLineCapacity (bd interior W a : Rat)
    (sum : bd=1) (bulk : 4*interior = a*W) :
    bd + interior = 1+a*W/4 := by grind

theorem centerConstantRemoved (whole removed cost : Rat)
    (a : whole=1+cost) (b : removed=whole-1) : removed=cost := by grind

theorem frequencyWidths (b d u x : Rat) (hd : 0≤d)
    (hx : 0≤x) (hx' : x≤b) (l : -d≤u) (r : u≤d) :
    -b*d ≤ x*u ∧ x*u ≤ b*d := by
  have p := Rat.mul_nonneg hx (show 0≤u+d by grind)
  have q := Rat.mul_nonneg hx (show 0≤d-u by grind)
  have s := Rat.mul_nonneg (show 0≤b-x by grind) hd
  grind

theorem compactPowerTail (q p : Int) (alpha : 2*q < 3*p) :
    2*q-3*p < 0 := by omega

theorem squareRootResidual (x y r s c e : Rat) (hc : 0≤c)
    (h : x≤r+e) (k : r≤c*s) (l : s≤y+e) :
    x≤c*y+(1+c)*e := by
  have P := Rat.mul_nonneg hc (show 0≤y+e-s by grind)
  grind

end Bgs.NativePositivePhysicalCouplingWindows
#print axioms Bgs.NativePositivePhysicalCouplingWindows.jacksonPlateau
#print axioms Bgs.NativePositivePhysicalCouplingWindows.jacksonTwoPositiveLaws
#print axioms Bgs.NativePositivePhysicalCouplingWindows.boundedAbsoluteAmplification
#print axioms Bgs.NativePositivePhysicalCouplingWindows.linearWholeBand
#print axioms Bgs.NativePositivePhysicalCouplingWindows.flatFunctionalExact
#print axioms Bgs.NativePositivePhysicalCouplingWindows.halfLineCapacity
#print axioms Bgs.NativePositivePhysicalCouplingWindows.centerConstantRemoved
#print axioms Bgs.NativePositivePhysicalCouplingWindows.frequencyWidths
#print axioms Bgs.NativePositivePhysicalCouplingWindows.compactPowerTail
#print axioms Bgs.NativePositivePhysicalCouplingWindows.squareRootResidual
