import Std
namespace Bgs.NativeTriangleAffineFinite

-- Elementary polynomial/edge identities behind the written p-adic and
-- full-projector classification. The actual residue computation is external.
theorem nonzero_triangle_factor (a b x : Int) (hab : a ≠ b)
    (h : (a-b)*x=0) : x=0 := by
  exact (Int.mul_eq_zero.mp h).resolve_left (by omega)

theorem zero_triangle_curl_potential {α : Type} (t : α → α → Int)
    (o : α) (hskew : ∀ i j, t i j = -t j i)
    (hc : ∀ i j k, t i j+t j k+t k i=0) (i j : α) :
    t i j=t i o-t j o := by
  have h1 := hc i j o
  have h2 := hskew o i
  omega

theorem commutator_entry (hi hj bij : Int) : (hi-hj)*bij=hi*bij-bij*hj := by grind

theorem projector_dimension (n : Int) : n*n*n-(n*n+(n-1)*n)=n*(n-1)*(n-1) := by grind

theorem valuation_margin : (4*3+1 : Nat)<5*3 := by decide

theorem cyclotomic_degree_guard (n : Nat) (hn : 2 ≤ n) : 676 < 20*41^(n-1) := by
  have h : 0 < 41^(n-2) := Nat.pow_pos (by decide : 0 < 41)
  have he : n-1 = (n-2)+1 := by omega
  rw [he,Nat.pow_succ]
  omega

end Bgs.NativeTriangleAffineFinite
