# TRACE307 robust core recovery: portable second-stage replay

This standalone scalar certificate requires the separately verified, full fresh N21 input/coordinate bridge and matching regenerated N12 arrays. The old vector measurements remain historical scalar premises, not fresh archival identity. No repository writes. No Lean claim.

Prerequisites: CPython 3.12, NumPy 2.3.5, python-flint 0.8.0, standard binary64 OpenBLAS 0.3.30, single thread. Use the N21 complete regeneration package to produce full_replay.jsonl (3660 jobs/7320 A/B windows); regenerate N12 via tracked computations/verification/lineN12/code/a_ops.py and f_adapted.py with the N6 cert_core.py and n_cert.json. This is an independent second-stage postprocessor, not the expensive initial generation procedure. Exact input hashes are embedded and printed, to bind the exact newly certified coordinate witnesses. Different resulting bytes require a new first-stage audit and new binding, not removal of the hash guard. Old archive hashes are never claimed equal.

Run:

    REPO=/absolute/path/to/BGS
    FRESH=/absolute/path/to/verified-N21-output
    STAGE=/absolute/path/to/verified-N12-output
    BUNDLE=/absolute/path/to/this-checker
    unset PYTHONOPTIMIZE
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python "$BUNDLE/replay_trace307_recovery.py" --repo "$REPO" --fresh-jsonl "$FRESH/full_replay.jsonl" --adapted-npz "$STAGE/N12/logs/adapted_norm_t0.0_k0.45.npz" --aops-npz "$STAGE/N12/logs/a_ops.npz"

Tracked receipt evidence/executions/20261101/lineNgas/receipt.json verifies exact archive files relative to checkout: computations/verification/lineN16/logs/conv_vec_replay.out; lineN15/code/conv.py, logs/c3_mid.out; lineN12/code/a_ops.py, f_adapted.py, logs/adapted_norm_t0.0_k0.45.json. Matching archive rows: computations/verification/lineN15/logs/c3_mid.jsonl. All 1560 original rows and 1350 pair contributions evaluated against independently regenerated windows; arrays streamed by one 495x495 block. Verified exact fresh inputs:

    c9589061fc40d05b44c1f9b98282c437988341c67cb92a25ceb73e825d99d978 full_replay.jsonl
    56946112b01b589f7327975a506f9ee0c91ba5f0e27f6d0b940ab5cc3dd55f3a adapted_norm_t0.0_k0.45.npz
    a382df3a0733749d9aee4666226a43b891cb3fcf160feda5e7f13e7e27d54df7 a_ops.npz

Upper bounds 5.144360242190855e-7 fresh quotient; 5.144360243251696e-7 exact core pole/projector; 5.144585653938547e-7 historical robust class (old normalized projection errors <=1e-9, overlap>.153; conditional on historical scalar receipts). All below 5.14476e-7. Raw old array bytes absent, no assertion old scalar residuals reproduced; fresh equivalent witnesses and invariant projected core separate from H4 true-functional cap. Correct interpretation requires prior independently certified N21 projection/chain estimates, not merely three arbitrary files. 

Actual exact fresh regenerated inputs rerun exit 0. Optimized guard exited 1 for both -O and PYTHONOPTIMIZE=2. MANIFEST.sha256 hashes checker and logs. See audit.md for dependency impact and review of draft tranche 1790–1799.
