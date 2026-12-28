-- UNCOMPILED PROTOTYPE; use only in temporary project audit, not as CI proof.
import Bgs
import Lean.Util.CollectAxioms

open Lean Elab Command

def censusKind : ConstantInfo → String
  | .axiomInfo _  => "axiom"
  | .defnInfo _   => "def"
  | .thmInfo _    => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _   => "quot"
  | .ctorInfo _   => "ctor"
  | .recInfo _    => "rec"
  | .inductInfo _ => "inductive"

elab "#bgs_full_axiom_census" : command => do
  let env := (← getEnv).setExporting false
  let mods := env.allImportedModuleNames
  -- Full map (both stages); imported module origin, not declaration prefix.
  let rows : Array (Name × Name × String) :=
    env.constants.fold (fun acc decl ci =>
      match env.getModuleIdxFor? decl with
      | none => acc
      | some idx =>
        match mods[idx.toNat]? with
        | none => panic! "invalid imported module index"
        | some origin =>
          let modName := origin.toString
          if modName == "Bgs" || modName.startsWith "Bgs." then
            acc.push (origin, decl, censusKind ci)
          else acc) #[]
  let rows := rows.qsort (fun a b => Name.lt a.2.1 b.2.1)
  logInfo m!"BGS_AX_COUNT|{rows.size}"
  for (origin, decl, kind) in rows do
    let axioms ← Lean.collectAxioms decl
    let axText := String.intercalate "," (axioms.toList.map toString)
    logInfo m!"BGS_AX|{origin}|{decl}|{kind}|{axText}"

#bgs_full_axiom_census
