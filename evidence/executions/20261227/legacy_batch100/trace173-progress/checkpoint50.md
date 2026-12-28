# TRACE173 guarded full replay checkpoint at 50/93

A complete hardened replay is underway, currently intentionally paused at completed interval index49 (first 50 of 93 exact original adjacent intervals, 200 a=0,1,2,3 cases). All 50 certified output files have strict exact Fraction bounds rho +1e-7 <.999820 and C×1.000001 <1.43e7. Max observed padded rho=.9998197909970697 index0, max C=14296316.756168842 index11. SHA of every result in full_checkpoint.sha256, raw logs and atomic journal in full_hardened/. Original CA-fp plus hardened Arb coefficient/dropped mass and directed endpoint assumptions; uniform N-coordinate arithmetic guard for all 93 parameters independently established error <9.854e−12 against ±1e−9, rectangle margin >2, exact small letter image margin >.17157. No failure; not full 93/93 yet.

The previous driver had no live pause request support; to honor mutually exclusive dense V208 pilot scheduling, a deliberately empty/non-result sentinel directory at future output path 050 caused fail-closed read after interval49 atomically validated and printed PASS. Driver exited before launching next interval, lock released, sentinel removed. This was an orchestration pause, not a numerical failure. All 0–49 output files remain validated, and no interval computation interrupted. Future driver now checks full_hardened/pause.request before each interval; create that file to request clean boundary pause, remove before resume. Resume one worker:

    cd /tmp/legacy-recheck173
    PYTHONPATH=deps OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python full_guarded.py --mode hardened --start 50 >> guarded_full.log 2>&1

Ensure no active lock, no dense V208 child, available RAM >=4.5GiB before heavy interval; guard polls before starts and terminates child on MemAvailable<0.7GiB. Current heavy peak2.85GiB (earlier historical high up to3.23GiB). No concurrent heavy runs. Future full completion requires IDs exactly 0..92 and 372 strict case inequalities. No repo writes.
