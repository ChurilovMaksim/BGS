import Std
/-! Classical coefficient arithmetic and exact finite seven-symbol guards.
The semiclassical calculus and asymptotic operator statements are not
formally checked here. -/
namespace Bgs.NativeSharpItinerary

def stencil (a b c : Int) : Int := a - 6*b + c

theorem elimination (a b c d e f g : Int) :
  35 * stencil c d e =
    a+g-198*d-stencil a b c-6*stencil b c d-6*stencil d e f-stencil e f g := by
  unfold stencil
  omega

/-- Cleared integer coefficients of the padded contradiction, allowing
an error w ≤1/100 at every stencil, a much larger value than native. -/
theorem paddedMargin : 200 * 51 + 49 < 105 * 100 := by decide

def forcing (a b c : Nat) := (a+b+c)%7
def bad (w : List Nat) : Bool :=
  match w with
  | [a,b,c,d,e,f,g] =>
    forcing a b c == 0 && forcing b c d == 0 &&
    (forcing c d e == 3 || forcing c d e == 4) &&
    forcing d e f == 0 && forcing e f g == 0
  | _ => false

def word (a b s : Nat) :=
  [a,b,(14-a-b)%7,a,(b+s)%7,(21-a-b-s)%7,a]

def menu := (List.range 7).flatMap (fun a =>
  (List.range 7).flatMap (fun b => [word a b 3, word a b 4]))

theorem distinctMenu : menu.eraseDups.length = 98 := by decide
theorem allGuards : menu.all bad = true := by decide
theorem singleReturn : menu.all (fun w => w.head? == w.getLast?) = true := by decide

#print axioms elimination
#print axioms paddedMargin
#print axioms distinctMenu
#print axioms allGuards
#print axioms singleReturn
end Bgs.NativeSharpItinerary
