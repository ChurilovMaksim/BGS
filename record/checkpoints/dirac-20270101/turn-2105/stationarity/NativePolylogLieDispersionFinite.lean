import Std
/-! Finite algebraic kernels for the polylogarithmic native shear-scale bookkeeping. -/
namespace NativePolylogLieDispersionFinite
/-- Three-dimensional union is not used: local two-grid pair counts are fourth powers. -/
theorem pairGridCount (r : Nat) : (r*r)*(r*r)=r*r*r*r := by grind
/-- The selected common probability shift multiplier telescopes after two steps. -/
theorem shiftTelescope (z : Rat) : (z*z-1)=(z-1)+z*(z-1) := by grind
/-- Exact grid exponent margin after the Markov union. -/
theorem gridMargin (a : Int) (h : a>0) : 1+244*a-(246*a+10)<0 := by omega
/-- Exact rounding exponent. -/
theorem roundingMargin : (-40 : Int)+6 = -34 := by omega
/-- Profile lattice word, logarithmic grid power. -/
theorem profileMargin : (4 : Rat)/100-1/10 = -6/100 := by native_decide
/-- Fixed torsion neighborhood phase margin under the selected time scale. -/
theorem torsionMargin : (2 : Rat)/1000-1/20 = -48/1000 := by native_decide
end NativePolylogLieDispersionFinite
