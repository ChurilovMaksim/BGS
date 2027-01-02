import Std
/-! Full order-map exchange behind pinned Gelfand–Tsetlin log-concavity.
The vertices and comparison relation are arbitrary (a triangular GT array is
one special case). We prove a genuine injective map of ordered pairs, preserve
each comparison and every pinned top entry, and move the two marked bottom
values to their common midpoint. No finiteness is needed for the injection
itself. Entropy, representation disintegration and the limiting Haar variance
are analytic parts of the companion manuscript. -/
namespace BGS.OnePortSharp

variable {ι : Type}

def Ordered (e : ι → ι → Prop) (x : ι → Int) : Prop :=
  ∀ i j, e i j → x i ≤ x j

def Forcing (e : ι → ι → Prop) (x y : ι → Int) (i j : ι) : Prop :=
  e i j ∧ max (x i) (y i) > min (x j) (y j)

inductive Reach (e : ι → ι → Prop) (r : ι) : ι → Prop
 | root : Reach e r r
 | next {i j : ι} : Reach e r i → e i j → Reach e r j
 | prev {i j : ι} : Reach e r j → e i j → Reach e r i

def InComponent (e : ι → ι → Prop) (r : ι) (x y : ι → Int) (i : ι) : Prop :=
  Reach (Forcing e x y) r i

noncomputable def sw (s : ι → Prop) (x y : ι → Int) (i : ι) : Int := by
  classical
  exact if s i then y i else x i

theorem forcingOrientation {e : ι → ι → Prop} {x y : ι → Int}
    (hx : Ordered e x) (hy : Ordered e y) {i j : ι}
    (he : Forcing e x y i j) : (x i ≤ y i ↔ x j ≤ y j) := by
  obtain ⟨he,h⟩ := he
  have ha := hx i j he
  have hb := hy i j he
  omega

theorem orientationOnComponent {e : ι → ι → Prop} {x y : ι → Int}
    (hx : Ordered e x) (hy : Ordered e y) (r i : ι) (hi : InComponent e r x y i) :
    (x r ≤ y r ↔ x i ≤ y i) := by
  induction hi with
  | root => exact Iff.rfl
  | next _ he ih => exact ih.trans (forcingOrientation hx hy he)
  | prev _ he ih => exact ih.trans (forcingOrientation hx hy he).symm

theorem boundaryFree {e : ι → ι → Prop} (x y : ι → Int) (r i j : ι) (he : e i j)
    (hc : ¬(InComponent e r x y i ↔ InComponent e r x y j)) :
    max (x i) (y i) ≤ min (x j) (y j) := by
  apply Int.le_of_not_gt
  intro h
  have hf : Forcing e x y i j := ⟨he,h⟩
  apply hc
  exact ⟨fun hi => Reach.next hi hf, fun hj => Reach.prev hj hf⟩

theorem switchedOrder {e : ι → ι → Prop} {x y : ι → Int}
    (hx : Ordered e x) (hy : Ordered e y) (r : ι) :
    Ordered e (sw (InComponent e r x y) x y) ∧
    Ordered e (sw (InComponent e r x y) y x) := by
  classical
  constructor <;> intro i j he <;>
   have ha := hx i j he <;> have hb := hy i j he <;>
   by_cases hi : InComponent e r x y i <;> by_cases hj : InComponent e r x y j <;>
   simp only [sw, hi, hj, if_true, if_false] <;> first | assumption |
    (have hc := boundaryFree x y r i j he (by simp [hi,hj]); omega)

theorem switchForcing (e : ι → ι → Prop) (s : ι → Prop) (x y : ι → Int) :
    Forcing e (sw s x y) (sw s y x) = Forcing e x y := by
  classical
  funext i j
  apply propext
  by_cases hi : s i <;> by_cases hj : s j <;>
   simp [Forcing, sw, hi,hj, Int.max_comm, Int.min_comm]

theorem switchTwice (s : ι → Prop) (x y : ι → Int) :
    sw s (sw s x y) (sw s y x) = x := by
  classical
  funext i
  by_cases hi : s i <;> simp [sw,hi]

noncomputable def raw (e : ι → ι → Prop) (r : ι) (p : (ι → Int) × (ι → Int)) :
    (ι → Int) × (ι → Int) :=
  let s := InComponent e r p.1 p.2
  (sw s p.1 p.2, sw s p.2 p.1)

theorem rawInvolutive (e : ι → ι → Prop) (r : ι) (p : (ι → Int) × (ι → Int)) :
    raw e r (raw e r p)=p := by
  let s := InComponent e r p.1 p.2
  have hm : InComponent e r (sw s p.1 p.2) (sw s p.2 p.1) = s := by
    funext i
    unfold InComponent s
    rw [switchForcing]
    rfl
  change (sw (InComponent e r (sw s p.1 p.2) (sw s p.2 p.1))
             (sw s p.1 p.2) (sw s p.2 p.1),
          sw (InComponent e r (sw s p.1 p.2) (sw s p.2 p.1))
             (sw s p.2 p.1) (sw s p.1 p.2)) = p
  rw [hm, switchTwice, switchTwice]

def raise (p : (ι → Int) × (ι → Int)) : (ι → Int) × (ι → Int) :=
  (fun i => p.1 i + 1, p.2)

def lower (p : (ι → Int) × (ι → Int)) : (ι → Int) × (ι → Int) :=
  (fun i => p.1 i - 1, p.2)

theorem raiseLower (p : (ι → Int) × (ι → Int)) : raise (lower p)=p := by
  rcases p with ⟨x,y⟩
  simp [raise, lower]
theorem lowerRaise (p : (ι → Int) × (ι → Int)) : lower (raise p)=p := by
  rcases p with ⟨x,y⟩
  simp [raise, lower]

noncomputable def exchange (e : ι → ι → Prop) (r : ι) (p : (ι → Int) × (ι → Int)) :
    (ι → Int) × (ι → Int) := lower (raw e r (raise p))

theorem exchangeInvolutive (e : ι → ι → Prop) (r : ι) (p : (ι → Int) × (ι → Int)) :
    exchange e r (exchange e r p)=p := by
  simp only [exchange, raiseLower, rawInvolutive, lowerRaise]

theorem exchangeInjective (e : ι → ι → Prop) (r : ι)
    (p q : (ι → Int) × (ι → Int)) (he : exchange e r p=exchange e r q) : p=q := by
  calc p = exchange e r (exchange e r p) := (exchangeInvolutive ..).symm
       _ = exchange e r (exchange e r q) := congrArg (exchange e r) he
       _ = q := exchangeInvolutive ..

theorem actualPinnedExchange (e : ι → ι → Prop) (r : ι) (top : ι → Prop)
    (x y pins : ι → Int) (m : Int) (hx : Ordered e x) (hy : Ordered e y)
    (hx0 : x r=m-1) (hy0 : y r=m+1)
    (ht : ∀ i, top i → x i=pins i ∧ y i=pins i) :
    let p := exchange e r (x,y)
    Ordered e p.1 ∧ Ordered e p.2 ∧ p.1 r=m ∧ p.2 r=m ∧
      ∀ i, top i → p.1 i=pins i ∧ p.2 i=pins i := by
  classical
  let a := fun i => x i+1
  let s := InComponent e r a y
  have ha : Ordered e a := by
    intro i j he
    have hh := hx i j he
    dsimp [a]
    omega
  have hh := switchedOrder ha hy r
  have hin : s r := Reach.root
  have hout : ∀ i, top i → ¬s i := by
    intro i hi h
    obtain ⟨hx',hy'⟩ := ht i hi
    have he := (orientationOnComponent ha hy r i h).mp
    have hstart : a r ≤ y r := by dsimp [a]; omega
    have hz := he hstart
    dsimp [a] at hz
    omega
  change Ordered e (fun i => sw s a y i-1) ∧ Ordered e (sw s y a) ∧
    sw s a y r-1=m ∧ sw s y a r=m ∧
    ∀ i, top i → sw s a y i-1=pins i ∧ sw s y a i=pins i
  refine ⟨?_,hh.2,?_,?_,?_⟩
  · intro i j he
    have h₁ : sw s a y i ≤ sw s a y j := hh.1 i j he
    change sw s a y i-1 ≤ sw s a y j-1
    omega
  · simp [sw,hin,hy0]
  · simp [sw,hin,a,hx0]
  · intro i h
    obtain ⟨h1,h2⟩ := ht i h
    simp [sw,hout i h,a,h1,h2]

/-- Weyl-dimension cancellation in the sharp family after clearing denominators. -/
theorem sharpDimensionRatio (l b : Rat) : (l-b)*(l+b)=l^2-b^2 := by grind

/-- Rational calibration of 2 pi e (77/8+1/12), using classical strict bounds for pi and e. -/
theorem canonicalBandThirteen : 2*(22:Rat)/7*(68:Rat)/25*(77/8+1/12)<169 := by decide +kernel

end BGS.OnePortSharp
