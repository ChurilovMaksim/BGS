import Std
namespace Bgs.TriangleFivePrimaryFinite

-- All inequalities clear denominators 4E where eta=1/E.
theorem pure_five_tail_five (E : Nat) (h : 20 ≤ E) :
  13*E-12 < 15*E-40 := by omega

theorem pure_five_tail_six (E : Nat) (h : 20 ≤ E) :
  13*E-12 < 18*E-80 := by omega

theorem mixed_five_tail_five (E : Nat) (h : 4 ≤ E) :
  13*E < 16*E-8 := by omega

theorem mixed_five_tail_six (E : Nat) (h : 4 ≤ E) :
  13*E < 18*E-16 := by omega

theorem residue_multiplicity_margin (E : Nat) (h : 20 ≤ E) : 11<E := by omega

theorem cube_multiplicity_margin (E : Nat) (h : 4 ≤ E) : 2<E := by omega

theorem finite_root_certificate :
    (11190*11190 : Nat)%12421=12420 ∧ (1953^5 : Nat)%12421=1 ∧ (1953 : Nat)≠1 := by decide

theorem finite_nonzero_triangle_residues :
  ([6143,6757,11966,9020,3278,1299,10507,11518,11223,11048] : List Nat).all
    (fun x => x>0 && x<12421) = true := by decide

end Bgs.TriangleFivePrimaryFinite
