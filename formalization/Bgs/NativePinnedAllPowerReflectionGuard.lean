import Std

theorem cosineComparisonCleared : (3 : Int) * (2401-882+54) < 2*2401 := by decide
theorem nearestMidpointBoundCleared :
    (49*50+11 : Int)*22^2 < 2*7^2*119^2 := by decide
theorem sevenTailDominanceCleared :
    (22^2 : Int)*(50*49^2+11*7^2)*100
      < 16*(2*7^2*50*7^2*49^2) := by decide
theorem sevenCenterSeparationCleared :
    (11 : Int)*22^2*200 < 100*7^2*21^2 := by decide
theorem strictGershgorinSeparation :
    (94 : Int)<108 ∧ ((-110 : Int)+6-4) = -108 := by decide
theorem jacobiReflectionMidpointCleared (x n : Int) :
    2*(n-1-x)+1 = 2*n-(2*x+1) := by omega
theorem cubicUnaliasedBoundCleared :
    (273 : Int)*12500 > 33*20000 := by decide

private def powMod (z p : Nat) : Nat → Nat
 | 0 => 1
 | k+1 => (z * powMod z p k) % p

private def reflectionCubicResidue (n p z im : Nat) : Nat :=
  let Z := fun j => powMod z p (j % n)
  let inv := fun a => powMod a p (p-2)
  let C := fun a => ((Z a + Z (n-a%n)) * inv 2) % p
  let S := fun a => ((Z a + p - Z (n-a%n)) * inv (2*im)) % p
  let R := fun x => ((1+p-C (7*x)) * (1+C x)) % p
  let V := fun x => (C (7*x)+p-inv 10+R x*(inv 10+ S x*inv 100)) % p
  let avg := ((List.range n).map V).sum * inv n % p
  let W := fun x => (V x + p - avg) % p
  let B := fun x => R (x+(n+1)/2)
  let Q := fun x => (W x ^ 3 + 3*inv 40000 * B x ^ 2 * (W x + W (x+1))) % p
  ((List.range n).map Q).sum * inv n % p

private def reflectionCubicWitnesses : List (Nat × Nat × Nat × Nat × Nat) :=
  [(3,13,3,5,10),(5,41,10,9,11),(9,37,7,6,31),(11,89,2,34,46),
   (13,53,10,23,25),(15,61,12,11,40),(17,137,16,37,105),(19,229,16,107,150),
   (21,337,2,148,168),(23,277,16,60,255),(25,101,5,10,68),(27,109,3,33,21)]

set_option maxRecDepth 8192 in
set_option maxHeartbeats 0 in
theorem reflectionCubicFiniteWitnesses :
  reflectionCubicWitnesses.map (·.1) = ((List.range 29).filter fun n => 3 ≤ n && n % 2 == 1 && n != 7) ∧
  (reflectionCubicWitnesses.all fun (n,p,z,i,r) =>
    p > 5 && ((List.range (p-2)).all fun j => p % (j+2) != 0) &&
    n % p != 0 && i*i%p == p-1 && powMod z p n == 1 &&
    ((List.range (n-1)).all fun j => powMod z p (j+1) != 1) &&
    r != 0 && reflectionCubicResidue n p z i == r) = true := by decide
