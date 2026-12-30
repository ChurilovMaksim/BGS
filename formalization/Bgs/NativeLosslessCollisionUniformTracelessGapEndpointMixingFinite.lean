import Lean
namespace Bgs.NativeLosslessCollisionUniformTracelessGapEndpointMixingFinite
/-! Finite boundary/middle partition arithmetic only. -/
theorem middleLength (r L : Nat) (h : 2*L≤r) : L+(r-2*L)+L=r := by omega
theorem positiveGap (r L : Nat) (h : 2*L<r) : 0<r-2*L := by omega
end Bgs.NativeLosslessCollisionUniformTracelessGapEndpointMixingFinite
#print axioms Bgs.NativeLosslessCollisionUniformTracelessGapEndpointMixingFinite.middleLength
