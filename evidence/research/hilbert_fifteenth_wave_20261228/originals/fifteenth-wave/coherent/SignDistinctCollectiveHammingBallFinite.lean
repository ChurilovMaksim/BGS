import Std

/-! Narrow algebraic kernels for the sign-distinct collective-total
Hamming-ball reduction: subset IE, opposite-pair factor, half-turn
condition, signed-graph pigeonhole and Cauchy-budget arithmetic. Not a
formalization of the native affine gap, operator Gram estimate or BGS. -/
namespace Bgs.SignDistinctCollectiveHammingBallFinite

/-- Signed sum over all subsets of an n-element matching. At the recursive
step choose or omit a distinguished pair, with opposite signs. -/
def signedSubsetSum : Nat → Int
  | 0 => 1
  | n+1 => signedSubsetSum n - signedSubsetSum n

theorem emptyMatchingSum : signedSubsetSum 0 = 1 := rfl

theorem nonemptyMatchingSum (n : Nat) (hn : 0<n) : signedSubsetSum n=0 := by
  cases n with
  | zero => omega
  | succ k => simp [signedSubsetSum]

/-- Every larger signed class must contain a pair of the same orientation. -/
theorem threeOrientationPigeonhole (a b c : Bool) : a=b ∨ a=c ∨ b=c := by
  cases a <;> cases b <;> cases c <;> decide

/-- The opposite record constraints force zero contribution of all paired
slots, without selecting or averaging their separate offset values. -/
theorem oppositePairSum (xs : List Int) : (xs.map (fun x => x+(-x))).sum=0 := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    simp [ih]
    change a + (-a) = 0
    omega

/-- The common affine success/failure indicator reduces exactly to that of
the singleton sum once the paired contribution is zero. -/
theorem singletonDefect (pairs single a : Int) (hp : pairs=0) :
    (if pairs+single=a then (0:Nat) else 1) = (if single=a then 0 else 1) := by
  simp [hp]

/-- With no singleton, the monomial counts precisely the nonzero target
columns. The total failure count of two successive groups adds. -/
theorem zeroTotalDefect (as bs : List Int) :
    ((as++bs).map (fun a=>if a=0 then (0:Nat) else 1)).sum =
      (as.map (fun a=>if a=0 then (0:Nat) else 1)).sum +
      (bs.map (fun a=>if a=0 then (0:Nat) else 1)).sum := by
  simp

/-- A nontrivial rotation of a full r-cycle has order two exactly at the
half-turn (a doubled displacement wraps once). -/
theorem uniqueHalfTurn (r k : Nat) (hk : k<r) (hp : 0<k) :
    (k+k)%r=0 ↔ k+k=r := by
  constructor
  · intro h
    by_cases hlt : k+k<r
    · rw [Nat.mod_eq_of_lt hlt] at h
      omega
    · have hsmall : k+k-r<r := by omega
      have he : k+k=(k+k-r)+r := by omega
      rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hsmall] at h
      omega
  · intro h
    rw [h,Nat.mod_self]

/-- Half-turn existence forces even cardinality, and the index is unique. -/
theorem halfTurnUnique (r k l : Nat) (hk : k+k=r) (hl : l+l=r) :
    k=l ∧ r%2=0 := by omega

/-- For distinct nonzero centers whose Hamming balls are disjoint, at most
one can contain the zero word (the elementary set-theoretic shadow). -/
theorem disjointZeroExclusion {α : Type} (A B : α → Prop) (zero : α)
    (hd : ∀ a, A a → B a → False) : ¬(A zero ∧ B zero) := by
  intro h; exact hd zero h.1 h.2

/-- Multiplicative cardinality of every defect label implies a lower bound
on the ball cardinality once one fixes a set of L defect dates. -/
theorem fixedDefectLabelPower (N L K : Nat) (hN : 1≤N) (hK : L≤K) :
    N^L≤N^K := Nat.pow_le_pow_right hN hK

end Bgs.SignDistinctCollectiveHammingBallFinite
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.emptyMatchingSum
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.nonemptyMatchingSum
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.threeOrientationPigeonhole
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.oppositePairSum
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.singletonDefect
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.zeroTotalDefect
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.uniqueHalfTurn
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.halfTurnUnique
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.disjointZeroExclusion
#print axioms Bgs.SignDistinctCollectiveHammingBallFinite.fixedDefectLabelPower
