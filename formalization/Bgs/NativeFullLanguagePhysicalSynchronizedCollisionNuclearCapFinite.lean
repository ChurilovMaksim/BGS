import Lean

/-! Finite rank exponent arithmetic and trace mass monotonicity only. -/
namespace Bgs.NativeFullLanguagePhysicalSynchronizedCollisionNuclearCapFinite

theorem rankSaving (d : Nat) (h : 0<d) : 0<4*d-d := by omega

theorem lossThenContract (a b c : Nat) (h1 : b≤a) (h2 : c≤b) : c≤a := by omega

theorem fullRankExponentMargin (d : Nat) (h : 0<d) : d<4*d := by omega

end Bgs.NativeFullLanguagePhysicalSynchronizedCollisionNuclearCapFinite
#print axioms Bgs.NativeFullLanguagePhysicalSynchronizedCollisionNuclearCapFinite.rankSaving
#print axioms Bgs.NativeFullLanguagePhysicalSynchronizedCollisionNuclearCapFinite.lossThenContract
