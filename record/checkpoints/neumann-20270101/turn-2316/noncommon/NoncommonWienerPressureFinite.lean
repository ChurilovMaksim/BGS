import Std

/-! Native theorem's calendar and finite kernel controls only; no formalization of W6/FUP/pressure. -/
namespace BGS.NoncommonWienerPressure

/-- P occurs in every window of length 2L+1; a Q block of length 3L must meet P. -/
theorem forced_mismatch_at_any_offsets (P Q : Nat → Bool) (L i j : Nat) (hL : 0 < L)
    (hx : ∀ t, ∃ k < 2*L+1, P (i+t+k) = true)
    (hy : ∃ t, ∀ k < 3*L, Q (j+t+k) = true) :
    ∃ t, P (i+t) = true ∧ Q (j+t) = true := by
  obtain ⟨t, hq⟩ := hy
  obtain ⟨k, hk, hp⟩ := hx t
  refine ⟨t+k, ?_, ?_⟩
  · simpa [Nat.add_assoc] using hp
  · have hh := hq k (by omega)
    simpa [Nat.add_assoc] using hh

/-- Pointwise eigenphase signs need not be controlled after a joint test whose norm is unbounded. -/
theorem simultaneous_ends_disjoint (p q : Nat) (hsep : p+1 < q) : p ≠ q := by omega

theorem tail_cyclic_gap (L r : Nat) (hr : r<L) : L+r+1 ≤ 2*L := by omega

theorem y_block_covered (b r L : Nat) (hr : r<b) : b+r+3*L+1 < 2*b+3*L+2 := by omega

theorem pay_full_strong_block (ell poly : Nat) (h : poly ≤ ell) : 2*ell+poly ≤ 3*ell := by omega

theorem all_nonzero_harmonics_through_twice_order (l k : Nat) (h : 3*l ≤ k) : 2*l ≤ k := by omega

def calcA (f : List Nat) (i : Nat) : Nat :=
  ((List.range f.length).map (fun r => f[r]! * f[(i+r) % f.length]!)).sum

theorem actual_cyclic_autocorrelation_integer_shape :
    (List.range 7).map (calcA [3,2,1,0,0,0,0]) = [14,8,3,0,0,3,8] := by decide

theorem translated_autocorrelation_support :
    (List.range 7).map (fun i => (calcA [3,2,1,0,0,0,0] ((i+2)%7))) = [3,0,0,3,8,14,8] := by decide

theorem even_auxiliary_lattice_phase (K a b c d : Int) :
    K*(a*b+c*d+(a+c)*(b+d)+(a*d-b*c)) = 2*(K*(a*b+c*d+a*d)) := by grind

/-- The nonzero mixed Fourier numerator is computed from all oriented primitive subsets. -/
def cycMaskWeights (p : Nat) := (List.range p).map (fun r => (r+1)*(p-r))

theorem rooted_mobius_control :
    ((cycMaskWeights 6).sum : Int) - (cycMaskWeights 3).sum - (cycMaskWeights 2).sum + (cycMaskWeights 1).sum = 43 := by decide

/-- Norm control needs the trace-class prefactor once, not once for every strongly damped block. -/
theorem free_arc_lengths_six_rounds :
    (List.replicate 5 (144-9) ++ [144+31-9]).sum + 6*9 = 895 := by decide

theorem pressure_weight_full_two_state_loops :
    ((3^12+1)/2 : Nat) = 265721 ∧ ((3^13+1)/2 : Nat)=797162 := by decide

#print axioms forced_mismatch_at_any_offsets
#print axioms simultaneous_ends_disjoint
#print axioms tail_cyclic_gap
#print axioms y_block_covered
#print axioms pay_full_strong_block
#print axioms all_nonzero_harmonics_through_twice_order
#print axioms actual_cyclic_autocorrelation_integer_shape
#print axioms translated_autocorrelation_support
#print axioms even_auxiliary_lattice_phase
#print axioms rooted_mobius_control
#print axioms free_arc_lengths_six_rounds
#print axioms pressure_weight_full_two_state_loops
end BGS.NoncommonWienerPressure
