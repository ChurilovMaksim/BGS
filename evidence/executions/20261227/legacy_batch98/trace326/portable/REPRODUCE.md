# Full true-functional TRACE326/327/335 with regenerated coordinate witnesses

From this package dir (copy intact):

    bash reproduce.sh /absolute/path/to/BGS /outside/repo/scratch326 full

Check source paths and prepare only with final argument prepare; targeted computes 100 priority rows plus complete supporting certificates (not full 3660). No repo writes. Python3.12.16, python-flint0.8.0, NumPy2.3.5, SciPy1.17.0, mpmath1.3.0; install pinned packages into scratch or set SKIP_PIP=1 only with verified dependencies. Source copy paths:
- computations/verification/lineN6/{code/cert_core.py,logs/n_cert.json}
- computations/verification/lineN8/logs/n8_cert_fam.json
- computations/verification/lineN12/code/{a_ops.py,f_adapted.py}
- computations/verification/lineN13/logs/b_arb.json
- computations/verification/lineN14/code/digits.py
- computations/verification/lineN15/{code/rig.py,logs/c3_mid.jsonl,logs/nh_table_rig_2048.json}
- evidence/executions/20261101/lineNgas/N21/logs/convC_replay_p*.jsonl and convC_ext_16_60_p*.jsonl (identity and diagnostics only, not final fresh box bounds); source conv_c.py and tail_DT.py copied in this bundle with guard/path surgery and corrected actual-pole denominator.
- computations/verification/lineF/logs/certV_eta2_a4_tight.json (standing certified simple pole disk).

Wrapper prepares local paths and regenerates coordinate npz files (~245MB). Fresh complete calculations: exact input bridge, centered contour and projection residual checks, V1–3, full NH table, small-t partition, all D^T tail and boxes, exact digit redecision and Arb assembly. Full source boxes 3660 jobs, 7320 windows; 3 workers default (BGS_WORKERS=1..3, one BLAS thread each), ~28min prior full box runtime; additional ~15–25min supporting certifications. Keep adequate RAM (full box workers ~305MiB per process, other tests moderate). Full journal is resumable, source coordinate arrays must be retained unchanged for resume. Do not transplant journal across environments/coordinates. Every file generated in scratch; original historical values may differ by last bits. The mathematical target's independence of auxiliary coordinates is proved in complete_audit.md.

Fresh complete values: low 2.210165337621454e−6, mid 2.712655264740343e−6, tail plus remainder, total <5.031246479136e−6. Hashes for fresh arrays/journal/results recorded by wrapper. Original CA-fp chain assumptions and inherited exact N8/Line F/N6 bounds remain; no all-Arb chain, new Lean or native fixed-pin BGS theorem. Prior local constituent commands completed; wrapper prepare mode/syntax smoke-tested but wrapper itself not rerun from scratch. Exact reuse of old archive coordinates not claimed; TRACE307's different stored core target remains partial.

Full reports, recorded bounds and proof details in ../complete_audit.md, fresh per-row logs and SHA manifest in parent directory of this bundle. 
