import Std

/-! Exact raw Fourier aggregation at the bare map; polynomial Cayley identities.
Matrix exponential specialization, its analytic derivatives and cancellation
of cross sectors are not asserted by these Lean declarations. -/
namespace Bgs.GaloisResponseRaw
set_option maxHeartbeats 0

def rFour (b : Int) : Int :=
  if b.natAbs = 0 then 4
  else if b.natAbs = 1 then 2
  else if b.natAbs = 7 then -2
  else if b.natAbs = 6 ∨ b.natAbs = 8 then -1
  else 0

/-- Two thousand times the real Fourier sum. The two opposite hops are
already added, as their quadratic exponents agree. -/
def q2000 (k : Int) : Int :=
  ((List.range 19).map fun (l : Nat) =>
      let b : Int := Int.ofNat l-9
      let d : Int := (if b.natAbs=7 then 1000 else 0)+50*rFour b-
        (if b=0 then 200 else 0)
      (if 2*b^2=k then d else 0)+(if 2*b^2-1=k then -3*rFour b else 0)).sum

def oddExpected (k : Nat) : Int :=
  match k with
  | 2 => 200 | 72 => -100 | 98 => 1800 | 128 => -100
  | 71 => 6 | 97 => 12 | 127 => 6 | _ => 0

theorem literal_odd_harmonics_through_support :
    (List.range 163).all (fun n =>
      q2000 (n : Int)-q2000 (-(n : Int)) == oddExpected n) = true := by decide

def carrier : List Nat := [2,72,98,128,71,97,127]

theorem all_clock_carrier_finite_guards :
    carrier.all (fun n => n%41 != 0) = true ∧
    4*carrier.length < 41 ∧ (2*128 : Nat) < 41^2 := by decide

/-- Raw Cayley norm and oriented phase identities over arbitrary integral
lifts; reduction mod any odd prime power preserves them. -/
theorem cayley_norm_factor (a b x y : Int) :
    ((1-a)*x-2*b*y)^2-2*(-b*x+(1-a)*y)^2 =
       ((1-a)^2-2*b^2)*(x^2-2*y^2) := by grind

theorem cayley_weyl_phase_factor (a b x y : Int) :
    x*(b*x+a*y)-y*(a*x+2*b*y) = b*(x^2-2*y^2) := by grind

theorem mobius_derivative_numerator (t x : Int) :
    (t+1)*((t-1)*x+t+1)-(t-1)*((t+1)*x+t-1) = 4*t := by grind

/-- Seven-point rational quadrature integrates all monomials through degree
seven exactly, in particular the squared cubic on each fold cell. -/
def quadMoment (k : Nat) : Rat :=
  (41*(0 : Rat)^k + 216*(1/6 : Rat)^k + 27*(2/6 : Rat)^k +
   272*(3/6 : Rat)^k + 27*(4/6 : Rat)^k + 216*(5/6 : Rat)^k +
   41*(1 : Rat)^k)/840

theorem quad_moment_zero : quadMoment 0 = 1 := by unfold quadMoment; grind
theorem quad_moment_one : quadMoment 1 = 1/2 := by unfold quadMoment; grind
theorem quad_moment_two : quadMoment 2 = 1/3 := by unfold quadMoment; grind
theorem quad_moment_three : quadMoment 3 = 1/4 := by unfold quadMoment; grind
theorem quad_moment_four : quadMoment 4 = 1/5 := by unfold quadMoment; grind
theorem quad_moment_five : quadMoment 5 = 1/6 := by unfold quadMoment; grind
theorem quad_moment_six : quadMoment 6 = 1/7 := by unfold quadMoment; grind
theorem quad_moment_seven : quadMoment 7 = 1/8 := by unfold quadMoment; grind

end Bgs.GaloisResponseRaw

#print axioms Bgs.GaloisResponseRaw.literal_odd_harmonics_through_support
#print axioms Bgs.GaloisResponseRaw.all_clock_carrier_finite_guards
#print axioms Bgs.GaloisResponseRaw.cayley_norm_factor
#print axioms Bgs.GaloisResponseRaw.quad_moment_seven
