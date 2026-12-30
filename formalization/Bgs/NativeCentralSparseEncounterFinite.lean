import Lean
/-! Exact finite rooted-event, mask polynomial, observer-coordinate and scaling ledger.
  Analytic spectral shift, differentiability of the clock test and Parseval are in the proof. -/
namespace Bgs.NativeCentralSparseEncounter
def countHits (p : α → Bool) : List α → Nat
 | [] => 0
 | x::xs => (if p x then 1 else 0)+countHits p xs
def survivor (p : α → Bool) : List α → Nat
 | [] => 1
 | x::xs => (if p x then 0 else 1)*survivor p xs
def tagged (z : Rat) (p : α → Bool) : List α → Rat
 | [] => 1
 | x::xs => (if p x then z else 1)*tagged z p xs
theorem hit_complement (p : α→Bool) (xs : List α) :
 survivor p xs=if countHits p xs=0 then 1 else 0 := by
 induction xs with
 | nil => rfl
 | cons x xs ih => by_cases hp : p x=true <;> simp [survivor,countHits,hp,ih]
theorem hit_tag_power (p : α→Bool) (z : Rat) (xs : List α) :
 tagged z p xs=z^(countHits p xs) := by
 induction xs with
 | nil => simp [tagged,countHits]
 | cons x xs ih => by_cases hp : p x=true <;> simp [tagged,countHits,hp,ih,Lean.Grind.Semiring.pow_add]
theorem zero_tag_is_survivor (p : α→Bool) (xs : List α) :
 tagged 0 p xs=(survivor p xs : Nat) := by
 induction xs with
 | nil => rfl
 | cons x xs ih => by_cases hp : p x=true <;> simp [tagged,survivor,hp,ih]
theorem once_counted (a b : Rat) (n : Nat) :
 a=b+(if n=0 then 0 else a) → (n=0 → a=b) := by grind
theorem telescoping_weighted (a b c d : Rat) :
 (a-b)+(b-c)+(c-d)=a-d := by grind
theorem scalar_reader_rescale (v x m e : Rat) (hn : m=x*e) :
 v*m=v*x*e := by grind
theorem real_center_clock (v h d m : Rat) :
 (v*h-v*d)*m = (v*h)*m-(v*d)*m := by grind
theorem square_record_unmix (a b : Rat) :
 (a+b)^2+(a-b)^2=2*(a^2+b^2) := by grind
theorem circulant_gram_two (a b c d : Rat) :
 (a+b+c+d)^2+(a-b+c-d)^2+2*((a-c)^2+(b-d)^2)=4*(a^2+b^2+c^2+d^2) := by grind
theorem removal_normalization (n r w : Rat) (hn : n≠0) :
 (r/n^2)*(n*w)=(r/n)*w := by grind
theorem cutoff_neutral_single (n s m : Rat) (h : n=m*s) :
 n-m*s=0 := by grind
end Bgs.NativeCentralSparseEncounter
#print axioms Bgs.NativeCentralSparseEncounter.hit_complement
#print axioms Bgs.NativeCentralSparseEncounter.hit_tag_power
#print axioms Bgs.NativeCentralSparseEncounter.zero_tag_is_survivor
#print axioms Bgs.NativeCentralSparseEncounter.once_counted
#print axioms Bgs.NativeCentralSparseEncounter.telescoping_weighted
#print axioms Bgs.NativeCentralSparseEncounter.scalar_reader_rescale
#print axioms Bgs.NativeCentralSparseEncounter.real_center_clock
#print axioms Bgs.NativeCentralSparseEncounter.square_record_unmix
#print axioms Bgs.NativeCentralSparseEncounter.circulant_gram_two
#print axioms Bgs.NativeCentralSparseEncounter.removal_normalization
#print axioms Bgs.NativeCentralSparseEncounter.cutoff_neutral_single
