# Public historical TRACE307 archive metadata search
Read-only, no large binary downloads. GitHub connector snapshot 27 Dec 2026.

## GitHub
- GET https://api.github.com/repos/ChurilovMaksim/BGS/releases?per_page=100&page=1 yielded four releases:
  - research-2026.11.3 ID 495566679, no attached assets.
  - research-2026.11.2 ID 435277572, no attached assets.
  - research-2026.11.1 ID 432740978, no attached assets.
  - research-2026.10.1 ID 423911388, attached BGS_unified_fresh_build.pdf 2,511,192 bytes SHA256 912a003895c3bc92d230b103f2a5e5163072298f1f8fc5bc0ba54f1ea6ca1928, no old NPZ. This predates Line N integration.
- Three November release tags each have explicit excluded manifest:
  https://github.com/ChurilovMaksim/BGS/blob/research-2026.11.1/evidence/executions/20261101/lineNgas/excluded.json
  https://github.com/ChurilovMaksim/BGS/blob/research-2026.11.2/evidence/executions/20261101/lineNgas/excluded.json
  https://github.com/ChurilovMaksim/BGS/blob/research-2026.11.3/evidence/executions/20261101/lineNgas/excluded.json
  All three list old adapted_norm_t0.0_k0.45.npz 15,699,622 bytes SHA256 a4b36f30c1e75ffce8435c15190f2eebbe5faca49371b5af71e46987e3c10fe3 as deliberately excluded, and old a_ops.npz 239,147,580 bytes SHA256 c7f741182b9b92da8d887be32dacc32fabadc12021e1579ed2d2e5c72b962550.
- Each tag's N12/logs directory GET https://api.github.com/repos/ChurilovMaksim/BGS/contents/computations/verification/lineN12/logs?ref=research-2026.11.3 (substitute .1/.2) contains only same 31 small JSON/out receipts; no NPZ. Standard tag source archives cannot recover deliberately untracked file.
- GitHub release metadata/manifest excerpts and exact directory listings saved in github-metadata.json.

## DataCite and Zenodo
- https://api.datacite.org/dois/10.5281/zenodo.23919483 and https://api.datacite.org/dois/10.5281/zenodo.25587325 returned HTTP200. Concept title BGS: arithmetic quantum chaos and spectral universality; latest research-2026.11.3, related GitHub tag source. Concept lists HasVersion 23919484, 23981928, 25587325. Both readable DOI metadata responses have contentUrl=null, sizes=[], formats=[]; no individual file or archive central-directory listing.
- DataCite older version DOI metadata attempts 23919484/23981928 timed out twice; no claim of their absence.
- Direct Zenodo records API https://zenodo.org/api/records/25587325 and /23919484 returned HTTP403; /23919483 and /23981928 timed out. Ordinary public web tool additionally reported inaccessible Zenodo record and DOI URLs. Hence **Zenodo archive file listing not verified**; cannot claim file absent in an archive that is inaccessible. Available metadata points to tagged GitHub repository, whose source intentionally excludes old file. No positive recovery lead and no evidence of separately uploaded old vector asset.
- No huge file/form submission, no external/private search, no repository edits. Public metadata source URLs and exact exclusion manifest locators are provided; no positive recovery lead.

