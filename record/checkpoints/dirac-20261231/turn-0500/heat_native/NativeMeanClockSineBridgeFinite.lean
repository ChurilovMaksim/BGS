import Lean

/-! Finite algebra of the two-interval clock/Sine bridge: mesoscopic cost,
    exact centered first-moment loss, and sign/spacing localization. The
    saddle, stochastic limit and ergodic theorem are analytic inputs, not
    purported Lean consequences of these identities. -/
namespace Bgs.NativeMeanClockSineBridgeFinite

def total : List Rat → Rat | [] => 0 | x::xs => x+total xs
def size : List Rat → Rat | [] => 0 | _::xs => 1+size xs
def plusPart (x : Rat) : Rat := if x < 0 then 0 else x
def excess : List Rat → Rat | [] => 0 | x::xs => plusPart (x-1)+excess xs
def missing : List Rat → Rat | [] => 0 | x::xs => plusPart (1-x)+missing xs

theorem oneSigned (x : Rat) : plusPart (x-1)-plusPart (1-x)=x-1 := by
 unfold plusPart; split <;> split <;> grind

theorem signedMass (xs : List Rat) : excess xs-missing xs=total xs-size xs := by
 induction xs with
 | nil => simp [excess,missing,total,size]
 | cons x xs ih => simp only [excess,missing,total,size]; have hx := oneSigned x; grind

theorem exactMeanOne (xs : List Rat) (h : total xs=size xs) :
 excess xs+missing xs=2*missing xs := by have hx := signedMass xs; grind

theorem twoIntervals (n t x : Rat) (h : x=n*t) : n*(t+t)=2*x := by grind

theorem derivativeError (v a b e : Rat) (h : (a+b)-v=e) :
 (a+b)-e=v := by grind

theorem nonzeroSignBand (deriv main err : Rat) 
 (e : -main < err) (h : deriv = main+err) : 0 < deriv := by grind

theorem bandScaling (s d c : Rat) (hs : 0<s) (hc : 0<c)
 (h : d*d ≤ s) : (d/(c*s))^2*(c*c*s*s) ≤ s := by
 have hp : 0 < c*s := Lean.Grind.OrderedRing.mul_pos hc hs
 have he : (d/(c*s))^2*(c*c*s*s)=d*d := by grind
 rw [he]; exact h

theorem noTwoPhaseCenters (u v : Rat) (hu : 0 ≤ u) (hv : v ≤ 1) (he : 1 < v-u) : False := by grind

end Bgs.NativeMeanClockSineBridgeFinite
