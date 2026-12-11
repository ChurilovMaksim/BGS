import Lean.Elab.Tactic.Omega

namespace Bgs.NativeSecondClockDephasing

/-- B in units of 1/512 for the lifted two-step integral at
z=(i/4,j/8), with q-coordinate written in eighths. -/
def bare (i j : Int) : Int :=
  let x := 2*i
  let y := 3*x-4*j
  let p := -2*x+3*j
  let z := 3*y-4*p
  let p2 := -2*y+3*p
  (-(3*y*y-2*y*x+3*x*x) -(3*z*z-2*z*y+3*y*y) -8*x*(p2-j)) % 512

/-- Complete representative table, columns q×4, p×8, B×16;
the four fixed repeats and fourteen length-two orbits each appear once. -/
def deckTrials : List (Int × Int × Int) :=
  [(0,0,0),(0,4,0),(2,0,8),(2,4,8),(0,2,4),(2,2,12),
   (0,1,13),(0,7,13),(0,3,5),(0,5,5),
   (1,0,6),(1,4,6),(1,2,10),(1,6,10),
   (1,1,11),(1,3,3),(3,1,11),(3,3,3)]

theorem full_deck_cert :
    deckTrials.length=18 ∧ (deckTrials.all fun v =>
      decide (bare v.1 v.2.1=32*v.2.2))=true := by decide

/-- Stationary B''/π² multiplied by 64·15625; the four inputs
are the q,p derivatives at both visits scaled by 125/π. -/
def jetScale (a p b q : Int) : Int :=
  let x := 4*a-3*p+q
  let y := 4*b-3*q+p
  64*(p*a+q*b) -48*(p*p+q*q)+3*x*x+2*x*y+3*y*y

theorem stationary_jets :
    jetScale 1518 2 (-1582) (-2)=64*2404546 ∧
    jetScale 1542 (-2) (-1558) 2=64*2402626 := by decide

theorem quadratic_split : (2404546:Int)-2402626=1920 ∧
    1920*3125=8*(48:Int)*15625 := by decide

/-- Flat amplitude square numerators (denominator 32), both nonzero Fourier
line weights in the same units, and the scaled Bessel constant. -/
theorem amplitudes :
    (8:Nat)*4+4*4=48 ∧ 48+8=56 ∧
    2*(8^2+4^2)=5*32 := by decide

/-- A very conservative time disk suffices to decide the tiny quadratic split. -/
theorem tail_scale : 4*(10:Nat)^42*10^20 < 10^80 := by decide
end Bgs.NativeSecondClockDephasing
#print axioms Bgs.NativeSecondClockDephasing.full_deck_cert
#print axioms Bgs.NativeSecondClockDephasing.stationary_jets
#print axioms Bgs.NativeSecondClockDephasing.quadratic_split
#print axioms Bgs.NativeSecondClockDephasing.amplitudes
#print axioms Bgs.NativeSecondClockDephasing.tail_scale
