# TRACE173 guarded full checkpoint 55/93
All 55 intervals 0..54 and 220/372 subcases freshly hardened, strict exact Fraction verification against .999820,1.43e7. No failure. Clean requested pause before interval55 via actual pause.request; driver exited0 and lock released, no in-flight child. Large-phase prior peak 2.94GiB. No heavy concurrent run. Resume after exclusive V208 pilot and memory guard:
    cd /tmp/legacy-recheck173
    rm full_hardened/pause.request
    PYTHONPATH=deps OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python full_guarded.py --mode hardened --start 55 >> guarded_full.log 2>&1
Exact result digests checkpoint55.sha256. Prior 50-checkpoint intentionally forced fail-closed sentinel because earlier runner lacked live pause flag; new clean pause mechanism proven. Full 93/93 not yet complete. No repo edits.
