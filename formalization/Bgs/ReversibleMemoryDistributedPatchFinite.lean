import Lean

/-! Exact finite subset/threshold kernel for TRACE-2019.
The recursion expanding success subsets is the finite Boolean identity
underlying the quantitative operator estimate. Analytic/native gaps are not
formalized by these statements. -/
namespace Bgs.ReversibleMemoryDistributedPatchFinite

def flag (b : Bool) : Int := if b then 1 else 0

def count : List Bool → Nat
  | [] => 0
  | b::bs => (if b then 1 else 0) + count bs

/-- Subset coefficient c(j,k) of the exact threshold at k:
construction is the Pascal difference recurrence, with constants at j=0. -/
def coeff : Nat → Nat → Int
  | 0, 0 => 1
  | 0, _+1 => 0
  | _+1, 0 => 0
  | j+1, k+1 => coeff j k - coeff j (k+1)

/-- The signed Pascal coefficients of (z-1)^n. -/
def signedPascal : Nat → Nat → Int
  | 0, 0 => 1
  | 0, _+1 => 0
  | n+1, 0 => -(signedPascal n 0)
  | n+1, k+1 => signedPascal n k - signedPascal n (k+1)

/-- The threshold coefficient in positive subset size is the corresponding
coefficient of (z-1)^(j-1), i.e. (-1)^(j-k) choose(j-1,k-1). -/
theorem thresholdPascal (j k : Nat) :
    coeff (j+1) (k+1) = signedPascal j k := by
  induction j generalizing k with
  | zero =>
    cases k <;> simp [coeff, signedPascal]
  | succ j ih =>
    cases k with
    | zero =>
      change coeff (j+1) 0 - coeff (j+1) (0+1) = -(signedPascal j 0)
      rw [ih 0]
      have hz : coeff (j+1) 0 = 0 := rfl
      rw [hz]; omega
    | succ k =>
      change coeff (j+1) (k+1) - coeff (j+1) ((k+1)+1) = signedPascal j k - signedPascal j (k+1)
      rw [ih k, ih (k+1)]

/-- Sum one coefficient for each subset of successful flags, including
the empty subset. The second branch adds one element to the subset. -/
def expand : List Bool → (Nat → Int) → Int
  | [], f => f 0
  | b::bs, f => expand bs f + flag b * expand bs (fun j => f (j+1))

theorem expandSub (bs : List Bool) (f g : Nat → Int) :
    expand bs (fun j => f j - g j) = expand bs f - expand bs g := by
  induction bs generalizing f g with
  | nil => simp [expand]
  | cons b bs ih =>
    simp only [expand, ih]
    cases b <;> simp [flag] <;> omega

theorem expandZero (bs : List Bool) :
    expand bs (fun _ => 0) = 0 := by
  induction bs with
  | nil => simp [expand]
  | cons b bs ih => simp [expand, ih]

theorem expandCoeffZero (bs : List Bool) :
    expand bs (fun j => coeff j 0) = 1 := by
  induction bs with
  | nil => simp [expand, coeff]
  | cons b bs ih =>
    simp only [expand, ih, coeff, expandZero]
    omega

/-- Full finite exact once-counted threshold inclusion--exclusion, in
every finite Boolean list and every threshold, including k=0. -/
theorem exactThreshold (bs : List Bool) (k : Nat) :
    expand bs (fun j => coeff j k) = if k ≤ count bs then 1 else 0 := by
  induction bs generalizing k with
  | nil =>
    cases k <;> simp [expand, coeff, count]
  | cons b bs ih =>
    cases k with
    | zero => rw [expandCoeffZero]; simp
    | succ k =>
      rw [expand]
      have hshift : (fun j => coeff (j+1) (k+1)) =
          (fun j => coeff j k - coeff j (k+1)) := rfl
      rw [hshift, expandSub, ih, ih]
      cases b with
      | false => simp [flag, count]
      | true =>
        simp only [flag, if_true, Int.one_mul, count]
        by_cases h : k ≤ count bs
        · have hs : k+1 ≤ 1+count bs := by omega
          simp [h, hs]
          omega
        · have hs : ¬ k+1 ≤ 1+count bs := by omega
          simp [h, hs]
          omega

/-- The neutral-versus-phase counterexample's compressed real 2x2
matrix: u v^t is nilpotent, while flipping the second output sign
turns the same support into an idempotent. Exact rationals. -/
theorem phaseCompression :
    (1/2:Rat)*(1/2)+(-1/2)*(1/2)=0 ∧
    (1/2:Rat)*(-1/2)+(-1/2)*(1/2)=(-1/2) ∧
    (-1/2:Rat)*(-1/2)+(1/2)*(1/2)=1/2 := by grind

/-- A signed-phase projection erasure is possible even though every entry
keeps its absolute value; the two vectors have zero overlap before the
phase flip and overlap one afterward. -/
theorem phaseOverlap (a : Rat) (h : 2*a*a=1) :
    a*a-a*a=0 ∧ a*a+a*a=1 := by grind

end Bgs.ReversibleMemoryDistributedPatchFinite

#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.thresholdPascal
#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.expandSub
#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.expandZero
#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.expandCoeffZero
#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.exactThreshold
#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.phaseCompression
#print axioms Bgs.ReversibleMemoryDistributedPatchFinite.phaseOverlap
