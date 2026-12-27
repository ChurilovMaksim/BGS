#!/usr/bin/env python3
"""Correct a single empty, generated README entry without touching its claim or proof."""
import argparse
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);a=p.parse_args();f=a.repo/'evidence/research/neumann_fixed_physical_monitor_and_gibbs_20261227/README.md';s=f.read_text();old='- TRACE-1817: \n';new='- TRACE-1817: Eight archived review files cover the packet filter and its two companions. Three finite verification scripts and two narrow Lean modules test constituent identities only; see the linked claim and replay commands below.\n';
if s.count(new)==1 and old not in s:raise SystemExit(0)
if s.count(old)!=1 or new in s:raise SystemExit('Refuse to change a different evidence entry')
f.write_text(s.replace(old,new))
