import Lean

/-! Finite rational identities for dense position masks. No semiclassical,
primitive-complement, finite-field or limiting statement is assumed proved. -/
namespace Bgs.NativeDensePositionMaskGuard

variable {ι κ ω : Type}

def total (s : List ι) (f : ι → Rat) : Rat := (s.map f).sum

private theorem tCons (a : ι) (s : List ι) (f : ι → Rat) :
    total (a::s) f = f a + total s f := rfl

private theorem tConst (s : List ι) (c : Rat) :
    total s (fun _ => c) = (s.length:Rat)*c := by
  induction s with
  | nil => change 0 = (0:Rat)*c; grind
  | cons a s ih =>
    rw [tCons, ih, List.length_cons, Rat.natCast_add]
    grind

private theorem tAdd (s : List ι) (f g : ι → Rat) :
    total s (fun i => f i + g i) = total s f + total s g := by
  induction s with
  | nil => exact (Rat.zero_add 0).symm
  | cons a s ih =>
    rw [tCons, ih, tCons, tCons]
    grind

private theorem tMul (s : List ι) (c : Rat) (f : ι → Rat) :
    total s (fun i => c * f i) = c * total s f := by
  induction s with
  | nil => exact (Rat.mul_zero c).symm
  | cons a s ih => rw [tCons, ih, tCons, Rat.mul_add]

private theorem tRight (s : List ι) (c : Rat) (f : ι → Rat) :
    total s (fun i => f i * c) = total s f * c := by
  induction s with
  | nil => exact (Rat.zero_mul c).symm
  | cons a s ih => rw [tCons, ih, tCons, Rat.add_mul]

private theorem tNonneg (s : List ι) (f : ι → Rat) (h : ∀ i, 0 ≤ f i) :
    0 ≤ total s f := by
  induction s with
  | nil => exact Rat.le_refl
  | cons a s ih => exact Rat.add_nonneg (h a) ih

private theorem sqNonneg (x : Rat) : 0 ≤ x*x := by
  rcases (Rat.le_total : 0 ≤ x ∨ x ≤ 0) with h | h
  · exact Rat.mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    have := Rat.mul_nonneg hn hn
    grind

def form (s : List ι) (A : ι → ι → Rat) (x y : ι → Rat) : Rat :=
  total s (fun i => total s (fun j => (x i*y j)*A i j))

def gram (t : List κ) (f : κ → ι → Rat) (i j : ι) : Rat :=
  total t (fun u => f u i * f u j)

private theorem formSum (s : List ι) (t : List κ) (A : κ → ι → ι → Rat) (x y : ι → Rat) :
    form s (fun i j => total t (fun u => A u i j)) x y =
      total t (fun u => form s (A u) x y) := by
  induction t with
  | nil =>
    change form s (fun _ _ => 0) x y = 0
    simp only [form, Rat.mul_zero, tConst]
  | cons a t ih =>
    simp only [form, tCons, Rat.mul_add, tAdd] at ih ⊢
    rw [ih]

/-- Factor the bilinear pairing; swapping x and y gives the same answer. -/
theorem gramFactor (s : List ι) (t : List κ) (f : κ → ι → Rat) (x y : ι → Rat) :
    form s (gram t f) x y =
      total t (fun u => total s (fun i => x i*f u i) * total s (fun j => y j*f u j)) := by
  have h (u : κ) (i j : ι) :
      x i*y j*(f u i*f u j) = (x i*f u i)*(y j*f u j) := by grind
  rw [show gram t f = (fun i j => total t (fun u => f u i * f u j)) from rfl,
      formSum s t (fun u i j => f u i * f u j)]
  simp only [form, h, tMul, tRight]

/-- For scale=1 use cell indicators; for scale=1/length use translated
window indicators. x and y encode real and imaginary parts. -/
theorem gramPSD (s : List ι) (t : List κ) (f : κ → ι → Rat) (x y : ι → Rat)
    (scale : Rat) (h : 0 ≤ scale) :
    0 ≤ scale * (form s (gram t f) x x + form s (gram t f) y y) := by
  rw [gramFactor, gramFactor]
  exact Rat.mul_nonneg h (Rat.add_nonneg
    (tNonneg t _ (fun _ => sqNonneg _)) (tNonneg t _ (fun _ => sqNonneg _)))

/-- Exact all-entry mass. For cell indicators the right hand side is
the sum of squared cell sizes, before the spatial normalization. -/
theorem gramMass (s : List ι) (t : List κ) (f : κ → ι → Rat) :
    total s (fun i => total s (fun j => gram t f i j)) =
      total t (fun u => total s (f u) * total s (f u)) := by
  simpa only [form, Rat.one_mul] using gramFactor s t f (fun _ => 1) (fun _ => 1)

/-- The signed local mask after subtracting a constant c per entry.
This is the finite algebraic lower bound, without any error estimate. -/
theorem localBound (s : List ι) (t : List κ) (f : κ → ι → Rat) (x y : ι → Rat)
    (scale c : Rat) (h : 0 ≤ scale) :
    -(scale*c) * total t (fun u => total s (f u) * total s (f u)) ≤
      scale * total s (fun i => total s (fun j =>
        (x i*x j + y i*y j - c) * gram t f i j)) := by
  have split (i j : ι) :
      (x i*x j + y i*y j - c) * gram t f i j =
      ((x i*x j) * gram t f i j + (y i*y j) * gram t f i j) +
      (-c) * gram t f i j := by grind
  have hp := gramPSD s t f x y scale h
  unfold form at hp
  simp only [split, tAdd, tMul, gramMass]
  grind

private theorem tCongr (s : List ι) {f g : ι → Rat} (h : ∀ i ∈ s, f i = g i) :
    total s f = total s g := congrArg List.sum (List.map_congr_left h)

def hit [DecidableEq ι] (i j : ι) : Rat := if i = j then 1 else 0

private theorem tPick [DecidableEq ι] (s : List ι) (i : ι) (f : ι → Rat)
    (hs : s.Nodup) :
    total s (fun j => hit i j * f j) = if i ∈ s then f i else 0 := by
  induction s with
  | nil => simp [total]
  | cons a s ih =>
    obtain ⟨ha, hn⟩ := List.nodup_cons.mp hs
    rw [tCons, ih hn]
    by_cases h : i = a
    · subst a
      simp [hit, ha, Rat.one_mul, Rat.add_zero]
    · simp [hit, h, Rat.zero_mul, Rat.zero_add]

variable [DecidableEq κ]

private theorem tHit (bins : List κ) (a : κ) (hu : bins.Nodup) (ha : a ∈ bins) :
    total bins (hit a) = 1 := by
  simpa only [Rat.mul_one, if_pos ha] using tPick bins a (fun _ => 1) hu

/-- Exact same-cell mask, so gramPSD applies to an arbitrary partition. -/
theorem sameCell (bins : List κ) (c : ι → κ) (i j : ι)
    (hu : bins.Nodup) (hi : c i ∈ bins) :
    gram bins (fun u x => hit (c x) u) i j = hit (c i) (c j) := by
  unfold gram
  rw [tPick bins (c i) (hit (c j)) hu, if_pos hi]
  simp only [hit, eq_comm]

private theorem coloredInner (bins : List κ) (c : ι → κ) (d : Rat) (i j : ι)
    (hu : bins.Nodup) (hi : c i ∈ bins) (hj : c j ∈ bins)
    (hd : (bins.length:Rat)*d = 1) :
    gram bins (fun u a => hit (c a) u - d) i j = hit (c i) (c j) - d := by
  have he (u : κ) :
      (hit (c i) u-d)*(hit (c j) u-d) =
        hit (c i) u * hit (c j) u +
        ((-d)*hit (c i) u + ((-d)*hit (c j) u + d*d)) := by grind
  have hc := sameCell bins c i j hu hi
  unfold gram at hc ⊢
  simp only [he, tAdd, tMul, tConst, hc, tHit bins (c i) hu hi, tHit bins (c j) hu hj]
  grind

/-- Bin total minus d times the whole mass; d=1/(number of bins). -/
def centeredBin (s : List ι) (x : ι → Rat) (c : ι → κ) (d : Rat) (u : κ) : Rat :=
  total s (fun i => x i*hit (c i) u) - d * total s x

private theorem centerExpand (s : List ι) (x : ι → Rat) (c : ι → κ) (d : Rat) (u : κ) :
    total s (fun i => x i * (hit (c i) u-d)) = centeredBin s x c d u := by
  have h (i : ι) : x i*(hit (c i) u-d) = x i*hit (c i) u + (-d)*x i := by grind
  simp only [h, centeredBin, tAdd, tMul]
  grind

/-- Exact counting identity, before dividing by the family size.
Use one label per unordered edge with its two orientations combined,
and one label for the whole diagonal. Only collision counts for
distinct labels are required; the diagonal label may have fixed color.
Taking y=x, separately for both parts of a complex vector, yields
the centered sum of squared moduli. -/
theorem binCovariance [DecidableEq ι] (s : List ι) (family : List ω)
    (bins : List κ) (c : ω → ι → κ) (d : Rat) (x y : ι → Rat)
    (hs : s.Nodup) (hu : bins.Nodup) (hd : (bins.length:Rat)*d = 1)
    (hcover : ∀ z ∈ family, ∀ i ∈ s, c z i ∈ bins)
    (hpair : ∀ i ∈ s, ∀ j ∈ s, i ≠ j →
      total family (fun z => hit (c z i) (c z j)) = (family.length:Rat)*d) :
    total family (fun z => total bins (fun u =>
      centeredBin s x (c z) d u * centeredBin s y (c z) d u)) =
    (family.length:Rat)*(1-d) * total s (fun i => x i*y i) := by
  let A := fun z => gram bins (fun u i => hit (c z i) u-d)
  let D := (family.length:Rat)*(1-d)
  have ha (i : ι) (hi : i ∈ s) (j : ι) (hj : j ∈ s) :
      total family (fun z => A z i j) = hit i j * D := by
    calc
      _ = total family (fun z => hit (c z i) (c z j) + (-d)) := by
        apply tCongr
        intro z hz
        unfold A
        rw [coloredInner bins (c z) d i j hu (hcover z hz i hi) (hcover z hz j hj) hd]
        grind
      _ = _ := by
        rw [tAdd, tConst]
        unfold D
        by_cases hij : i = j
        · subst j
          simp only [hit, if_true, tConst]
          grind
        · rw [hpair i hi j hj hij]
          simp only [hit, if_neg hij]
          grind
  have contraction :
      form s (fun i j => total family (fun z => A z i j)) x y =
      D * total s (fun i => x i*y i) := by
    unfold form
    rw [← tMul]
    apply tCongr
    intro i hi
    calc
      _ = total s (fun j => hit i j * (D * (x i*y j))) := by
        apply tCongr
        intro j hj
        simp only [ha i hi j hj]
        grind
      _ = _ := by rw [tPick s i (fun j => D * (x i*y j)) hs, if_pos hi]
  rw [formSum s family A] at contraction
  simpa only [A, D, gramFactor, centerExpand] using contraction

end Bgs.NativeDensePositionMaskGuard
