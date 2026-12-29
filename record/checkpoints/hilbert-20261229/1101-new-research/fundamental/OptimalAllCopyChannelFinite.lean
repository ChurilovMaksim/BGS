import Lean

/-! Finite algebra of the leading central power, their first Laguerre
    duals, the convex-hull Casimir inequality and the signed-witness
    moment cancellation. Not a formalization of log-Sobolev or the
    asymptotic fixed-alphabet design. -/
namespace Bgs.OptimalAllCopyChannelFinite

def fact : Nat → Int
 | 0 => 1
 | n+1 => (Int.ofNat (n+1))*fact n

theorem secondLaguerre :
 fact 2-4*fact 1+2*fact 0=0 ∧
 fact 3-4*fact 2+2*fact 1=0 ∧
 fact 4-4*fact 3+2*fact 2=4 := by decide

theorem thirdLaguerre :
 fact 3-9*fact 2+18*fact 1-6*fact 0=0 ∧
 fact 4-9*fact 3+18*fact 2-6*fact 1=0 ∧
 fact 5-9*fact 4+18*fact 3-6*fact 2=0 ∧
 fact 6-9*fact 5+18*fact 4-6*fact 3=36 := by decide

/-- If weighted degree s on each shore uses one index of order at
    least two, that monomial has fewer than 2s bare trace factors. -/
theorem leadingCentralCount (left right s : Nat) (hl : left<s) (hr : right≤s) :
 left+right<2*s := by omega

theorem slotsTwo (a b : Rat) : 2*(a*a+b*b)-(a+b)^2=(a-b)^2 := by grind

theorem monicSignature (a b d0 d1 d2 : Rat)
 (h0 : d0=0) (h1 : d1=0) (h2 : d2=1) :
 a*d0+b*d1+d2=1 := by grind

/-- Eliminate both signed moment constraints to give the positive
    normalizer of the two-switch limiting profile. -/
theorem doubleSwitch (a b u v : Rat)
 (hn : u-v=1/2) (hm : a*u=b*v) :
 2-2*((a*a+2*a+2)*u-(b*b+2*b+2)*v)=2*a*u*(b-a) := by
 have hprod := congrArg (fun x : Rat => b*x) hm
 grind

end Bgs.OptimalAllCopyChannelFinite
