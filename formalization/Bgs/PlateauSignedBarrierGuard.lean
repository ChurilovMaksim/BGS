def plateauCosPhase (x y : Int) : Int :=
  let r := (x-y) % 4
  if r = 0 then 1 else if r = 2 then -1 else 0

def plateauMotifContributions (motif : List Int) : List Int :=
  motif.flatMap (fun x => motif.map (fun y => plateauCosPhase x y))

def plateauMotifStats (motif : List Int) : Int × Nat × Int × Int :=
  let c := plateauMotifContributions motif
  (c.sum, c.length, (c.map (fun z => max 0 z)).sum, (c.map (fun z => max 0 (-z))).sum)

-- Exact fourth-root arithmetic only; not the Fourier/periodization proof.
example : plateauMotifStats [0,5,10,15] = (0,16,4,4) := by decide
example : plateauMotifStats [0,5,8,13] = (8,16,8,0) := by decide
-- Common denominators 3 and 6 for the exact rational margins.
example : (2*(4:Int)+8)-(2*0+8) = 8 := by decide
example : 2*((2*(4:Int)+8)-(2*0+8)) = (2*4+8) := by decide
example : (16:Int)-1 = 3*5 := by decide
