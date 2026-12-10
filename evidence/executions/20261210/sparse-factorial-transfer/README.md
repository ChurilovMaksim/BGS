# Sparse-label factorial transfer: scoped verification

Base: 952554217510947d091807f0a17b6efc82438e3a. The following
checks were run locally on its proposed TRACE-366 successor.

- With Lean 4.33.1 (official toolchain build
  819816b2e0a3bf405af45ae5c7af2491d8f5bee6), the command
  lean formalization/Bgs/SparsePairTransfer.lean passed. Its five
  printed axiom reports contain only propext, Classical.choice
  and Quot.sound. Scope: discrete pair-occupancy algebra, not the
  general-order analytic argument, the covering, or a limiting law.
- Run python3 -O computations/verification/sparse_factorial_transfer_20261210.py
  and compare its output with [replay.json](replay.json). The local run
  used Python 3.12.16; the calculation is in exact rational and integer
  arithmetic. Families include cropped powers (orders two through six),
  periodic configurations (with coincident labelled points and seam
  crossings), and the sparse packet example. These are synthetic data,
  not eigenspectra of the kicked cat.
- Separate project reviewers reconstructed the occupancy estimate and
  checked the covering, the contact condition, the sparse-packet
  obstruction, and transport to the previously designated WKB polar
  spectrum. This is not external refereeing.

Hashes of the checked source files:

    4ab0e6467bbc710c696d3466cc9a035d1c38e16b5e0f7af8a409e7069aa6e836  formalization/Bgs/SparsePairTransfer.lean
    c932ba1a85393affaa9c888dd11da5aada38212dad738aba01796a8e0871abaa  computations/verification/sparse_factorial_transfer_20261210.py

Only the individual Lean module was compiled locally. Full Lake and
manuscript build status belongs to CI. The local strict manuscript
reference and label audit passed; the local TeX installation could not
supply the format file for PDF compilation. No physical factorial
correlation limit or previously open claim was verified by this run.
