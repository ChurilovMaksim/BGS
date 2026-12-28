import Std
/-! Scalar arithmetic behind the physical finite gap plateau only. -/
namespace Bgs.PellGapPlateau

def pell : Nat → Nat × Nat
  | 0 => (1, 0)
  | j+1 => let p := pell j; (p.1+2*p.2,p.1+p.2)

abbrev n := (pell 105).1
def nonzeroMass : Nat := ((List.range 104).map (fun i => (pell (Nat.gcd 105 (i+1))).1 ^ 2)).sum
abbrev nearOrdered := 574969265620033037922004182268395934075941192986320925646683998848949386546960

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

theorem dimension : n = 7769927470067109254612252866121474934193 := by decide
theorem raw_mod_eight : n % 8 = 1 := by decide
theorem narrow_clock : 8000*n^2 < 322*15*10^80 := by decide
/-- In thousandths: 105*(1+0.322) < 139. -/
theorem hit_width_bound : 105*(1000+322) < 139*1000 := by decide
theorem smallest_rank_bound : 105*(10^37+(pell 35).1) < n := by decide
theorem largest_proper_kernel :
    ((List.range 104).all (fun i => (pell (Nat.gcd 105 (i+1))).1 ≤ (pell 35).1)) = true := by decide
theorem kernel_mass : nonzeroMass = 311363698976169246774959816 := by decide
theorem exact_count : 105*(nearOrdered+n) = n^2+nonzeroMass := by decide

/-- Bare permutation cycle lengths and counts. -/
def cycles : List (Nat × Nat) :=
  [(1,1),(3,2),(5,8),(7,34),(15,18384),(21,2600388),(35,356492950928),
   (105,73999309238734373853450027177563493024)]

def massAt (d : Nat) : Nat := (cycles.map (fun p => if d % p.1 == 0 then p.1*p.2 else 0)).sum
def rankAt (l : Nat) : Nat := (cycles.map (fun p => if l % (105/p.1) == 0 then p.2 else 0)).sum
def ranks : List Nat := (List.range 105).map rankAt
def fall3 (z : Nat) : Nat := z*(z-1)*(z-2)

theorem divisors_complete :
  ((List.range 105).map (fun i => i+1)).filter (fun i => 105%i == 0) = cycles.map Prod.fst := by decide
theorem cycle_fixed_masses :
  cycles.all (fun p => massAt p.1 == (pell p.1).1) = true := by decide
theorem total_rank : ranks.sum = n := by decide
theorem minimum_rank : ranks.min? = some 73999309238734373853450027177563493024 := by decide
theorem rank_pair_check : (ranks.map (fun z => z*(z-1))).sum = nearOrdered := by decide
theorem rank_triple_check : (ranks.map fall3).sum =
  42547328489384828976175684368571626094626265431458305892508782775530020955158669641310337133308902428994312063052976 := by decide

end Bgs.PellGapPlateau

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.PellGapPlateau.dimension
#print axioms Bgs.PellGapPlateau.raw_mod_eight
#print axioms Bgs.PellGapPlateau.narrow_clock
#print axioms Bgs.PellGapPlateau.hit_width_bound
#print axioms Bgs.PellGapPlateau.smallest_rank_bound
#print axioms Bgs.PellGapPlateau.largest_proper_kernel
#print axioms Bgs.PellGapPlateau.kernel_mass
#print axioms Bgs.PellGapPlateau.exact_count
#print axioms Bgs.PellGapPlateau.divisors_complete
#print axioms Bgs.PellGapPlateau.cycle_fixed_masses
#print axioms Bgs.PellGapPlateau.total_rank
#print axioms Bgs.PellGapPlateau.minimum_rank
#print axioms Bgs.PellGapPlateau.rank_pair_check
#print axioms Bgs.PellGapPlateau.rank_triple_check
