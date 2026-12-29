import Lean

/-! Finite combinatorial controls; the stable rational-character equality,
Schur orthogonality and analytic native estimates remain external. -/
namespace Bgs.NativeLowerSecularRationalCharacterFinite

theorem stableLength (r s L n : Nat) (he : r+s=L) (hn : L+2≤n) :
    (r+1)+(s+1)≤n := by omega

theorem orderedHoleGap (r s n : Nat) (h : r+s+2≤n) :
    s < n-1-r := by omega

theorem outsideHigh (p r n : Nat) (h : r<p) (hn : 1≤n) :
    n-1+p-r≥n := by omega

theorem branchWeight (t l : Rat) (_h : t≤l) : (l+1-l)*(2*t-l)=2*t-l := by grind

theorem hsIntegral : (7:Rat)/192+5/24+3/8=119/192 := by grind

theorem varianceScale (v n : Rat) (h : n*v=2008/105) :
    105*(n*v)=2008 := by grind

end Bgs.NativeLowerSecularRationalCharacterFinite
