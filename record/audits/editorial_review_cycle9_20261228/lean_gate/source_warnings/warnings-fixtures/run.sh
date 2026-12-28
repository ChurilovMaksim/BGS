#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version; lake --version
for c in good bad suppressed; do (
 cd "$c"; test ! -d .lake/build
 set +e; lake --wfail --no-ansi build >build.log 2>&1; rc=$?; set -e
 cat build.log
 printf '%s rc=%s\n' "$c" "$rc"
 case "$c" in good|suppressed) test "$rc" = 0;; bad) test "$rc" != 0;; esac
); done
