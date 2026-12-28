import Std
/- Finite arithmetic underpinning the signed-carrier certificate fc02557f.
   No assumption of simple spectrum, no value of the limiting form factor. -/
namespace BGS.NativeCanonicalSignedGapBarrierFinite

def total : List Int → Int
  | [] => 0
  | a::rest => a+total rest

def sqTotal : List Int → Int
  | [] => 0
  | a::rest => a*a+sqTotal rest

def distinctMass : List Int → Int
  | [] => 0
  | a::rest => a*(a-1)+distinctMass rest

/-- Ordered *distinct labels*, rather than adjacent bins or distinct phases. -/
theorem occupancyIdentity (xs : List Int) : distinctMass xs = sqTotal xs-total xs := by
  induction xs with
  | nil => simp [total,distinctMass,sqTotal]
  | cons a rest ih => simp only [total,distinctMass,sqTotal,ih,Int.mul_sub,Int.mul_one]; omega

def dot : List Int → List Int → Int
  | a::xs,b::ys => a*b+dot xs ys
  | _,_ => 0

theorem pairAMGM (a b : Int) : 2*(a*b) ≤ a*a+b*b := by
  have h : 0 ≤ (a-b)*(a-b) := by
    by_cases h : a-b ≤ 0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
    · exact Int.mul_nonneg (by omega) (by omega)
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm b a] at h
  omega

/-- The uniform exterior-cost bound holds for every permutation/rotation
    of the cells, including nonprimitive cyclic shifts. -/
theorem offsetBound (xs ys : List Int) (hlen : xs.length=ys.length) :
    2*dot xs ys ≤ sqTotal xs+sqTotal ys := by
  induction xs generalizing ys with
  | nil => cases ys <;> simp_all [dot,sqTotal]
  | cons a xs ih =>
    cases ys with
    | nil => simp at hlen
    | cons b ys =>
      have ht := ih ys (by simpa using hlen)
      have hp := pairAMGM a b
      simp only [dot,sqTotal,Int.mul_add]
      omega

/-- Retain both independent signs, subtracting self-pairs exactly once.
    Integers represent common-denominator cleared real magnitudes and error. -/
theorem signedMass (pos neg self full test err : Int)
    (variation : test-err ≤ pos+neg+self)
    (signed : pos-neg=full-self) :
    test+full-2*self-err ≤ 2*pos ∧ test-full-err ≤ 2*neg := by omega

theorem plateauSplit (pos neg self full test err unit : Int)
    (variation : test-err ≤ pos+neg+self) (signed : pos-neg=full-self)
    (plateau : full=8*unit) (diagonal : self=8*unit) (dc : 24*unit ≤ test) :
    16*unit-err ≤ 2*pos ∧ 16*unit-err ≤ 2*neg := by omega

end BGS.NativeCanonicalSignedGapBarrierFinite
