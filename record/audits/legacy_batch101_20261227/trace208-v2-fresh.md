# TRACE208 V2 strict fresh streamed replay

Actual complete V2 matrix: s=-1, eta=2, K0=2, rho=0.85, K=30, K2=24, beta=3.5, Nmax150, Rmax40, precision128, D6762; no archive matrix or power bound used in computation. Hash-pinned source transformation changes output storage and diagnostic norm reduction only. Full byte-identical raw matrix reconstruction versus historical v4 V2 provenance: midpoint SHA256 `3cfbcc3a271e76a517e12ba7071a48816a858ef0111e4d072622d8718a219d18`, radius `61f80451c096d6f8a22b10f9c682f001463425084bbd874e1909eb95dcbaa86f`.

Fresh 17 actual anchors 1–16,24 using exact addition-chain pair map, rigorous nonnormal multiplication residuals, final blockwise Gram bound and fresh entry radius/analytic perturbation. R=1.45, p=24:
`F_R2=[0.8714155326293538067822133 +/- 1.79e-26] < 1`.
Independent exact Fraction recurrence (outward dyadic endpoints, rational upper sqrt2) confirmed F≈0.87141553262935378<1, all actual pre/post array/build hashes, pinned source transformation, proof module hashes, execution logs and plan prefix exact. This uses the original classical IEEE BLAS premise, not theorem-level Lean proof.

Resource: builder exit0, peak1117164KiB, global min available6253032KiB,69.14s; certificate exit0 peak839332KiB, global min available7038364KiB,576.87s. FM paused cleanly at 55/93 TRACE173 intervals, notified to resume immediately following pilot clean exit. No overlap and no guard failure in this run. Original two failed guard attempts preserved separately; their incomplete arrays rejected as inputs.

Repro: `/tmp/legacy-spectrum-fast/portable208/pilot208.py` with `--stream-builder --execute --memory-clearance supervisor-approved --repo PINNED_REPO --work NEW_DISK_SCRATCH --sector 2 --threads 2 --min-available-mib 4096 --max-child-rss-mib 1400 --max-builder-rss-mib 1900 --timeout 1200`, then `redecide_rest.py --work SAME_WORK --sector 2`. Actual work/source/raw inputs `/workspace/scratch/c12a6acdc42e/v208-stream-pilot/`; this report directory copies small receipts only. Final manifest carries all provenance and execution details. Reproduce only with approved exclusive resource window.

**Scope:** V2 rest spectrum strictly inside |z|<1.45. TRACE208 fresh 5/8 contour count (four E plus V2). V0 dominant and V4/V6 rest still pending. No whole TRACE208 or further TRACE307 promotion. TRACE223/225 already complete independent fresh replay and unaffected. No literal BGS fixed-pin conclusion, no new theorem.
