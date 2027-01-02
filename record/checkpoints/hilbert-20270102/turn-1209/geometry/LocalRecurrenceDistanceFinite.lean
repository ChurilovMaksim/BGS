import Lean

/-! Exact row-injection certificate and arithmetic interval core, not the LW or hyperbolic theorem. -/
namespace Bgs.LocalRecurrence

/-- All disjoint injective blocks witness a different nonzero entry for the *same* filter. -/
theorem witnessesInDisjointBlocks {Centers Rows Values : Type} (win : Centers → Rows → Prop)
    (value : Rows → Values) (zero : Values)
    (existsRow : ∀ c, ∃ t, win c t ∧ value t ≠ zero)
    (disjoint : ∀ c d t, win c t → win d t → c=d) :
    ∃ f : Centers → Rows, (∀ a b, f a=f b → a=b) ∧ (∀ c, win c (f c) ∧ value (f c)≠zero) := by
  classical
  let f (c : Centers) := Classical.choose (existsRow c)
  have hc : ∀ c, win c (f c) ∧ value (f c)≠zero := fun c => Classical.choose_spec (existsRow c)
  refine ⟨f, ?_, hc⟩
  intro a b hab
  exact disjoint a b (f b) (hab ▸ (hc a).1) (hc b).1

theorem smallMultiple (z q v : Int) (hq : 0<q) (hlo : -q<v) (hhi : v<q)
    (h : z*q=v) : v=0 := by
  have hn : 0≤q := by omega
  by_cases hp : z>0
  · have hh := Int.mul_le_mul_of_nonneg_right (show (1:Int)≤z by omega) hn
    rw [Int.one_mul] at hh
    omega
  · by_cases hm : z<0
    · have hh := Int.mul_le_mul_of_nonneg_right (show z≤(-1:Int) by omega) hn
      rw [Int.neg_one_mul] at hh
      omega
    · have hz : z=0 := by omega
      simp [hz] at h
      omega

/-- All valuations above the local cut are multiples of ONE lattice, so at most one fits. -/
theorem oneHighCenter (a b x y q t : Int) (h : b-a<q)
    (hx : a≤x ∧ x≤b) (hy : a≤y ∧ y≤b) (hd : t*q=x-y) : x=y := by
  have hq : 0<q := by omega
  have hv := smallMultiple t q (x-y) hq (by omega) (by omega) hd
  omega

theorem roundedCentersSeparate (a b qa qb twoT P : Int)
    (ha : -1≤qa-(twoT-a) ∧ qa-(twoT-a)≤1)
    (hb : -1≤qb-(twoT-b) ∧ qb-(twoT-b)≤1) (hp : a+P≤b) : P-2≤qa-qb := by omega

theorem wholeBlockFits (l center lo hi t j B p : Int) (h : l=center+t+j)
    (ht : -B≤t ∧ t≤B) (hj : 0≤j ∧ j<p)
    (hl : lo+B≤center) (hu : center+B+p-1≤hi) : lo≤l ∧ l≤hi := by omega

theorem survivingFraction (initial low high E : Int)
    (hi : E≤2*initial) (hl : 10*low≤E) (hh : 10*high≤E) : 10*(initial-low-high)≥3*E := by omega

#print axioms witnessesInDisjointBlocks
#print axioms smallMultiple
#print axioms oneHighCenter
#print axioms roundedCentersSeparate
#print axioms wholeBlockFits
#print axioms survivingFraction
end Bgs.LocalRecurrence
