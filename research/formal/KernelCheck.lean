import Lean
import Lean.Replay
open Lean

/- Replay the compiled local constants in a fresh environment importing
only Std. Reject local axioms, unsafe code, and unexpected transitive axioms.
This checker is an executable, separate from the mathematical library. -/
def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  if args.isEmpty then throw (IO.userError "No modules supplied")
  let mut ds : Std.HashMap Name ConstantInfo := {}
  let mut thms := 0
  let mut companions := ["LocalMoments.total._unsafe_rec", "LocalMoments.mass._unsafe_rec",
    "LocalMoments.word._unsafe_rec", "UAI5.parity._unsafe_rec",
    "Komorebi.Transfer.total._unsafe_rec", "LocalContact.power._unsafe_rec",
    "LocalContact.orbitProduct._unsafe_rec"]
  for mod in args do
    let file ← findOLean mod.toName
    let expected ← IO.FS.realPath (System.FilePath.mk ".lake" / "build" / "lib" / "lean" / (mod ++ ".olean"))
    unless (← IO.FS.realPath file) == expected do
      throw (IO.userError s!"Unexpected module path for {mod}")
    let (md, _) ← readModuleData file
    let old := ds.size
    let before := thms
    for c in md.constants do
      -- The compiler emits an executable companion for structural recursion.
      -- Omit only those companions. The external dependency check below fails
      -- if any retained logical constant actually references an omitted name.
      if (c.isUnsafe || c.isPartial) && c.name.toString.endsWith "._unsafe_rec" then
        unless companions.contains c.name.toString do
          throw (IO.userError s!"Unexpected compiler companion {c.name}")
        companions := companions.erase c.name.toString
        IO.println s!"  Omitting compiler companion {c.name}"
        continue
      if c.isUnsafe || c.isPartial then throw (IO.userError s!"Non-kernel declaration {c.name}")
      if let .axiomInfo _ := c then throw (IO.userError s!"Local axiom {c.name}")
      if let .thmInfo _ := c then thms := thms + 1
      if ds.contains c.name then throw (IO.userError s!"Duplicate declaration {c.name}")
      ds := ds.insert c.name c
    if before == thms then throw (IO.userError s!"No theorems in {mod}")
    IO.println s!"{mod}: {ds.size - old} constants, {thms-before} theorem constants"
  unless companions.isEmpty do throw (IO.userError s!"Missing compiler companions {companions}")
  let base ← importModules #[{ module := `Init }, { module := `Std }] {}
  let checked ← base.replay ds
  let mut external : NameSet := {}
  for (n,c) in ds.toList do
    unless checked.contains n do throw (IO.userError s!"Replay omitted {n}")
    for x in c.getUsedConstantsAsSet do
      unless ds.contains x do
        unless base.contains x do throw (IO.userError s!"Missing dependency {x}")
        external := external.insert x
  let inspect : CoreM NameSet := do
    let mut out : NameSet := {}
    for x in external do
      for a in ← collectAxioms x do
        unless [`propext, `Classical.choice, `Quot.sound].contains a do
          throwError "Nonstandard axiom {a} used through {x}"
        out := out.insert a
    return out
  let (used,_) ← inspect.toIO { fileName := "KernelCheck", fileMap := default, maxHeartbeats := 0 }
    {env := base}
  IO.println s!"External dependencies: {external.toList.length}. Axioms: {used.toList.map toString}"
  IO.println s!"Kernel replay passed for {ds.size} constants including {thms} theorem constants."

