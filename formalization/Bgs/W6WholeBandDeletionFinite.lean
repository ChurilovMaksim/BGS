import Std
/-! Finite algebraic kernels for the weighted deletion proof; no analytic norm or limit axiom. -/
namespace Bgs.W6WholeBandDeletion

def fall : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n+1, k+1 => (n+1)*fall n k

/-- The noncommitted positive slot can be chosen before or after d paired slots. -/
theorem fallingDeletion (n k : Nat) : (n+1)*fall n k=(n+1-k)*fall (n+1) k := by
  induction k generalizing n with
  | zero => simp [fall]
  | succ k ih =>
    cases n with
    | zero => simp [fall]
    | succ n =>
      have h:=congrArg (fun x : Nat => (n+1+1)*x) (ih n)
      simpa [fall,Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using h

/-- Euler slot-deletion identity for a complete (t−1)^d basis coefficient. Other-shore
and factorial clearing factors can be put in h. It is not a Laguerre-zero assumption. -/
theorem scaledEulerBasis (p d s h : Nat) (hd : d≤p) :
  (p+1)*s*(fall p d*s^(p-d)*h)=(p+1-d)*(fall (p+1) d*s^(p+1-d)*h) := by
  have exp : p+1-d=(p-d)+1 := by omega
  have eq:=congrArg (fun n : Nat => n*(s^(p-d)*s*h)) (fallingDeletion p d)
  rw [exp,Nat.pow_succ]
  rw [exp] at eq
  simpa [Nat.mul_comm,Nat.mul_left_comm,Nat.mul_assoc] using eq

/-- Relative cost multiplies with the number of lost slots; any unchanged factor has
power zero regardless of the total number of clocks. -/
structure Component where
  low : Nat
  full : Nat
  radius : Nat
  removed : Nat

theorem localSlotProduct (xs : List Component)
    (h : ∀ x ∈ xs, x.low ≤ x.radius^x.removed*x.full) :
    (xs.map (·.low)).prod ≤ (xs.map (fun x=>x.radius^x.removed)).prod*(xs.map (·.full)).prod := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx:=h x (by simp)
    have ht:=ih (fun u hu => h u (by simp [hu]))
    have hp:=Nat.mul_le_mul hx ht
    simpa [Nat.mul_comm,Nat.mul_left_comm,Nat.mul_assoc] using hp

def localMatches (xs : List (Nat×Nat)) : Nat := (xs.map (fun x=>min x.1 x.2)).sum

theorem availableGlobally (xs : List (Nat×Nat)) :
    localMatches xs ≤ min (xs.map Prod.fst).sum (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp [localMatches]
  | cons x xs ih =>
    have h₁:=Nat.le_trans ih (Nat.min_le_left _ _)
    have h₂:=Nat.le_trans ih (Nat.min_le_right _ _)
    have h₃:=Nat.min_le_left x.1 x.2
    have h₄:=Nat.min_le_right x.1 x.2
    simp only [localMatches,List.map_cons,List.sum_cons] at *
    omega

/-- Full multiset matching count splits without underflow or witness overcount. -/
theorem exactExtraShared (xs : List (Nat×Nat)) :
    let g:=min (xs.map Prod.fst).sum (xs.map Prod.snd).sum
    g=localMatches xs+(g-localMatches xs) := by
  have := availableGlobally xs
  omega

end Bgs.W6WholeBandDeletion
#print axioms Bgs.W6WholeBandDeletion.fallingDeletion
#print axioms Bgs.W6WholeBandDeletion.scaledEulerBasis
#print axioms Bgs.W6WholeBandDeletion.localSlotProduct
#print axioms Bgs.W6WholeBandDeletion.availableGlobally
#print axioms Bgs.W6WholeBandDeletion.exactExtraShared
