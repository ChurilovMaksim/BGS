# TRACE173 targeted fresh directed-rounding re-certification

Status: partial fresh replay; historical 93-interval result remains computer-assisted under its recorded arithmetic assumptions. No failed interval demonstrated. This supplement does not turn a partial replay into a complete new certificate.

## Reconstructed environment and minimal inputs
Historical certifier `computations/verification/lineB/independent_replay/code/t9_cert.py` is runnable with numpy, scipy, python-flint and the exact dictionary CK from its `core.py`. The latter imports cypari2 unnecessarily for this certifier (only CK is used). We copied the source verbatim to this temporary directory, retaining `core.original.py`, and extracted the exact rational CK dictionary unchanged into `core.py`. Copied the 93 exact binary-double endpoint pairs from `computations/verification/lineB/second_reader/code/b1_intervals.json`. Installed python-flint 0.8.0 into a temporary target directory; Python 3.12.16, numpy 2.3.5, scipy 1.17.0. No changes to repository or system packages. OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1 for fresh runs. Therefore historical environment is not fundamentally inaccessible.

Stored 93/93 interval JSONL summaries and their 372 subcase records do not include positive test vectors v, coefficient vector b(n), sparse A entries, or per-state inequalities. The scalar summaries are insufficient to reconstruct all finite directed checks without recomputing these inputs. The original heuristic v construction is not a mathematical assumption; a new v is acceptable if the complete positive check succeeds. Historical recorded runtimes sum to 11743 seconds (excluding 3 reused runs); memory peaks range substantially (last high eta 3.23GB, some intervals higher). Total fresh replay is a sustained computation, not a metadata check.

## Fresh original certifier runs
`run_subset.py 0 11`: chosen as historical largest rho and largest C cases. Four a=0,1,2,3 freshly valid in both intervals. First interval used standard b1 driver parameters x2=26 instead of reused referee x2=25; larger box is admissible and independently checked. The historical maximum bound envelope remains valid for these fresh cases. `fresh_000.json`, `fresh_011.json`, `subset.log` contain complete unrounded subcase outputs, `fresh_bound_check.log` gives conservative **upward** decimal bounds from exact binary floating-point fractions. The original recurrence retains historical arithmetic assumptions, including the small dropped-mass exp accuracy.

## Hardened target run
`t9_hardened.py` is a separately modified copy, not an unmodified original run. Changes:
- Exact rational subball midpoint/radius constructed as Arb rational strings; explicit checks contain each exact rational endpoint.
- All dropped-coefficient weighted exponentials and sums evaluated in Arb rather than libm, including Emax and exp(3*tau); use upward tau to dominate exact beta+kappa.
- Compute tau*k*j as Arb products, no rounded scalar multiplication; round damping rate toward larger majorant.
- Upward outside-box ratio and final constant, downward exponents for lattice tail estimates.
- Replace arbitrary row-ratio summation safety factor with explicit nonnegative binary64 accumulation bound depending on number of states.
The heuristic eigenvector calculation still uses ordinary floats/exponentials: allowed because final inequalities are verified independently. The original positive sparse matvec arithmetic and coordinate enclosure assumptions remain (IEEE binary64, no pathological underflow/overflow, proven ±1e−9 enclosure on finite state/transition range), not a whole Arb matrix computation. The hardened reproduction on interval 0 returned all four subcases valid and the same published global bounds. Exact output is in `hardened_000.json` and `hardened.log`.

`check_fresh.py` interprets the binary doubles exactly as fractions, adds the historical conservative rho+1e−7 and C×1.000001 padding, then renders upward decimal ceilings; it asserts rho<.999820 and C<1.43e7. Fail-closed optimized check verified.

## Remaining work
A complete fresh result requires all 93 interval runs, preserving each full output and strict arithmetic scope, with the exact same 93 shared endpoint intervals. It is now technically feasible using the reconstructed minimal dependency set. No redirection to other model, no reuse of a historical candidate without the final check. Run `run_subset.py 0 1 ... 92` or hardened equivalent, constrained by memory and CPU. This tranche verifies the two extremal archived intervals (and one hardened extremal trial), not all 372 subcases. No claim of a completed 93-interval fresh certificate.

The statement concerns the position-diagonal fixed effective kick χ_m(η) on the exact η interval, not the complete native map or Heisenberg statistic. The float authors' sharper table is not certified by this work. Distinct threshold for 2mχ remains necessary; see preceding independent audit.
