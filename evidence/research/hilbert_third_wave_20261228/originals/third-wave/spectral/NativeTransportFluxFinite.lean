import Lean

/-! Exact rational/integer kernels of the native Cartan transport profile,
flux concentration and protected phase arithmetic. No assertion that the
stationary weak law, reference DPP or analytic trace is formalized here. -/
namespace Bgs.NativeTransportFluxFinite

/-- The Jensen pair-count bound controls every choice of interval center. -/
theorem concentration (p η x : Rat) (hη : 0 ≤ η) (hx : 0 ≤ x)
    (h : p*p ≤ η*p+x*x) : p ≤ η+x := by
  by_cases hp : p ≤ η+x
  · exact hp
  have hp' : η+x < p := by grind
  have ab := Rat.mul_nonneg hη hx
  have hz : 0 < (p-η-x)*(p+x) := by
    exact Rat.mul_pos (by grind) (by grind)
  grind

/-- At the strict error threshold 1/43, the base-41 nearest-integer winding
cannot jump across adjacent exponent levels. -/
theorem nearestError (e en : Rat) (k : Int)
    (he : -1/43 ≤ e ∧ e ≤ 1/43) (hn : -1/43 ≤ en ∧ en ≤ 1/43)
    (hk : (k:Rat)=41*e-en) : k=0 := by
  have h1 : (-1:Rat)<(k:Rat) := by grind
  have h2 : (k:Rat)<(1:Rat) := by grind
  have h1i : (-1:Int)<k := Rat.intCast_lt_intCast.mp (by simpa using h1)
  have h2i : k<(1:Int) := Rat.intCast_lt_intCast.mp (by simpa using h2)
  omega

/-- The sinusoidal estimates with pi<4 leave a strictly positive margin;
the kick is the exact decimal rational 10^-80. -/
def tau : Rat := 1/(10^80)
theorem traceMargin42 : (237/10000:Rat) < 1/42-16/(6*(42:Rat)^3)-3*tau/500 := by
  unfold tau
  grind

theorem traceMargin43 : (232/10000:Rat) < 1/43-16/(6*(43:Rat)^3)-3*tau/500 := by
  unfold tau
  grind

/-- At half pitch, the coarse-tooth multiplicity tail gives the stated
strictly positive compulsory long-match fraction. -/
theorem halfPitchDeficit : ((8:Rat)/41)/(41/5)=40/1681 ∧ (2379/100000:Rat)<40/1681 := by
  grind

/-- The geometric multiplicity tail is stable under removing one level. -/
theorem tailMassStep (h : Rat) :
    (40/41:Rat)*(8*(h+1))+(1/41)*(8*(h+1)+41/5)=8*h+41/5 := by grind

#print axioms concentration
#print axioms nearestError
#print axioms traceMargin42
#print axioms traceMargin43
#print axioms halfPitchDeficit
#print axioms tailMassStep
end Bgs.NativeTransportFluxFinite
