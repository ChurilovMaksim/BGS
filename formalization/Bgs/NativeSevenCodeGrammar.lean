import Lean

namespace BGS.NativeSevenCodeGrammar

/-- Finite deductions of the real Green inequality are supplied as hypotheses.
    This file certifies the propagation of the integer words, not that analytic
    input, the orbit trace expansion, or a spectral assertion. -/
def RightStep (w : Int → Int) (t : Int) : Prop :=
  w t ≠ 0 → w (t + 1) = 0 →
    w (t - 2) = 0 ∧ w (t - 1) = -w t ∧ w (t + 2) = -w t

def LeftStep (w : Int → Int) (t : Int) : Prop :=
  w t ≠ 0 → w (t - 1) = 0 →
    w (t + 2) = 0 ∧ w (t + 1) = -w t ∧ w (t - 2) = -w t

def RightRule (w : Int → Int) : Prop := ∀ t : Int, RightStep w t
def LeftRule (w : Int → Int) : Prop := ∀ t : Int, LeftStep w t

def Triple (w : Int → Int) (t a : Int) : Prop :=
  w t = 0 ∧ w (t + 1) = a ∧ w (t + 2) = -a

theorem tripleNextLocal (w : Int → Int) (t a : Int)
    (hl1 : LeftStep w (t+1)) (hr2 : RightStep w (t+2)) (hl4 : LeftStep w (t+4))
    (ha : a ≠ 0) (h : Triple w t a) :
    Triple w (t + 3) a := by
  rcases h with ⟨h0,h1,h2⟩
  have hn1 : w (t + 1) ≠ 0 := by omega
  have hn2 : w (t + 2) ≠ 0 := by omega
  have h3 : w (t + 3) = 0 := by
    have e0 : t + 1 - 1 = t := by omega
    have e1 : t + 1 + 2 = t + 3 := by omega
    rw [← e1]
    exact (hl1 hn1 (by simpa only [e0] using h0)).1
  have h4 : w (t + 4) = a := by
    have e0 : t + 2 + 1 = t + 3 := by omega
    have e1 : t + 2 + 2 = t + 4 := by omega
    have h' := (hr2 hn2 (by simpa only [e0] using h3)).2.2
    rw [e1, h2] at h'
    omega
  have h5 : w (t + 5) = -a := by
    have hn4 : w (t + 4) ≠ 0 := by omega
    have e0 : t + 4 - 1 = t + 3 := by omega
    have e1 : t + 4 + 1 = t + 5 := by omega
    have h' := (hl4 hn4 (by simpa only [e0] using h3)).2.1
    rw [e1,h4] at h'
    exact h'
  refine ⟨h3, ?_, ?_⟩
  · have e : t + 3 + 1 = t + 4 := by omega
    simpa only [e] using h4
  · have e : t + 3 + 2 = t + 5 := by omega
    simpa only [e] using h5

theorem tripleNext (w : Int → Int) (hr : RightRule w) (hl : LeftRule w)
    (t a : Int) (ha : a ≠ 0) (h : Triple w t a) :
    Triple w (t + 3) a :=
  tripleNextLocal w t a (hl (t+1)) (hr (t+2)) (hl (t+4)) ha h

theorem triplePrevLocal (w : Int → Int) (t a : Int)
    (hl1 : LeftStep w (t+1)) (hrm1 : RightStep w (t-1))
    (ha : a ≠ 0) (h : Triple w t a) :
    Triple w (t - 3) a := by
  rcases h with ⟨h0,h1,h2⟩
  have hn1 : w (t + 1) ≠ 0 := by omega
  have hm1 : w (t - 1) = -a := by
    have e0 : t + 1 - 1 = t := by omega
    have e1 : t + 1 - 2 = t - 1 := by omega
    have h' := (hl1 hn1 (by simpa only [e0] using h0)).2.2
    rwa [e1,h1] at h'
  have hnm1 : w (t - 1) ≠ 0 := by omega
  have et : t - 1 + 1 = t := by omega
  obtain ⟨hm3,hm2,_⟩ := hrm1 hnm1 (by simpa only [et] using h0)
  rw [hm1] at hm2
  have e0 : t - 1 - 2 = t - 3 := by omega
  have e1 : t - 1 - 1 = t - 3 + 1 := by omega
  have e2 : t - 3 + 2 = t - 1 := by omega
  exact ⟨by simpa only [e0] using hm3,
         by rw [e1] at hm2; omega,
         by simpa only [e2] using hm1⟩

theorem triplePrev (w : Int → Int) (hr : RightRule w) (hl : LeftRule w)
    (t a : Int) (ha : a ≠ 0) (h : Triple w t a) :
    Triple w (t - 3) a :=
  triplePrevLocal w t a (hl (t+1)) (hr (t-1)) ha h

theorem anchoredBilateral (w : Int → Int) (hr : RightRule w) (hl : LeftRule w)
    (t a : Int) (ha : a ≠ 0) (h : Triple w t a) :
    ∀ n : Nat, Triple w (t + 3 * (n : Int)) a ∧ Triple w (t - 3 * (n : Int)) a := by
  intro n
  induction n with
  | zero => simpa using And.intro h h
  | succ n ih =>
    have e1 : t + 3 * ((n+1 : Nat) : Int) = t + 3 * (n : Int) + 3 := by omega
    have e2 : t - 3 * ((n+1 : Nat) : Int) = t - 3 * (n : Int) - 3 := by omega
    rw [e1,e2]
    exact ⟨tripleNext w hr hl _ a ha ih.1, triplePrev w hr hl _ a ha ih.2⟩

theorem mixedAnchors (w : Int → Int) (hr : RightRule w) (hl : LeftRule w)
    (hm : ∃ t, (w t = 0 ∧ w (t+1) ≠ 0) ∨ (w t ≠ 0 ∧ w (t+1) = 0)) :
    ∃ t a, a ≠ 0 ∧ ∀ n : Nat,
      Triple w (t + 3 * (n : Int)) a ∧ Triple w (t - 3 * (n : Int)) a := by
  obtain ⟨t, h | h⟩ := hm
  · obtain ⟨h0,h1⟩ := h
    let a := w (t+1)
    have ha : a ≠ 0 := h1
    have e0 : t+1-1=t := by omega
    have at2 : w (t+2)=-a := by
      have h' := (hl (t+1) h1 (by simpa only [e0] using h0)).2.1
      have e : t+1+1=t+2 := by omega
      rw [e] at h'
      exact h'
    exact ⟨t,a,ha,anchoredBilateral w hr hl t a ha ⟨h0,rfl,at2⟩⟩
  · obtain ⟨ht,h1⟩ := h
    let a := -w t
    have ha : a ≠ 0 := by dsimp [a]; omega
    obtain ⟨h0,hmid,_⟩ := hr t ht h1
    have e0 : t-2+1=t-1 := by omega
    have e1 : t-2+2=t := by omega
    have h' : Triple w (t-2) a := by
      exact ⟨h0, by simpa only [e0] using hmid, by rw [e1]; dsimp [a]; omega⟩
    exact ⟨t-2,a,ha,anchoredBilateral w hr hl (t-2) a ha h'⟩

theorem mixedIsThreePeriodic (w : Int → Int) (hr : RightRule w) (hl : LeftRule w)
    (hm : ∃ t, (w t = 0 ∧ w (t+1) ≠ 0) ∨ (w t ≠ 0 ∧ w (t+1) = 0)) :
    ∃ t a, a ≠ 0 ∧ (∀ n : Int, Triple w (t + 3*n) a) ∧ (∀ z, w (z+3)=w z) := by
  obtain ⟨t,a,ha,hh⟩ := mixedAnchors w hr hl hm
  have hz : ∀ n : Int, Triple w (t + 3*n) a := by
    intro n
    by_cases h : 0 ≤ n
    · have e : (n.toNat : Int) = n := by omega
      exact e ▸ (hh n.toNat).1
    · have e : t - 3*((-n).toNat : Int) = t + 3*n := by omega
      exact e ▸ (hh (-n).toNat).2
  refine ⟨t,a,ha,hz,?_⟩
  intro z
  let n : Int := (z-t)/3
  let u := t+3*n
  let d := z-u
  have hd : 0 ≤ d ∧ d < 3 := by dsimp [d,u,n]; omega
  have h0 : Triple w u a := hz n
  have e3 : t+3*(n+1)=u+3 := by dsimp [u]; omega
  have h1 : Triple w (u+3) a := by rw [← e3]; exact hz (n+1)
  rcases h0 with ⟨h0a,h0b,h0c⟩
  rcases h1 with ⟨h1a,h1b,h1c⟩
  by_cases hzero : d=0
  · have e : z=u := by dsimp [d] at hzero; omega
    rw [e,h1a,h0a]
  · by_cases hone : d=1
    · have e : z=u+1 := by dsimp [d] at hone; omega
      have e' : z+3=u+3+1 := by omega
      rw [e',e,h1b,h0b]
    · have e : z=u+2 := by dsimp [d] at hd hzero hone; omega
      have e' : z+3=u+3+2 := by omega
      rw [e',e,h1c,h0c]

theorem noMixed (w : Int → Int)
    (hRange : ∀ t, -1 ≤ w t ∧ w t ≤ 1)
    (hSame : ∀ t, w t ≠ 0 → w (t+1) ≠ w t)
    (hn : ¬∃ t, (w t = 0 ∧ w (t+1) ≠ 0) ∨ (w t ≠ 0 ∧ w (t+1) = 0)) :
    (∀ t, w t = 0) ∨ (∀ t, w t ≠ 0 ∧ w (t+1) = -w t) := by
  have zz : ∀ t, w t = 0 ↔ w (t+1) = 0 := by
    intro t
    constructor
    · intro hz
      by_cases hh : w (t+1) = 0
      · exact hh
      · exact False.elim (hn ⟨t,Or.inl ⟨hz,hh⟩⟩)
    · intro hz
      by_cases hh : w t = 0
      · exact hh
      · exact False.elim (hn ⟨t,Or.inr ⟨hh,hz⟩⟩)
  by_cases some : ∃ t, w t = 0
  · left
    obtain ⟨t,ht⟩ := some
    have right : ∀ n : Nat, w (t + (n:Int)) = 0 := by
      intro n
      induction n with
      | zero => simpa using ht
      | succ n ih =>
        have e : t + ((n+1 : Nat):Int) = t + (n:Int) + 1 := by omega
        rw [e]
        exact (zz _).mp ih
    have leftward : ∀ n : Nat, w (t - (n:Int)) = 0 := by
      intro n
      induction n with
      | zero => simpa using ht
      | succ n ih =>
        have e : t - ((n+1 : Nat):Int) + 1 = t - (n:Int) := by omega
        exact (zz _).mpr (by simpa only [e] using ih)
    intro z
    by_cases hz : t ≤ z
    · have e : t + ((z-t).toNat:Int) = z := by omega
      exact e ▸ right (z-t).toNat
    · have e : t - ((t-z).toNat:Int) = z := by omega
      exact e ▸ leftward (t-z).toNat
  · right
    intro t
    have nt : w t ≠ 0 := fun h => some ⟨t,h⟩
    have nt1 : w (t+1) ≠ 0 := fun h => some ⟨t+1,h⟩
    exact ⟨nt, by have ht := hRange t; have ht1 := hRange (t+1); have hneq := hSame t nt; omega⟩

theorem classify (w : Int → Int) (hr : RightRule w) (hl : LeftRule w)
    (hRange : ∀ t, -1 ≤ w t ∧ w t ≤ 1)
    (hSame : ∀ t, w t ≠ 0 → w (t+1) ≠ w t) :
    (∀ t, w t = 0) ∨ (∀ t, w t ≠ 0 ∧ w (t+1) = -w t) ∨
      ∃ t a, a ≠ 0 ∧ (∀ n : Int, Triple w (t + 3*n) a) ∧ (∀ z, w (z+3)=w z) := by
  by_cases hm : ∃ t, (w t = 0 ∧ w (t+1) ≠ 0) ∨ (w t ≠ 0 ∧ w (t+1) = 0)
  · exact Or.inr (Or.inr (mixedIsThreePeriodic w hr hl hm))
  · rcases noMixed w hRange hSame hm with h | h
    · exact Or.inl h
    · exact Or.inr (Or.inl h)

end BGS.NativeSevenCodeGrammar

