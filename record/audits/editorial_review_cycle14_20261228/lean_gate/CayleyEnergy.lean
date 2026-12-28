/-
  Reusable exact finite certificates for the mixed Cayley collision energy.

  This module deliberately proves only finite statements at explicit designs.
  It does not compute E_K for arbitrary K and does not promote the fixed-K
  computations to a uniform theorem in K.

  The same designs are checked independently by
  computations/cpp/cayley_energy_verifier.cpp and the Python verification
  layer.
-/

namespace Bgs.CayleyEnergy

def powmod (b e m : Nat) : Nat := (Nat.pow b e) % m

def subgroup (N K a : Nat) : List Nat :=
  (List.range K).map fun i => powmod a i N

def invModPrime (N x : Nat) : Nat := powmod x (N - 2) N

def keyDifference (N u v : Nat) : Nat :=
  (((u + N - 1) % N) * ((v + N - 1) % N) % N) *
    invModPrime N ((v + N - u) % N) % N

def admissiblePairs (N K a : Nat) : List (Nat × Nat) :=
  (subgroup N K a).flatMap fun u =>
    (subgroup N K a).filterMap fun v =>
      if u != 1 && v != 1 && u != v then some (u, v) else none

def countAt (N K a t : Nat) : Nat :=
  ((admissiblePairs N K a).filter fun uv =>
    keyDifference N uv.1 uv.2 == t).length

def collisionEnergy (N K a : Nat) : Nat :=
  (List.range N).foldl
    (fun total t =>
      let count := countAt N K a t
      total + count * count)
    0

def forcedBaseline (K : Nat) : Nat := (K - 1) * (2 * K - 5)

def generatorExactOrder (N K a : Nat) : Bool :=
  powmod a K N == 1 &&
    (List.range (K - 1)).all fun i => !(powmod a (i + 1) N == 1)

/-! ## K = 11: one generic and one exceptional reduction. -/

theorem k11_generic_generator :
    generatorExactOrder 199 11 139 = true := by
  decide +kernel

theorem k11_generic_pair_count :
    (admissiblePairs 199 11 139).length = 90 := by
  decide +kernel

theorem k11_generic_energy :
    collisionEnergy 199 11 139 = 170 := by
  decide +kernel

theorem k11_generic_is_forced :
    collisionEnergy 199 11 139 = forcedBaseline 11 := by
  rw [k11_generic_energy]
  decide +kernel

theorem k11_exceptional_generator :
    generatorExactOrder 67 11 64 = true := by
  decide +kernel

theorem k11_exceptional_pair_count :
    (admissiblePairs 67 11 64).length = 90 := by
  decide +kernel

theorem k11_exceptional_energy :
    collisionEnergy 67 11 64 = 218 := by
  decide +kernel

theorem k11_exceptional_has_excess :
    collisionEnergy 67 11 64 > forcedBaseline 11 := by
  rw [k11_exceptional_energy]
  decide +kernel

/-! ## K = 13: one generic and one exceptional reduction. -/

theorem k13_generic_generator :
    generatorExactOrder 521 13 101 = true := by
  decide +kernel

theorem k13_generic_pair_count :
    (admissiblePairs 521 13 101).length = 132 := by
  decide +kernel

theorem k13_generic_energy :
    collisionEnergy 521 13 101 = 252 := by
  decide +kernel

theorem k13_generic_is_forced :
    collisionEnergy 521 13 101 = forcedBaseline 13 := by
  rw [k13_generic_energy]
  decide +kernel

theorem k13_exceptional_generator :
    generatorExactOrder 53 13 10 = true := by
  decide +kernel

theorem k13_exceptional_pair_count :
    (admissiblePairs 53 13 10).length = 132 := by
  decide +kernel

theorem k13_exceptional_energy :
    collisionEnergy 53 13 10 = 460 := by
  decide +kernel

theorem k13_exceptional_has_excess :
    collisionEnergy 53 13 10 > forcedBaseline 13 := by
  rw [k13_exceptional_energy]
  decide +kernel

/-! ## K = 23 non-uniformity witness. -/

theorem k23_generator :
    generatorExactOrder 461 23 23 = true := by
  decide +kernel

theorem k23_pair_count :
    (admissiblePairs 461 23 23).length = 462 := by
  decide +kernel

theorem k23_forced_baseline :
    forcedBaseline 23 = 902 := by
  decide +kernel

/-- Compute each modular difference key once. The energy is unchanged:
    its coefficient is exactly the multiplicity of that key in this list. -/
private def keyList (N K a : Nat) : List Nat :=
  (admissiblePairs N K a).map (fun uv => keyDifference N uv.1 uv.2)
private theorem countAt_eq_count (N K a t : Nat) :
    countAt N K a t = (keyList N K a).count t := by
  simp only [countAt, keyList, List.count_eq_length_filter, List.filter_map, List.length_map, Function.comp_def]
private theorem foldl_add_map (f : Nat → Nat) (xs : List Nat) (z : Nat) :
    xs.foldl (fun total t => total + f t) z = z + (xs.map f).sum := by
  induction xs generalizing z with
  | nil => simp
  | cons a l ih => simp [List.foldl_cons, ih, Nat.add_assoc]

/-- Exact key list; the following kernel proof checks the table against
    the original modular arithmetic, rather than assuming a histogram. -/
private def keys23Table : List Nat := [
  43, 311, 378, 93, 157, 181, 206, 457, 389, 11, 1, 42, 32, 115, 47, 298,
  323, 347, 411, 126, 193, 418, 172, 129, 3, 422, 281, 401, 65, 398, 58, 12,
  423, 167, 117, 71, 192, 64, 189, 309, 168, 126, 150, 289, 55, 194, 344, 394,
  35, 419, 358, 225, 59, 4, 305, 39, 340, 285, 119, 447, 386, 309, 411, 83,
  332, 406, 36, 110, 359, 442, 95, 253, 456, 226, 393, 440, 451, 452, 2, 49,
  216, 447, 189, 347, 368, 458, 267, 425, 96, 254, 63, 153, 60, 198, 457, 402,
  11, 373, 85, 436, 148, 49, 119, 64, 323, 304, 39, 117, 351, 365, 295, 309,
  82, 160, 356, 199, 362, 7, 375, 197, 224, 436, 2, 285, 192, 298, 280, 180,
  67, 102, 207, 166, 371, 330, 435, 9, 357, 257, 76, 29, 5, 197, 85, 452,
  340, 71, 47, 255, 60, 426, 19, 398, 152, 90, 400, 338, 92, 10, 64, 430,
  235, 29, 375, 373, 451, 39, 117, 115, 4, 396, 42, 366, 308, 379, 131, 61,
  411, 341, 93, 164, 106, 430, 76, 7, 11, 440, 305, 167, 32, 72, 63, 103,
  208, 401, 301, 26, 123, 50, 415, 342, 439, 164, 64, 257, 362, 402, 393, 4,
  423, 42, 450, 403, 236, 5, 263, 105, 452, 369, 120, 46, 416, 342, 93, 10,
  357, 199, 457, 226, 59, 12, 1, 460, 449, 402, 235, 4, 262, 104, 451, 368,
  119, 45, 415, 341, 92, 9, 356, 198, 456, 225, 58, 11, 419, 38, 457, 68,
  59, 99, 204, 397, 297, 22, 119, 46, 411, 338, 435, 160, 60, 253, 358, 398,
  389, 429, 294, 156, 21, 450, 454, 385, 31, 355, 297, 368, 120, 50, 400, 330,
  82, 153, 95, 419, 65, 457, 346, 344, 422, 10, 88, 86, 432, 226, 31, 397,
  451, 369, 123, 61, 371, 309, 63, 442, 35, 401, 206, 414, 390, 121, 9, 376,
  264, 456, 432, 385, 204, 104, 452, 26, 131, 90, 295, 254, 359, 394, 281, 181,
  163, 269, 176, 459, 25, 237, 264, 86, 454, 99, 262, 105, 301, 379, 152, 166,
  96, 110, 344, 422, 157, 138, 397, 342, 412, 313, 25, 376, 88, 450, 59, 4,
  263, 401, 308, 398, 207, 365, 36, 194, 3, 93, 114, 272, 14, 245, 412, 459,
  9, 10, 21, 68, 235, 5, 208, 366, 19, 102, 351, 425, 55, 129, 378, 50,
  152, 75, 14, 342, 176, 121, 422, 156, 457, 402, 236, 103, 42, 426, 67, 117,
  267, 406, 172, 311, 335, 293, 152, 272, 397, 269, 390, 344, 294, 38, 449, 403,
  63, 396, 60, 180, 39, 458, 332, 289, 43, 268, 335, 50, 114, 138, 163, 414,
  346, 429, 419, 460, 450, 72, 4, 255, 280, 304, 368, 83, 150, 418
]
private theorem keyList23_exact : keyList 461 23 23 = keys23Table := by
  decide +kernel
private theorem collisionEnergy_keys (N K a : Nat) : collisionEnergy N K a =
    (((List.range N).map (fun t => (keyList N K a).count t)).map (fun c => c*c)).sum := by
  unfold collisionEnergy
  rw [foldl_add_map, Nat.zero_add, List.map_map]
  apply congrArg List.sum
  apply List.map_congr_left
  intro t ht
  simp only [Function.comp_def, countAt_eq_count]
/-- Count each finite residue block independently to bound kernel memory. -/
private theorem counts23_block_0 : ((List.range' 0 32).map (fun t => keys23Table.count t)) = [0, 2, 2, 2, 6, 3, 0, 2, 0, 4, 4, 4, 2, 0, 2, 0, 0, 0, 0, 2, 0, 2, 1, 0, 0, 2, 2, 0, 0, 2, 0, 2] := by
  decide +kernel
private theorem counts23_block_32 : ((List.range' 32 32).map (fun t => keys23Table.count t)) = [2, 0, 0, 2, 2, 0, 2, 4, 0, 0, 4, 2, 0, 1, 2, 2, 0, 2, 4, 0, 0, 0, 0, 2, 0, 0, 2, 4, 4, 2, 0, 4] := by
  decide +kernel
private theorem counts23_block_64 : ((List.range' 64 32).map (fun t => keys23Table.count t)) = [4, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 2, 0, 0, 0, 0, 0, 2, 2, 0, 2, 2, 0, 2, 0, 2, 0, 2, 4, 0, 2] := by
  decide +kernel
private theorem counts23_block_96 : ((List.range' 96 32).map (fun t => keys23Table.count t)) = [2, 0, 0, 2, 0, 0, 2, 2, 2, 2, 1, 0, 0, 0, 2, 0, 0, 0, 2, 2, 0, 4, 0, 4, 2, 2, 0, 2, 0, 0, 2, 0] := by
  decide +kernel
private theorem counts23_block_128 : ((List.range' 128 32).map (fun t => keys23Table.count t)) = [0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 4, 2, 0, 0, 2, 2, 0, 0] := by
  decide +kernel
private theorem counts23_block_160 : ((List.range' 160 32).map (fun t => keys23Table.count t)) = [2, 0, 0, 2, 2, 0, 2, 2, 1, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0] := by
  decide +kernel
private theorem counts23_block_192 : ((List.range' 192 32).map (fun t => keys23Table.count t)) = [2, 1, 2, 0, 0, 2, 2, 2, 0, 0, 0, 0, 2, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0] := by
  decide +kernel
private theorem counts23_block_224 : ((List.range' 224 32).map (fun t => keys23Table.count t)) = [1, 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2] := by
  decide +kernel
private theorem counts23_block_256 : ((List.range' 256 32).map (fun t => keys23Table.count t)) = [0, 2, 0, 0, 0, 0, 2, 2, 2, 0, 0, 2, 1, 2, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0] := by
  decide +kernel
private theorem counts23_block_288 : ((List.range' 288 32).map (fun t => keys23Table.count t)) = [0, 2, 0, 0, 0, 1, 2, 2, 0, 2, 2, 0, 0, 2, 0, 0, 2, 2, 0, 0, 2, 4, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0] := by
  decide +kernel
private theorem counts23_block_320 : ((List.range' 320 32).map (fun t => keys23Table.count t)) = [0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 2, 0, 0, 2, 0, 2, 2, 4, 0, 4, 0, 2, 2, 0, 0, 0, 2] := by
  decide +kernel
private theorem counts23_block_352 : ((List.range' 352 32).map (fun t => keys23Table.count t)) = [0, 0, 0, 1, 2, 2, 2, 2, 0, 0, 2, 0, 0, 2, 2, 0, 4, 2, 0, 2, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0] := by
  decide +kernel
private theorem counts23_block_384 : ((List.range' 384 32).map (fun t => keys23Table.count t)) = [0, 2, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 4, 4, 0, 2, 4, 4, 2, 0, 0, 2, 0, 0, 0, 0, 4, 2, 0, 2, 2] := by
  decide +kernel
private theorem counts23_block_416 : ((List.range' 416 32).map (fun t => keys23Table.count t)) = [1, 0, 2, 4, 0, 0, 4, 2, 0, 2, 2, 0, 0, 2, 2, 0, 2, 0, 0, 2, 2, 0, 0, 1, 2, 0, 2, 0, 0, 0, 0, 2] := by
  decide +kernel
private theorem counts23_block_448 : ((List.range' 448 13).map (fun t => keys23Table.count t)) = [0, 2, 4, 4, 4, 0, 2, 0, 3, 6, 2, 2, 2] := by
  decide +kernel
private theorem range23_blocks : List.range 461 = List.range' 0 32 ++ List.range' 32 32 ++ List.range' 64 32 ++ List.range' 96 32 ++ List.range' 128 32 ++ List.range' 160 32 ++ List.range' 192 32 ++ List.range' 224 32 ++ List.range' 256 32 ++ List.range' 288 32 ++ List.range' 320 32 ++ List.range' 352 32 ++ List.range' 384 32 ++ List.range' 416 32 ++ List.range' 448 13 := by
  decide +kernel
set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
private theorem counts23_exact : ((List.range 461).map (fun t => keys23Table.count t)) = [
  0, 2, 2, 2, 6, 3, 0, 2, 0, 4, 4, 4, 2, 0, 2, 0,
  0, 0, 0, 2, 0, 2, 1, 0, 0, 2, 2, 0, 0, 2, 0, 2,
  2, 0, 0, 2, 2, 0, 2, 4, 0, 0, 4, 2, 0, 1, 2, 2,
  0, 2, 4, 0, 0, 0, 0, 2, 0, 0, 2, 4, 4, 2, 0, 4,
  4, 2, 0, 2, 2, 0, 0, 2, 2, 0, 0, 1, 2, 0, 0, 0,
  0, 0, 2, 2, 0, 2, 2, 0, 2, 0, 2, 0, 2, 4, 0, 2,
  2, 0, 0, 2, 0, 0, 2, 2, 2, 2, 1, 0, 0, 0, 2, 0,
  0, 0, 2, 2, 0, 4, 0, 4, 2, 2, 0, 2, 0, 0, 2, 0,
  0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0,
  0, 0, 0, 0, 1, 0, 2, 0, 4, 2, 0, 0, 2, 2, 0, 0,
  2, 0, 0, 2, 2, 0, 2, 2, 1, 0, 0, 0, 2, 0, 0, 0,
  2, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0,
  2, 1, 2, 0, 0, 2, 2, 2, 0, 0, 0, 0, 2, 0, 2, 2,
  2, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0,
  1, 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2, 1, 0, 0,
  0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2,
  0, 2, 0, 0, 0, 0, 2, 2, 2, 0, 0, 2, 1, 2, 0, 0,
  2, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 0, 0,
  0, 2, 0, 0, 0, 1, 2, 2, 0, 2, 2, 0, 0, 2, 0, 0,
  2, 2, 0, 0, 2, 4, 0, 2, 0, 1, 0, 0, 0, 0, 0, 0,
  0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 2, 0, 0, 2,
  0, 0, 2, 0, 2, 2, 4, 0, 4, 0, 2, 2, 0, 0, 0, 2,
  0, 0, 0, 1, 2, 2, 2, 2, 0, 0, 2, 0, 0, 2, 2, 0,
  4, 2, 0, 2, 0, 2, 0, 2, 2, 0, 2, 2, 0, 0, 0, 0,
  0, 2, 1, 0, 0, 2, 2, 0, 0, 2, 2, 0, 2, 4, 4, 0,
  2, 4, 4, 2, 0, 0, 2, 0, 0, 0, 0, 4, 2, 0, 2, 2,
  1, 0, 2, 4, 0, 0, 4, 2, 0, 2, 2, 0, 0, 2, 2, 0,
  2, 0, 0, 2, 2, 0, 0, 1, 2, 0, 2, 0, 0, 0, 0, 2,
  0, 2, 4, 4, 4, 0, 2, 0, 3, 6, 2, 2, 2
] := by
  rw [range23_blocks]
  simp only [List.map_append, counts23_block_0, counts23_block_32, counts23_block_64, counts23_block_96, counts23_block_128, counts23_block_160, counts23_block_192, counts23_block_224, counts23_block_256, counts23_block_288, counts23_block_320, counts23_block_352, counts23_block_384, counts23_block_416, counts23_block_448]
  <;> decide +kernel

theorem k23_energy :
    collisionEnergy 461 23 23 = 1190 := by
  rw [collisionEnergy_keys, keyList23_exact, counts23_exact]
  decide +kernel

theorem k23_has_excess :
    collisionEnergy 461 23 23 > forcedBaseline 23 := by
  rw [k23_energy]
  decide +kernel

#print axioms k11_generic_energy
#print axioms k11_exceptional_energy
#print axioms k13_generic_energy
#print axioms k13_exceptional_energy
#print axioms k23_energy
#print axioms k23_has_excess

#print axioms k11_generic_generator
#print axioms k11_generic_pair_count
#print axioms k11_generic_is_forced
#print axioms k11_exceptional_generator
#print axioms k11_exceptional_pair_count
#print axioms k11_exceptional_has_excess
#print axioms k13_generic_generator
#print axioms k13_generic_pair_count
#print axioms k13_generic_is_forced
#print axioms k13_exceptional_generator
#print axioms k13_exceptional_pair_count
#print axioms k13_exceptional_has_excess
#print axioms k23_generator
#print axioms k23_pair_count
#print axioms k23_forced_baseline
end Bgs.CayleyEnergy
