/- Draft for pinned Lean 4.33.1.
Intentionally a non-module file: the frontend loads private olean data.
Do not add this scanner to the library import closure.
Run only after an exact clean-tree build, via lake env lean.
-/
import Bgs
import Lean.Util.CollectAxioms
import Lean.Data.Json.Printer

open Lean Elab Command

namespace BgsAxiomAudit

/-- Structural name representation: string and numeric components remain
distinct; do not rely on pretty-printer abbreviations or namespace opens. -/
private def nameParts : Name → Array Json
  | .anonymous => #[]
  | .str p s => (nameParts p).push (.str s)
  | .num p n => (nameParts p).push (n : Json)

private def projectModule (n : Name) : Bool :=
  n == `Bgs || n.toString.startsWith "Bgs."

private def owner (env : Environment) (modules : Array Name) (n : Name) : Option Name := do
  let idx ← env.getModuleIdxFor? n
  modules[idx.toNat]?

private def kind : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "definition"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quotient"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"

/-- A necessary syntactic shape for generated native-decision evidence.
A matching name/shape alone is not authorization. -/
private def boolEqTrue (ci : ConstantInfo) : Bool :=
  match ci with
  | .axiomInfo v =>
    let e := v.type
    let a := e.getAppArgs
    e.isAppOfArity ``Eq 3 &&
      a[0]? == some (mkConst ``Bool) &&
      a[2]? == some (mkConst ``Bool.true) &&
      !(e.hasFVar || e.hasMVar)
  | _ => false

private def axiomRow (env : Environment) (modules : Array Name) (ax : Name) :
    CommandElabM Json := do
  let some ci := env.find? ax | throwError "Axiom metadata unavailable for {ax}"
  let some mod := owner env modules ax | throwError "Axiom module unavailable for {ax}"
  return Json.mkObj [
    ("name", .str ax.toString), ("key", .arr (nameParts ax)),
    ("module", .str mod.toString), ("kind", .str (kind ci)),
    ("unsafe", .bool ci.isUnsafe), ("boolean_eq_true", .bool (boolEqTrue ci))]

/-- Emits all project-owned constants, not merely theorem names or public
names. Module provenance comes from the compiler environment rather than
from the namespace written in source. Missing module/proof metadata is
an error. The separate policy validator rejects disallowed trust. -/
def scan : CommandElabM Unit := do
  let some outfile ← IO.getEnv "BGS_AXIOM_SCAN_OUT"
    | throwError "BGS_AXIOM_SCAN_OUT must be set"
  let env ← getEnv
  if env.header.isModule then throwError "Audit must be a non-module file"
  if env.header.trustLevel != 0 then throwError "Audit requires trust level zero"
  let modules := env.header.moduleNames
  let privateMods := env.header.importAllModules.map (·.module)
  let mut moduleRows : Array Json := #[]
  for mod in env.header.modules do
    if projectModule mod.module then
      unless mod.hasData && privateMods.contains mod.module do
        throwError "Missing private module data: {mod.module}"
      moduleRows := moduleRows.push (Json.mkObj [
        ("name", .str mod.module.toString),
        ("has_data", .bool mod.hasData), ("private_loaded", .bool true)])
  let targets := env.constants.fold (fun acc n ci =>
    match owner env modules n with
    | some mod => if projectModule mod then acc.push (n, ci, mod) else acc
    | none => acc) (#[] : Array (Name × ConstantInfo × Name))
  if targets.isEmpty then throwError "No project-owned constants"
  -- Check actual serialized module data against the selected kernel map.
  -- Cross-module duplicate ownership is rejected rather than silently omitted.
  let data := env.header.moduleData
  unless data.size == modules.size do throwError "Serialized module data mismatch"
  let mut expected : Std.HashMap Name Name := {}
  for h : i in [:modules.size] do
    let mod := modules[i]
    if projectModule mod then
      let some md := data[i]? | throwError "Missing serialized module: {mod}"
      unless md.constNames.size == md.constants.size do
        throwError "Serialized name/constant size mismatch: {mod}"
      for n in md.constNames, ci in md.constants do
        unless n == ci.name do throwError "Serialized declaration name mismatch: {n}"
        if expected.contains n then throwError "Duplicate serialized declaration: {n}"
        unless owner env modules n == some mod do
          throwError "Serialized declaration owner mismatch: {n}"
        expected := expected.insert n mod
  unless expected.size == targets.size do throwError "Serialized/kernel roster size mismatch"
  for (n, _, mod) in targets do
    unless expected[n]? == some mod do throwError "Kernel declaration missing from serialized roster: {n}"
  let mut rows : Array Json := #[]
  for (n, ci, mod) in targets do
    unless (env.find? n).isSome do throwError "Constant not visible: {n}"
    let axs ← Lean.collectAxioms n
    let axRows ← axs.mapM (axiomRow env modules)
    rows := rows.push (Json.mkObj [
      ("name", .str n.toString), ("key", .arr (nameParts n)),
      ("module", .str mod.toString), ("kind", .str (kind ci)),
      ("unsafe", .bool ci.isUnsafe), ("partial", .bool ci.isPartial),
      ("boolean_eq_true", .bool (boolEqTrue ci)),
      ("axioms", .arr axRows)])
  let receipt := Json.mkObj [
    ("schema", .str "bgs-environment-axiom-scan-v1"),
    ("private_environment", .bool true), ("trust_level", (0 : Json)),
    ("module_count", (moduleRows.size : Json)),
    ("declaration_count", (rows.size : Json)),
    ("serialized_declaration_count", (expected.size : Json)),
    ("modules", .arr moduleRows), ("declarations", .arr rows)]
  IO.FS.writeFile outfile receipt.compress
  logInfo m!"Environment axiom scan emitted {rows.size} declarations in {moduleRows.size} project modules"

end BgsAxiomAudit

set_option maxHeartbeats 0 in
run_cmd BgsAxiomAudit.scan
