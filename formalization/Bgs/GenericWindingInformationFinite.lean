import Std

/-! Narrow algebraic and combinatorial kernels of the generic-clock W6
winding entropy and decoder proof. Fourier/Hellinger analysis, pressure,
typical information spectrum and Shannon entropy are not formalized here. -/
namespace Bgs.GenericWindingInformationFinite

/-- Under a homomorphism, labels with the same image differ by a kernel
element. Additive integer shadow of the exact affine toral fibre. -/
theorem fibre_difference (x y : Int) (f : Int → Int)
    (hsub : ∀ a b, f (a-b)=f a-f b)
    (h : f x=f y) : f (x-y)=0 := by
  rw [hsub,h]; simp

/-- If a tuple of columns sums to zero, its chosen column image is
minus the other column sum. -/
theorem chosen_column (a : Int) (other : List Int)
    (h : a+other.sum=0) : a = -other.sum := by omega

/-- A maximizer decoder pays each lost probability, represented by an
integer square, at most its positive cross-amplitude overlap. -/
theorem max_decoder_overlap (x y : Nat) (h : x≤y) :
    x*x≤x*y := Nat.mul_le_mul_left x h

/-- The two ordered off-diagonal pairs pay twice the lost probability. -/
theorem decoder_ordered (x y : Nat) (h : x≤y) :
    2*(x*x)≤x*y+y*x := by
  have hh := max_decoder_overlap x y h
  rw [Nat.mul_comm y x]
  omega

/-- Sum the local maximizer overlap comparison over any finite list of
lost weights and their corresponding pair-overlap charges. -/
theorem sum_decoder_charge (ps : List (Nat × Nat))
    (h : ∀ p∈ps, 2*p.1≤p.2) :
    2*(ps.map Prod.fst).sum≤(ps.map Prod.snd).sum := by
  induction ps with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ p∈xs, 2*p.1≤p.2 := by
      intro p hp
      exact h p (by simp [hp])
    have hh := ih ht
    simp only [List.map_cons,List.sum_cons]
    omega

/-- The complete decoded intensity distance costs the intensity-to-
pushforward bound plus twice the decoder error, with denominators cleared. -/
theorem decoded_error (e tv loss out : Nat)
    (htv : tv≤2*e) (hloss : 2*loss≤e) (hout : out≤tv+2*loss) :
    out≤3*e := by omega

/-- Relative probability comparison outside the controlled bad information
set: if |r-p|≤p/2 then r is between p/2 and 3p/2.
Written without rational division. -/
theorem relative_information (p r : Int)
    (hlo : -p≤2*(r-p)) (hhi : 2*(r-p)≤p) :
    p≤2*r ∧ 2*r≤3*p := by omega

/-- Signed time-zero hyperplane determines one remaining unit-sign clock. -/
theorem unit_sign_clock (a b : Int) (s : Int)
    (hs : s=1 ∨ s= -1) (h : s*a+b=0) :
    a = -s*b := by
  rcases hs with hs|hs <;> subst s <;> omega

/-- A library of limited multiplicity cannot contain more than the maximum
atom mass times its cardinality. Natural-number shadow of the weighted
typical support test, with a common denominator cleared. -/
theorem library_mass (xs : List Nat) (B : Nat)
    (h : ∀ a∈xs, a≤B) : xs.sum≤xs.length*B := by
  induction xs with
  | nil => simp
  | cons a ys ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈ys, x≤B := by
      intro x hx
      exact h x (by simp [hx])
    have hy := ih ht
    simp only [List.sum_cons,List.length_cons,Nat.add_mul,Nat.one_mul]
    omega

end Bgs.GenericWindingInformationFinite
#print axioms Bgs.GenericWindingInformationFinite.fibre_difference
#print axioms Bgs.GenericWindingInformationFinite.chosen_column
#print axioms Bgs.GenericWindingInformationFinite.max_decoder_overlap
#print axioms Bgs.GenericWindingInformationFinite.decoder_ordered
#print axioms Bgs.GenericWindingInformationFinite.sum_decoder_charge
#print axioms Bgs.GenericWindingInformationFinite.decoded_error
#print axioms Bgs.GenericWindingInformationFinite.relative_information
#print axioms Bgs.GenericWindingInformationFinite.unit_sign_clock
#print axioms Bgs.GenericWindingInformationFinite.library_mass
