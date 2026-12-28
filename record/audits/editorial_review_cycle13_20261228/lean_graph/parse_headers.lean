import Lean

open Lean Lean.Parser

def main (files : List String) : IO UInt32 := do
  for path in files do
    let txt ← IO.FS.readFile path
    let ctx := Parser.mkInputContext txt path
    let (header, _, msgs) ← Parser.parseHeader ctx
    if msgs.hasErrors then
      for msg in msgs.toList do
        IO.eprintln (← msg.toString)
      return 1
    if let `(Module.header| $[module]? $[prelude]? $imports*) := header then
      let mut names : Array String := #[]
      for item in imports do
        if let `(Module.import| $[public]? $[meta]? import $[all]? $mod) := item then
          let n := mod.getId.toString
          if n == "Bgs" || n.startsWith "Bgs." then
            names := names.push n
        else
          IO.eprintln s!"unhandled import: {path}"
          return 2
      IO.println (Json.compress (toJson (path, names)))
    else
      IO.eprintln s!"unhandled header: {path}"
      return 3
  return 0
