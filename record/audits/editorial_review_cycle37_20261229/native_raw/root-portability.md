# Portable replay and source scope

The original agent package is preserved byte-for-byte; its SHA256SUMS remains the original manifest. Fresh rational Faulhaber, Arb256 Newton and control outputs reproduced the sealed receipts byte-for-byte. The original scripts used a scratch-baseline path; the additional portable wrappers do not edit the sealed originals. In a checkout with both complete archived cycle35/cycle36 agent seals and historical commit `a0aaeef504b186244062de381b6e85271d707827` fetched, execute:

```sh
python verify_sources_historical.py --repo /path/to/BGS
python verify_controls_portable.py --repo /path/to/BGS
python -O verify_controls_portable.py --repo /path/to/BGS
python raw_taylor.py
python -O raw_taylor.py
python independent_arb.py --bits 256
python -O independent_arb.py --bits 384
```

`--current` additionally checks byte identity of the historical scientific source files to the current checkout and is intended only for the original baseline, not for a later legitimate append-only revision. The historical registry is always bound to its exact Git blob hash. The controls wrapper requires and rehashes every member of both tracked prerequisite manifests, checks the rational and Arb input copies against both archives, and derives the downstream first-return caps from archived outputs. It fails if prerequisite packages are absent; no scratch paths are consulted. `python-flint==0.8.0` is used for directed Arb. No native spectrum diagonalization or new Lean formalization is claimed.
