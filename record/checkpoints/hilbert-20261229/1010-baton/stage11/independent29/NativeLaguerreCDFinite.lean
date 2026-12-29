import Lean

/-! Exact all-order polynomial identity for every rational x, with Laguerre
sequence specified by initial values and the actual recurrence. This does
not formalize any analytic turning, W6 or asymptotic assertion. -/
namespace Bgs.NativeLaguerreCDFinite

def ss (v : Nat → Rat) : Nat → Rat
  | 0 => v 0 * v 0
  | n+1 => ss v n + v (n+1)*v (n+1)

def edge (n x b c : Rat) : Rat :=
  (n+1)^2*(c-b)^2+(n+1)*x*b*c

theorem cdStep (n x a b c : Rat)
    (h : (n+1)*c=(2*n+1-x)*b-n*a) :
    edge n x b c = n^2*(b-a)^2+n*x*a*b + x*b*b := by
  have H : edge n x b c - (n^2*(b-a)^2+n*x*a*b + x*b*b) =
        -(a*n+b-c*n-c)*(a*n-2*b*n+b*x-b+c*n+c) := by
    unfold edge
    grind
  have z : a*n-2*b*n+b*x-b+c*n+c=0 := by grind
  rw [z] at H
  grind

theorem diagonalCD (v : Nat → Rat) (x : Rat)
    (h0 : v 0 = 1) (h1 : v 1 = 1-x)
    (rec : ∀ n : Nat, ((n : Rat)+2)*v (n+2) =
       (2*((n : Rat)+1)+1-x)*v (n+1)-((n : Rat)+1)*v n) :
    ∀ n : Nat, x*ss v n = edge (n : Rat) x (v n) (v (n+1)) := by
  intro n
  induction n with
  | zero =>
    simp only [ss, edge, h0, h1]
    grind
  | succ n ih =>
    have hs : ((n : Rat)+1+1)*v (n+2) =
       (2*((n : Rat)+1)+1-x)*v (n+1)-((n : Rat)+1)*v n := by
      have hh := rec n
      grind
    have H := cdStep ((n : Rat)+1) x (v n) (v (n+1)) (v (n+2)) hs
    simp only [ss]
    unfold edge at *
    grind

end Bgs.NativeLaguerreCDFinite
