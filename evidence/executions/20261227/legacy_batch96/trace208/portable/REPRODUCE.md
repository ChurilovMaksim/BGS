# TRACE208 targeted raw-matrix and spectral re-certification

Portable wrapper copies unchanged tracked sources:
- computations/verification/lineH/code/{cert49_build.py,ghat_arb.py,rig_spec.py,bounds49.py,kappa_check.py}
- computations/verification/lineE/step2/lawlib.py
- computations/verification/lineH/referee/code/ref_rig.py

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch208 targeted

The package sets BGS_REPO, prepares scratch local imports, installs python-flint==0.8.0, numpy==2.3.5, scipy==1.17.0 in scratch; Python3.12.16/OpenBLAS0.3.30, two threads used. Override PYTHON, BGS_THREADS or SKIP_PIP=1 only with suitable dependencies. Historical absolute imports assume old workspace dirs absent; use isolated environment. No repository modifications. Need >=1.5GB disk for original two raw arrays and generous RAM (V0 D6762), more if future full run. prepare copies only and smoke-tested.

Targeted mode recreates E0/V0 original matrices, full E0 rest contour R=1.0,p20. Exact expected SHA256:
- E0 mid 382a79929e9dfe64cf81216a043b40ff4c8eefe75cc7d983ea6ac93b523a2447
- E0 rad 8ceec97481082a2aad922405fee5b6a667a8f6bfac4d0c49d587f4aa6b7cc2a9
- V0 mid ee7f094edbb63d6d64c397361a1d12cacb15fcb9731b3b0f9a48bc2449f332c0
- V0 rad 30185a212a4e4dadd4a4357505a3a78204ff4bd92dcb7ec43d6eff0bf3b958da
Fresh prior E0 strict F=[.05302959927 +/-4.22e-12]. verify_results.py compares regenerated arrays against tracked certificate provenance, scalar metadata and strict E0 Arb bound, rejects -O. If hashes differ with new dependency version, wrapper correctly fails exact-hash check; investigate rather than interpreting as theorem failure.

Full future mode:

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch208-full full

Builds all V/E sectors, reruns eight archived author v4 contours with complete original scans, independent V0 referee certificate, then bounds49.py algebraic all-m assembly. Directory needs >=6GB disk (raw V ~1.1GB each, E ~0.35GB each), adequate RAM for dense powers; V0 alone historical ~1858s. Independent referee reads original JSON floats without upward padding, historical caveat; author v4 adds safe padding. Full future mode not executed; targeted mode's local constituent commands executed, wrapper preparation and syntax smoke-tested. Original IEEE/classical-zgemm premise remains, not proof of BLAS implementation. Partial fresh scope only. No canonical fixed-pin BGS result.
