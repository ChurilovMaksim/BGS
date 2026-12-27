# Formalization inventory scope recheck (FORMAL-001)

The registered 29 existing and 39 added leaf modules, the 8,776 Lake
jobs, and 589 new-layer public declarations refer to the historical
build receipt rather than the current whole repository. Keep that
receipt immutable. At main 91d25a6b39052faefd2650cfec09c28cf475b730,
the active root contains 455 unique direct imports, and the
`formalization/Bgs` tree contains 502 Lean source files. The pinned
toolchain is Lean 4.33.1 and Mathlib revision
0df444a360eaa60ab8c11dca51a86af692955474.

GitHub [the exact main scientific run](https://github.com/ChurilovMaksim/BGS/actions/runs/51974690308)
reported the formalization job successful (job 160697419577).
The separate computation job failed at the h209 invocation, repaired
in audit batch 1; no claim of all-check success on that main commit
is made. The successful compiler job is evidence for compilation of
that version, not a fresh whole-graph axiom census, and it does not
make every linked analytic result a Lean theorem. In particular
native_decide trust is different from kernel reduction, and a Lean
statement of an open conjecture is not a proof.

Source-level import counts were obtained by git show/ls-tree. They
are not a count of declarations, axioms or independent proofs. The
historic 589-declaration trust-boundary figure is not extrapolated
to new modules. New declarations must still compile on the exact
head and have their constituent scope documented.
