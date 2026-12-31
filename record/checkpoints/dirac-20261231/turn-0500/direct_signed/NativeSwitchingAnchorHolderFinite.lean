import Std

/-! Finite explicit switching and three-way equal-weight Hölder kernels.
The projective/limiting assertions remain separate from this arithmetic. -/
namespace Bgs.NativeSwitchingAnchorHolderFinite

/-- Exact, nonnegative sorted three-input AM–GM margin. This is the cubic
local arithmetic used on the selected three causal tapes, not a future
word-wise choice of three budgets. -/
theorem sortedThreeMargin (x a b : Nat) :
  (x+(x+a)+(x+a+b))^3 = 27*x*(x+a)*(x+a+b) +
           9*x*(a*a+a*b+b*b) + (2*a+b)^3 := by grind

theorem sortedThreeAMGM (x a b : Nat) :
    27*x*(x+a)*(x+a+b)≤(x+(x+a)+(x+a+b))^3 := by
  rw [sortedThreeMargin]; omega

/-- Three distinct possible fixed-budget witnesses may be selected differently
at every node. The same chosen witness controls *both* children of the node. -/
inductive Pick | left | middle | right

def mass (p : List Bool→Nat) : Nat → List Bool → Nat
  | 0,w => p w
  | h+1,w => mass p h (false::w)+mass p h (true::w)

theorem switchingPrefix (p : List Bool→Nat) (pick : List Bool→Pick)
    (certificate : Pick→List Bool→Nat)
    (both : ∀ w, p (false::w)+p (true::w)≤certificate (pick w) w)
    (L : ∀ w, pick w=Pick.left → certificate Pick.left w≤p w)
    (M : ∀ w, pick w=Pick.middle → certificate Pick.middle w≤p w)
    (R : ∀ w, pick w=Pick.right → certificate Pick.right w≤p w)
    (h : Nat) (w : List Bool) : mass p h w≤p w := by
  induction h generalizing w with
  | zero => simp [mass]
  | succ h ih =>
    simp only [mass]
    have f:=ih (false::w)
    have t:=ih (true::w)
    have c:=both w
    cases e : pick w with
    | left => rw [e] at c; have q:=L w e; omega
    | middle => rw [e] at c; have q:=M w e; omega
    | right => rw [e] at c; have q:=R w e; omega

end Bgs.NativeSwitchingAnchorHolderFinite
