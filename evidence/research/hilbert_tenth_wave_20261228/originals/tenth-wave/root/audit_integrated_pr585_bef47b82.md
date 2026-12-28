# Independent integration audit — exact PR #585

**Verdict: PASS of integration/provenance and scope.** This is separate from the independent mathematical reviews of the archived proof sources and separate from the required remote CI/branch-protection and exact-head merge gate. No repository changes were made.

## Exact tree and registry

Confirmed via the connected repository fetch-commit tool that remote commit bef47b8214c53786344159862ee524954ae05139 exists with the TRACE1912–1917 integration message. The exact commit object is also present in the independent local checkout. Direct git show gives remote tree 66ee173f7daba309aaab9dd2c0a03a9eae06d13e and sole parent 86eac48af1b50da2521cafbec01b4b485513dd0d (#584). The clean local checked-out head f5b5500ad8effac2a174936c875a2aef4b721878 has exactly the same tree; git diff --exit-code between the two commits returned 0. No reliance on a draft branch name to identify the reviewed content.

Read the registry JSON directly from both git objects. Prior 1826 unique claim rows: **1826/1826 equal as complete JSON objects**, and exactly six added IDs BGS-TRACE-1912 through BGS-TRACE-1917 for total 1832. Both BGS-BGS-001 and BGS-TRACE-005 remain open. The registry SHA256 at the reviewed tree is 2f6f4c1268ddd3b5e1e49975bd0db9ff8e8632d15098e78cb6351a5c26f8d1ca, exactly matching the manuscript coverage inventory. New claim state, registered boundary, declared chapter/prose locator, evidence and finite/Lean method fields agree between registry, coverage and verification inventory; all referenced evidence, formalization and verifier files exist.

The six added boundaries accurately retain: relative marked calendar gaps, not full unmarked pin (1912); distinct nearby growing calendar conditional and winding information, not equal clocks or pinned trace (1913); unbiased two-state variance, no mean/limit (1914); real q power energy-phase harmonics and complex decoder, no original coefficient ell¹/pin result (1915); rank-free low-determinant centralizer/coarse-coset selection with distinct-root conditions, not every offset (1916); classical total-hop gap and quantum near-survivor low-Weyl delocalization in both charts, not high-high complement gap or unmarked pair (1917). No scope overpromotion found. The unregistered follow-on drafts in the evidence archive are explicitly archive-only and not assigned additional claims.

## Exact originals and canonical presentation

In evidence/research/hilbert_ninth_wave_20261228, checked every MANIFEST.json path against the complete recursive originals/ file set. **41 listed, 41 files, no omissions or extras**. All byte counts and SHA256 hashes agree, and all 41 archived payloads are byte-identical to their separate live shared research-source copies. Thus the independently reviewed originals and their receipts have not been overwritten by manuscript cleanup.

Independent direct unified diffs of each canonical proof to its unique same-named archived source reveal only a registry header and the three documented formatting changes:
- TRACE1912 archive 9271d27fc95da044a22672f71366a62a4f21d7c33afd0dfa067e94d8a1972a35 → canonical 530183693c63522d5c6317c82e8b7b8964c36128171732619c3995617e719772: header only.
- TRACE1913 archive 028b8e760fc494d1416687cbf1d6ca0f0e24d9832fa84ba08aee29c6b0c34e01 → canonical 345a888526375c2c3059f11d25bc75a1ee876e2f50722070237a39bb5802416c: header plus line alignment of exact inequality chain (11); all mathematical operands/relations unchanged.
- TRACE1914 archive 8463b4cbd20a62566d5ca81b452acd8f51d2f6a1595da5acbcd88fbc906deac8 → canonical 183d190fe58b8dfa7d589e3db086902bacfe8d56939ae1bd4c8a55a44aef2c17: header only.
- TRACE1915 archive f6c41d7cfa4dae7e0d655cd3e37ec6aa561b86963df2f72bf8de833f9068bc0c → canonical cf99f90a189f6e806f5a3532515e5e3e294cf123da4a80e8d29c05f56b7fc66c: header plus inline math delimiters around s_0, O(epsilon_N), ell² and the second O(epsilon_N) occurrence; no changed bound.
- TRACE1916 archive c7b670d1059c57fbf77f0b3f80337a84cbdf631151d5cac2b6867f50b15e332d → canonical f50cb175a03e9350a4b824a54b217601e4c890fbcd08d9f536042845603d3fec: header only.
- TRACE1917 archive 49b668f5dd8dd7cedcf116c6bb1f8b2251c89cce89bfbe054965f28737dd9f70 → canonical 677303aabeaf9f2952bb0d952cabb2f125fbf22ae36c13659c8bdb37121b72f3: header plus aligned two-line display (8) of the same kernel domination, indicators and r(d) definition.

Every corresponding canonical SHA256 occurs in the full proof-source SHA comment in manuscript/unified_sections/fixed_map_frontier.tex associated to its section, and all six new proof headings have full text and registry title in the maintained chapter. Those comments attest canonical rendered source, not a purported byte identity with the original archive after formatting changes.

## Execution discovery and integrated preflight

Checked all 27 integrated_preflight/MANIFEST.json records by independently recomputing the canonical script/Lean file SHA and the corresponding archived stdout SHA; every expected outcome true, normal Python and Lean exit 0, optimized -O/-OO Python guards nonzero as required, skipped list empty. Scope remains finite constituent checks: no complete Lean formalization of the analytic proofs is inferred.

Confirmed six new Lean modules imported in formalization/Bgs.lean. Independently executed the exact repository's computations/maintenance/tests/test_hilbert_workspace_coverage.py with bytecode writing disabled; PASS (all 76 registry verifier paths in TRACE1864–1917 discovered as root Python checks). The updated standalone allowlist recognizes the otherwise undiscovered growing-calendar verifier. All six claim verifiers/formalizations are present and recognized.

## Strict PDF concordance

Read /tmp/bgs-pdf-585-final/build_manifest.json: status PASS, 126 source hashes, sources_unchanged true, zero forbidden warnings, 3320 pages, three PDF engine passes. Independently recomputed SHA256 for **all 126/126 listed TeX build inputs** under the exact local tree; every hash matches. The full root manuscript SHA256 is 0ddb6b5f092ae7a4b895848457940a2d0d3baf283ed625caf0fde81430a3545c; the maintained frontier chapter SHA256 is bbf55369d9ef683f582c65a327f78e992913efa91d667f7f7c29dd113706ce04. The build's actual BGS_unified.pdf SHA256 is 74cbe382255d85db6960f77918e31eff85f91cfb0c3c79ab052a5c805f3b2f77 and BGS_unified.log SHA256 71c3cd69d094c2e3d672650dc66b01d7c8041d6090740b94a22d685beb683102; both computed directly from artifacts. No claim of independent visual inspection of all 3320 pages is made (strict compiler and input concordance only).

The exact reviewed source scope is preserved. This receipt authorizes no merge or branch protection bypass; the independent scientific reviews and mandatory exact-head remote checks must be verified by the root before integration.
