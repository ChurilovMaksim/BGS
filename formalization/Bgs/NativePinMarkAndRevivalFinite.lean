import Std
/-! Exact finite arithmetic core shared by the mark-deletion, extraction and revival papers.
No transcendence, microlocal estimate or infinite-dimensional statement is claimed here. -/
namespace Bgs.NativePinMarkAndRevivalFinite

def step (v : Int × Int) : Int × Int := (3*v.1+4*v.2, 2*v.1+3*v.2)
def det (a b : Int × Int) : Int := a.1*b.2-a.2*b.1

theorem native_preserves_pairing (a b : Int × Int) : det (step a) (step b)=det a b := by
  rcases a with ⟨x,y⟩; rcases b with ⟨u,v⟩; simp [step,det]; grind

theorem bare_fifth (a : Int × Int) :
  step (step (step (step (step a)))) = (a.1+41*(82*a.1+116*a.2), a.2+41*(58*a.1+82*a.2)) := by
  rcases a with ⟨x,y⟩; simp [step]; omega

theorem lift_unit : (82*82-116*58 : Int) = -4 := by decide
theorem actual_collision : step (1,-1) = (-1,-1) := by decide
theorem gaussian_cross_cost : -4*((-6 : Int)^2-(-8)^2)=112 := by decide
theorem no_double_signed_sum (a b : Nat) (h : a+b=0) : a=0 ∧ b=0 := by omega

theorem vertical_threepoint (x y b : Int) :
    3*(3*x+4*y)+4*(2*x+3*y+b)-6*(3*x+4*y)+x=4*b := by omega

theorem cyclic_pair_hole (d X S : Nat) (hs : 2*S≤d) (hx : d≤3*X) :
    2*S≤3*X := by omega

theorem sparse_energy_separation (X S : Nat) (hs : 0<S) (hx : 2*S≤3*X) :
    112*41*(37629*S+2*X) < 40*6480000*X := by omega

theorem literal_pure_high_energy (X S : Nat) (hs : 0<S) (hx : 2*S≤3*X) :
    8000*1681*S+800*1681*(14*S+2*X)<6480000*8*X := by omega

theorem actual_taylor_towers : 704000*((41:Nat)^11)^4<10^80 := by decide
theorem actual_projective_towers : 1000^2*((41:Nat)^8)^11<10^160 := by decide

theorem extraction_entropy_strict : (12:Nat)^2*2<(41-17)^2 := by decide
theorem more_marks_than_additive_rank (d : Nat) (h : 6<d) : 4<d-2 := by omega

theorem finitely_nonnegative_zero (l : List Nat) (h : l.sum=0) :
    ∀ x∈l, x=0 := by
  induction l with
  | nil => simp
  | cons a xs ih =>
    simp only [List.sum_cons] at h
    have ha : a=0 := by omega
    have hb : xs.sum=0 := by omega
    intro x hx
    rcases List.mem_cons.mp hx with he | he
    · simpa [he] using ha
    · exact ih hb x he

end Bgs.NativePinMarkAndRevivalFinite
#print axioms Bgs.NativePinMarkAndRevivalFinite.native_preserves_pairing
#print axioms Bgs.NativePinMarkAndRevivalFinite.bare_fifth
#print axioms Bgs.NativePinMarkAndRevivalFinite.lift_unit
#print axioms Bgs.NativePinMarkAndRevivalFinite.actual_collision
#print axioms Bgs.NativePinMarkAndRevivalFinite.gaussian_cross_cost
#print axioms Bgs.NativePinMarkAndRevivalFinite.no_double_signed_sum
#print axioms Bgs.NativePinMarkAndRevivalFinite.vertical_threepoint
#print axioms Bgs.NativePinMarkAndRevivalFinite.cyclic_pair_hole
#print axioms Bgs.NativePinMarkAndRevivalFinite.sparse_energy_separation
#print axioms Bgs.NativePinMarkAndRevivalFinite.literal_pure_high_energy
#print axioms Bgs.NativePinMarkAndRevivalFinite.actual_taylor_towers
#print axioms Bgs.NativePinMarkAndRevivalFinite.actual_projective_towers
#print axioms Bgs.NativePinMarkAndRevivalFinite.extraction_entropy_strict
#print axioms Bgs.NativePinMarkAndRevivalFinite.more_marks_than_additive_rank
#print axioms Bgs.NativePinMarkAndRevivalFinite.finitely_nonnegative_zero
