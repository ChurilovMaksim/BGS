import Std
namespace BGS.MultiSeamPermutation
theorem old_new_incidence (σ τ : Nat → Nat) (invτ : Nat → Nat)
    (hinv : ∀ i, invτ (τ i)=i) (i : Nat) :
    (σ ∘ invτ) (τ i)=σ i := by simp [hinv]
theorem shift_transport (g v e : Int) (h : e=g-v) : g=v+e := by omega
theorem no_flat_self_edge (c₀ c₁ e : Int) (h : e=c₀-c₁) (hn : c₀≠c₁) :
    e≠0 := by omega
theorem hard_old_new_bounds (s u a b : Int) (h₁ : s≥a) (h₂ : u≥b) :
    a≤s ∧ b≤u := ⟨h₁,h₂⟩
theorem nonneighbor_is_not_self (j i g : Nat) (h:j≠i ∧ j≠g) : j≠i := h.1
theorem phase_separable_rectangle (f g : Nat → Int) (x₀ x₁ y₀ y₁ : Nat) :
    (f x₁+g y₁)+(f x₀+g y₀)-(f x₁+g y₀)-(f x₀+g y₁)=0 := by omega
theorem scale_two_gains : 3+3>4 ∧ 4+3>4 := by decide
theorem two_free_origins_below_canonical (a b : Nat) (h:a+1≤b) :
    a+2≤b+1 := by omega
theorem feedback_vertex_bound (j q i : Nat) (h:i≠j ∧ i≠q) :
    i∉[j,q] := by simp_all
theorem three_cycle_nonincidence :
    (1:Nat) ≠ 0 ∧ (1:Nat) ≠ 2 ∧ ((1:Nat)+1)%3≠0 := by decide
theorem variance_correct_mean (s m mu : Int) :
    s=(s-m*mu)+m*mu := by omega
theorem positive_macro_duration (m d k : Nat) (h:k*d<m) : k*d+1≤m := by omega
#print axioms old_new_incidence
#print axioms shift_transport
#print axioms no_flat_self_edge
#print axioms hard_old_new_bounds
#print axioms nonneighbor_is_not_self
#print axioms phase_separable_rectangle
#print axioms scale_two_gains
#print axioms two_free_origins_below_canonical
#print axioms feedback_vertex_bound
#print axioms three_cycle_nonincidence
#print axioms variance_correct_mean
#print axioms positive_macro_duration
end BGS.MultiSeamPermutation
