import Lean
namespace Bgs.OrderedCoarseLagGuardDraft
private def support : List (Int × Int) :=
  let horizontal : List Int := [-9,-8,-7,-6,-5,-2,-1,1,2,5,6,7,8,9]
  let vertical : List Int := [-8,-7,-6,-1,0,1,6,7,8]
  horizontal.map (fun x => (x,0)) ++ vertical.flatMap (fun x => [(x,-1),(x,1)])
private def freq (v : Int × Int) : Int × Int := (3*v.1 - 2*v.2, -4*v.1 + 3*v.2)
private def inv (v : Int × Int) : Int × Int := (3*v.1 + 2*v.2, 4*v.1 + 3*v.2)
private def iter (f : Int × Int → Int × Int) : Nat → Int × Int → Int × Int
  | 0, v => v
  | n+1, v => iter f n (f v)
theorem inv_freq (v : Int × Int) : inv (freq v) = v := by
  rcases v with ⟨x,y⟩
  apply Prod.ext <;> simp [inv,freq] <;> omega
theorem freq_inv (v : Int × Int) : freq (inv v) = v := by
  rcases v with ⟨x,y⟩
  apply Prod.ext <;> simp [inv,freq] <;> omega
theorem seed_counts : support.count (1,0) = 1 ∧ support.count (0,1) = 1 := by decide +kernel
theorem nonzero_forward_lags : (List.range 79).all (fun j =>
  !(support.contains (iter freq (j+1) (1,0))) && !(support.contains (iter freq (j+1) (0,1)))) = true := by
  decide +kernel
theorem nonzero_backward_lags : (List.range 79).all (fun j =>
  !(support.contains (iter inv (j+1) (1,0))) && !(support.contains (iter inv (j+1) (0,1)))) = true := by
  decide +kernel
#print axioms inv_freq
#print axioms freq_inv
#print axioms seed_counts
#print axioms nonzero_forward_lags
#print axioms nonzero_backward_lags
end Bgs.OrderedCoarseLagGuardDraft
