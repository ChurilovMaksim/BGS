# TRACE223 targeted raw-matrix regeneration and three fresh spectral decisions

Portable wrapper copies unchanged sources:
- computations/verification/lineJ/code/{certG_build_sector.py,gstates_sector.py,rig_dom3b.py,rig_disc.py,rig_spec.py}
- computations/verification/lineI/dom_v3/{gstates.py,law.py}

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch223 targeted

Fresh Python3.12.16, python-flint0.8.0, NumPy2.3.5, SciPy1.17.0, OpenBLAS0.3.30; wrapper installs pinned libs in scratch, pins 2 OpenBLAS/OMP threads. PYTHON, BGS_THREADS override; SKIP_PIP=1 only with dependencies already on PYTHONPATH. prepare copies only and smoke-tested. No repo writes; isolated env without historical absolute imports. Targeted mode ~720MB data, more RAM.

Source +2 m9 s4 V produces 8 classes. Crucial b1 exact historical midpoint SHA256 3a2e256f2e4363579888a1c4673a80e746578de99e2b14f786654ac8dbb0ea81. Five of eight midpoints match archive; radius hashes can change with flint, so **all fresh tests use newly built radius arrays**. Record every data SHA in data.sha256. Fresh prior decisive F=[5.162700575e-7 +/-2.24e-17] count3, small disc r=1e-7 F=[.1934367891 +/-4.78e-11] count1; competing b0 R1.176 p64 F=[1.639024276e-9 +/-3.45e-19]. Rounded interval [1.28359503,1.28359524] justified; previous inward upper .2327 not safe. Tiny r=1e-8 negative control not theorem failure.

Full future spectral replay:

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch223-full full
    # optional disk-bounded mode, deletes ONLY generated scratch matrices after all prefix certificates pass and hashes persisted
    BGS_DROP_RAW=1 bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch223-full-bounded full

Full retention needs >10GB disk. Driver rebuilds 16 prefixes (a ±2, m9/15, S0/2/4/6, E/V) using archive run_cert_build.sh parameters. Enumerates tracked final certified JSON argv provenance from lineJ/logs/cert (exact 122 rest, 6 count, 6 disc; all argv basenames checked against source filenames), executes each original contour and verifies strict fresh result. Records new data hashes, differences relative to archive, all 134 individual fresh decisions. Does not reassemble entire downstream growth proof: full assembly requires subsequently rerunning tracked lineJ/code/assemble_v2.py with model_cross.py dependencies, original lineF certV_eta2_a4_tight.json, exact sectors_exact.json, fresh per-prefix metadata and 134 certificates (all local path remapping). Separate TRACE225 audit performed exact reassembly from archives using corrected outward endpoint.

Full expensive mode not executed. Targeted local constituent commands already executed; wrapper preparation and syntax smoke-tested only. Keep partial fresh status (3/134) until all run and dependent assembly genuinely complete, preserve IEEE/classical-zgemm/Arb assumptions. Not a literal fixed-pin BGS solution or new Lean.
