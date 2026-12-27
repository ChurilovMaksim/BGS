# Historical notation and modular proof receipt

The earlier TRACE1390–1396 audit had an escaped bar represented by the
control byte 0x08. It was restored to literal LaTeX in PR #548 without
changing the proof or verdict; exact CI is re-running on the changed
head. Raw audit SHA-256
b4e2f3236f9689c33e37e476dcf5d3a8eae3411cf0a99715d0f0cfec726159c2,
normalized
8ce97ce3dd6bc9ad5584422885577de05a9ca0f568d3522cb307887e9fd85d5e.
The analogous two escaped bars in TRACE1425–1431 were restored before
publication: raw SHA-256
e7c7107d39a8c1dc07bb92c3d2332a37673c22fbf1697b926f1dd3927fb51636,
normalized
9e12ec791234077130995d6cd6e9b41c2290288fcfeacd8cb9d2b977c1d77237.
The maintained-text C0/UTF-8 validation is run explicitly on this packet.

The TRACE1406 modular Bezout array source is tested by independent
literal polynomial derivation (critical_bezout.txt), with Lean
compilation pending. TRACE1165's finite character-selection constituent
passed the exact PR #545 formalization job; the full complex recovery
proof is still not a complete formalization.
