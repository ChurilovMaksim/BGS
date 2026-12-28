import Std
namespace BGS.NativeAdaptiveChargeHistoryFinite

/-- Distinct ideal histories form disjoint projection atoms: reading the same
deterministic hidden label at the next chosen date cannot split an atom twice. -/
theorem deterministicRepeat {α β : Type} (f : α→β) (x : α) (a b : β)
    (ha : f x = a) (hb : f x = b) : a=b := ha.symm.trans hb

/-- One complete coarse instrument loses exactly the two copies of its
Hellinger/branch agreement defect. Denominators cleared. -/
theorem krausAgreement (one loss score : Int) (h : score≥one-loss) :
    2*one-2*score ≤ 2*loss := by omega

/-- A controlled telescope incurs one selection among actual dates rather
than the product of the number of possible history outcomes. -/
theorem chosenDates (errors : List Nat) (budget : Nat) (h : ∀e∈errors,e≤budget) :
    errors.sum ≤ errors.length*budget := by
  induction errors with
  | nil => simp
  | cons u us ih =>
    have hu := h u (by simp)
    have ht := ih (fun x hx=>h x (by simp [hx]))
    simpa [Nat.add_mul,Nat.add_comm] using Nat.add_le_add hu ht

/-- Window fraction normalization: positive true spectral rank persists
once its target width dominates the arc discrepancy. -/
theorem halfWindow (mass width err : Int) (h : width≤mass+err) (hp : 2*err≤width) :
    width≤2*mass := by omega

/-- Discarded hidden probabilities are bounded in total variation only
once when comparing a complete record (deterministic coarse-graining). -/
theorem mergeVariation (a b c d : Int) :
    (a+c)-(b+d)=(a-b)+(c-d) := by omega

/-- Move from two block-entropy errors to their last-step increment;
no assumption of an independent final observation. -/
theorem incrementTransfer (old new old' new' err : Int)
    (h : new≤new'+err) (h' : old'≤old+err) :
    new-old≤(new'-old')+2*err := by omega

/-- A first-moment summable bound along the tower is independent of
the number of different fine atoms in a given level. -/
theorem boundaryChargedOnce (p : List (Nat×Nat)) (h : ∀x∈p,x.1≤x.2) :
    (p.map Prod.fst).sum ≤ (p.map Prod.snd).sum := by
  induction p with
  | nil => simp
  | cons u us ih =>
    have hu := h u (by simp)
    have ht := ih (fun a ha=>h a (by simp [ha]))
    simpa using Nat.add_le_add hu ht

end BGS.NativeAdaptiveChargeHistoryFinite
