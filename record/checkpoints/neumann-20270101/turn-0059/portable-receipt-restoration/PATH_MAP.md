# Additive raw checkpoint portability correction (original bytes retained)

Root QC found three nested peer manifest paths were flattened to SHA256SUMS at the local copied top-level and a few gate-history/initial artifacts were referenced but not yet copied in the raw branches. This supplemental directory preserves the original exact full manifests with named paths and their underlying history bytes. All seven exact original peer main manifests independently pass when run at their parent directories, and their nested history manifest passes in its documented relative-root convention. No original checkpoint amended, no proof or test data edited. For integration use these full portable copies:

- turn-0029/closedprofile-peer => closed-profile-review
- turn-0029/hierarchy-peer => hierarchy-review
- turn-0040/optical-peer => optical-review
- turn-2316/compression-final-peer => compression-review (full receipts formerly split across later checkpoints)
- turn-0023/budget-peer => budget-review (original wrong convention and initial quadrature history included)
- turn-0008/center-peer => center-review (nested history manifest relative to parent)
- turn-0003/diffusion-peer => diffusion-review (nested history manifest relative to parent)
- turn-0050/chapter4/gate-history => chapter4/gate-history (renderer-only initial failures, source unchanged)
- turn-0040/dark-author and turn-0044/dark-author-directed => dark-combined (both exact author manifests pass in same dir; original inward display preserved separately and directed v2 binding)

This is raw evidence custody correction, not an admission or scientific retraction. All original immutable checkpoint manifests and Git blobs remain available. No weakened checks or hidden overwritten history.
