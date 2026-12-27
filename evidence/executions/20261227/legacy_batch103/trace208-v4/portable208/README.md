# Candidate disk-streamed V208 single-sector pilot

Do not run while TRACE173 heavy matrix phase active. This is a candidate adaptive strict certificate, not a confirmed fresh V208 success. Four actual E208 sectors already freshly certified separately; V0/V2/V4/V6 remain outstanding. Original Line H computer-assisted proof remains historical support.

Plan only (default, no matrix loads/builds):
python pilot208.py --repo /path/to/BGS --work /disk/scratch/v208-pilot --sector 2

After supervisor explicitly checks shared memory and approves:
python pilot208.py --repo /path/to/BGS --work /disk/scratch/v208-pilot --sector 2 --execute --memory-clearance supervisor-approved --threads 2 --min-available-mib 4096 --max-child-rss-mib 1400 --timeout 7200

Default pilot V2 rest, D6762, R=1.45; adaptive powers1..16,24. V4 uses1..20,24; V6 same V2. V0 requires original two contours R=1.5,r1=.05; rank-one deflation candidate uses powers1..12,16,32. Both rest and dom candidate use disk-backed BGS_STREAM_GEMM=1, BGS_FINAL_GRAM=1, scratch fixed to disk-backed work/scratch. Sector zero can use --existing-prefix pointing to already authenticated actual midpoint/radius builder outputs; also supply --existing-sha-json containing independently authenticated build_json_sha256, mid_sha256, rad_sha256 from the prior actual builder receipt; the CLI checks these exactly, not just presence. All original builder input scripts pinned exact SHA, physical parameters fixed Line H V -1 2 .85 30 3.5 150 40 b ... 128 24. New work required, >=8GiB disk, reject tmpfs. One process at a time; guard polls Linux process RSS, MemAvailable, timeout and work/PAUSE; on violation terminate child and fail. No automatic retries, no silent radius weakening. Default flags never execute a heavy run accidentally.

Memory: D6762 one complex128 matrix ~698MiB. Stream_product maps B input, multiplies 256-row slabs of A into actual disk mmap output, flushes/releases pages, exact same classical dot-product error premise; Gram refinement computes 32-row blocks M[:,i:i+32]^*M and sums squares (no full resident G). Numerical scan and BLAS copies can still raise RSS; guard is essential, not a proof of a universal peak. Candidate dom avoids full LU/HA/BH residual copies: ARPACK proposes reflector, exact stored B midpoint computed row-wise on disk, original similarity residual assessed in row blocks and original rounding error bound retained, actual b21 and kappa, row b12 power errors convolved with certified N_j. The final Gram sqrt(Frob(G)+g_c f²+tinyAE) safely bounds midpoint spectral norm. These adaptations need separate independent review on fresh actual V208 output, and strict contour failure may require original sequential fallback. Do not promote status if candidate fails or stops.

Only plan-only and small synthetic sanity have been run. No actual large V208 job launched while FM's heavy TRACE173 work is active. The pilot does not solve literal BGS.

Additional streamed-slab exact test: test_stream.py (small d=5,17,33,65, 8-row slabs crossing boundaries) recomputes every complex dot in exact Fraction arithmetic and verifies full Frobenius product error, plus exact rational vector actions bounded by streamed Gram norm. 5,648 exact guards passed (stream-smoke.log). This is an arithmetic sanity check, not actual D6762 certificate.

First exclusive real pilot sector2 stopped at original builder RSS guard, before any matrix power: peak1,537,468KiB (~1501MiB) >1400MiB, minimum MemAvailable5,729,604KiB (~5.46GiB), no raw arrays/cert complete. This is a resource guard, not proof failure. Any retry requires fresh supervisor clearance and new work directory. Optional --max-builder-rss-mib keeps a separately approved raw builder cap while streamed certificate cap stays unchanged; do not raise either cap automatically.

## Raw builder memory repair (candidate, full V not yet replayed)
Two exclusive attempts with the original hash-pinned builder stopped safely:
first peak 1,537,468 KiB (1400 MiB cap), second peak 2,114,416 KiB
(1900 MiB builder-only cap). The second files have exact NPY byte sizes,
shape 6762² and expected dtypes, but metadata still has `sectors={}` and
there was no clean exit. They are not admissible authenticated inputs.

`stream_builder.py` transforms the exact original SHA, replacing only output
allocation with disk `open_memmap`, flush/discard at output-core boundaries,
and replacing full-array norm diagnostics by 64-row positive reductions
with explicit Arb gamma and subnormal bound. All coefficients, blocks,
entrywise radii and analytic truncation arithmetic remain unchanged.
Actual E smoke (D=882, K=5, K2=4) original vs transformed gave byte-identical
arrays and identical sector-independent metadata. No full V smoke done
while TRACE173 is active. Future exclusive run only after coordination:

```
python pilot208.py --repo REPO --work NEW_DISK_SCRATCH --sector 2 \
  --stream-builder --execute --memory-clearance supervisor-approved \
  --threads 2 --min-available-mib 4096 --max-child-rss-mib 1400 \
  --max-builder-rss-mib 1900 --timeout 1200
```

Builder final receipt (`sectors` and `secs`) is now mandatory; final
manifest includes original source hashes, transform and transformed source
hash, loader hash, exact execution logs SHA and certificate module hashes.
A streamed full V builder/certificate remains a candidate, not a claim
promotion. D=6762 original guard failures and 173 active work are a reason
to schedule the next exclusive window, not to lower mathematical standards.

Hardening follow-up: nonfinite mid/radius entries, negative radii, invalid
sum/norm diagnostics fail closed. Builder inputs and verifier sources are
hashed before and after the certificate, exact identity required. A second
small **V** smoke (D1127, b2, K5/K2=4, same s/rho/beta/Nmax/Rmax/prec)
passed byte-identical midpoint `96e815bbb41eedf506f5ce1396d871d55aec2767748c972e65a089bb08ca7b9f`
and radius `0c47e628cf6a1ea0b8ae009d0d151db67654f6d867a1ff5f6dc40e1b14bbd411`;
all sector-independent scalar metadata exact. Max children RSS 96012KiB.
Original and transformed smoke receipts retained separately from first E smoke.

After a successful V2/V4/V6 pilot, run the independent Fraction recurrence:

```
python redecide_rest.py --work NEW_DISK_SCRATCH --sector 2
```

This hashes the actual builder files, checks the original SHA transform, the
pre/post actual matrix receipts, all verifier sources and logs and exact
addition chain prefix, then recomputes the nonnormal residual and strict
contour decision from actual fresh Frobenius/spectral enclosures. It does
not calculate matrices itself or use any archived norm as proof.
