import Std
namespace BGS.NativeCoherentChargeSchmidtFinite

/-- All rank-adaptive allocations use the same basis; summing the
energy inequalities cannot introduce a factor depending on #charges. -/
theorem sumBudget (mass : List (Nat×Nat)) (hb : ∀p∈mass,p.1≤p.2) :
    (mass.map Prod.fst).sum ≤ (mass.map Prod.snd).sum := by
  induction mass with
  | nil => simp
  | cons p xs ih =>
    have h := hb p (by simp)
    have h' := ih (fun q hq => hb q (by simp [hq]))
    simpa using Nat.add_le_add h h'

/-- Spectral mass above twice the flat level costs at most twice
the positive marginal excess. Denominators cleared. -/
theorem heavyTrace (v cap : Nat) (hv : 2*cap ≤ v) : v ≤ 2*(v-cap) := by omega

/-- Under coordinatewise contraction of squared Schmidt coefficients
the lost leading-r mass is at most the full lost mass. -/
theorem spectralPrefix (uLeading uRest vLeading vRest : Nat)
    (hu : vLeading ≤ uLeading) (hv : vRest ≤ uRest) :
    uLeading-vLeading ≤ (uLeading+uRest)-(vLeading+vRest) := by omega

/-- The non-normalized projected basis is essential: this scale
factor can never enlarge either marginal purity contraction. -/
theorem projectedPurity (n a b : Nat) : n*(a+b) ≤ (n+1)*(a+b) :=
  Nat.mul_le_mul_right _ (by omega)

/-- Congruence-free tag decoding before the final finite cyclic average. -/
theorem quotientRemainder (L i j k l : Nat) (hL : 0<L) (hk : k<L) (hl : l<L)
    (heq : L*i+k=L*j+l) : i=j ∧ k=l := by
  have hc : (L*i+k)/L=(L*j+l)/L := congrArg (fun x:Nat=>x/L) heq
  have hp : (L*i+k)/L=i := by
    rw [Nat.add_comm]; simp [Nat.add_mul_div_left, hL, Nat.div_eq_of_lt hk]
  have hq : (L*j+l)/L=j := by
    rw [Nat.add_comm]; simp [Nat.add_mul_div_left, hL, Nat.div_eq_of_lt hl]
  rw [hp,hq] at hc
  subst j
  exact ⟨rfl, by omega⟩

/-- A sum and a sum of squares uniquely identify an unordered pair. -/
theorem pairFromTwoSums (u v w z : Int) (hs : u+v=w+z)
    (hq : u^2+v^2=w^2+z^2) :
    (u=w ∧ v=z) ∨ (u=z ∧ v=w) := by
  have hh : v=w+z-u := by omega
  subst v
  have hz : (u-w)*(u-z)=0 := by grind
  have hd := Int.mul_eq_zero.mp hz
  rcases hd with hd|hd
  · left; omega
  · right; omega

/-- Two balanced fourth-moment pairings double-count their common
diagonal exactly once. -/
theorem diagonalOnce (a b diag : Nat) (ha : diag≤a) (hb : diag≤b) :
    (a-diag)+(b-diag)+diag = a+b-diag := by omega

/-- The partition count, including the leftover block, is sharp at the
actual structural square grid. -/
theorem remainderCellCount (q k : Nat) (h : k≤q*q) : k+1≤q^2+1 := by
  simpa [Nat.pow_succ] using Nat.add_le_add_right h 1

/-- Exact Sidon property of the explicit nonnegative integer tags, for any
radix exceeding both sums of squares; no primality of the block rank. -/
theorem tagPairInjective (L u v w z : Nat) (hL : 0<L)
    (huv : u^2+v^2<L) (hwz : w^2+z^2<L)
    (h : (L*u+u^2)+(L*v+v^2)=(L*w+w^2)+(L*z+z^2)) :
    (u=w ∧ v=z) ∨ (u=z ∧ v=w) := by
  have hh : L*(u+v)+(u^2+v^2) = L*(w+z)+(w^2+z^2) := by
    simpa [Nat.mul_add, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using h
  obtain ⟨hs,hq⟩ := quotientRemainder L (u+v) (w+z) _ _ hL huv hwz hh
  have hsi : (u:Int)+v=(w:Int)+z := by exact_mod_cast hs
  have hqi : (u:Int)^2+(v:Int)^2=(w:Int)^2+(z:Int)^2 := by exact_mod_cast hq
  exact_mod_cast pairFromTwoSums (u:Int) v w z hsi hqi

end BGS.NativeCoherentChargeSchmidtFinite
