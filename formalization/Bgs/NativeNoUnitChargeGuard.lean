import Lean.Elab.Tactic.Omega

namespace Bgs.NativeNoUnitCharge

/-- Count the deleted time slots on each color, including one attachment
for each odd block. All counts are doubled before this cancellation. -/
theorem deleted_slots (m M hp hn sp sn s : Int)
    (hp0 : m = M+2*hp+sp) (hn0 : m=M+2*hn+sn)
    (h : sp+sn=2*s) : m-M=hp+hn+s := by omega

/-- Conditioning all merged pair blocks but no new labels for their
already attached singletons gives this doubled signed exponent. -/
theorem doubled_exponent (m M a s t wp wm W nu n : Int)
    (hM : m-M=a+s) (hW : W=wp+wm) (hn : n=a-wp+2*nu) :
    n-2*m+2*(M-2*nu)-2*wm+2*(W-t)=-a-2*s-2*t+wp-2*nu := by omega

/-- A fixed pure pair cannot use more than the number of pure pairs or
the available coarsening/attachment losses. -/
theorem doubled_rank (a s t wp : Nat) (ha : wp≤a) (ht : wp≤2*t+2*s) :
    wp+max a (2*s+2*t)≤a+2*s+2*t := by omega

/-- Entropy of all cut, attachment and coarsening choices. -/
theorem doubled_entropy (a s t : Nat) :
    6*a+18*s+12*t≤15*max a (2*s+2*t) := by omega

/-- No spurious loss to a half rank occurs at the first nonbase level:
if there are neither odd blocks nor coarsenings, pure pairs come in two colors. -/
theorem first_nonbase (a s t h : Nat)
    (he : s=0 → t=0 → a=2*h) (hz : 0<a+s+t) : 2≤max a (2*s+2*t) := by omega

end Bgs.NativeNoUnitCharge

#print axioms Bgs.NativeNoUnitCharge.deleted_slots
#print axioms Bgs.NativeNoUnitCharge.doubled_exponent
#print axioms Bgs.NativeNoUnitCharge.doubled_rank
#print axioms Bgs.NativeNoUnitCharge.doubled_entropy
#print axioms Bgs.NativeNoUnitCharge.first_nonbase
