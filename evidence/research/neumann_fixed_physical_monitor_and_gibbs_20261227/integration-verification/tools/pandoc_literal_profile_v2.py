#!/usr/bin/env python3
"""Pinned native-proof Markdown-to-LaTeX profile, independently reconstructed.

This is a new profile, not the historical wrapper. The only supported producer
invocations are a version check and the exact fixed-map proof-renderer call.
Refuse to silently pick a system Pandoc or process an unreviewed option.
"""
import hashlib
import os
import sys
from pathlib import Path


PANDOC_SHA256 = '10a980df73e7fea52904375d4de731c4ed61fd1c45fa0900facd2a5972ff0ee1'
PANDOC = Path(os.environ.get('BGS_PANDOC_BIN', Path(__file__).resolve().parents[1] / 'pandoc-3.12.1' / 'bin' / 'pandoc')).resolve()
ARGS = ['-f', 'markdown+tex_math_single_backslash', '-t', 'latex', '--wrap=none']
LITERAL_READER = 'markdown+tex_math_single_backslash-superscript-subscript-footnotes-inline_notes'


def main():
    if sys.argv[1:] == ['--version']:
        args = ['--version']
    elif sys.argv[1:] == ARGS:
        args = ['-f', LITERAL_READER, '-t', 'latex', '--wrap=none']
    else:
        raise SystemExit('Refusing unreviewed Pandoc arguments')
    with PANDOC.open('rb') as exe:
        digest = hashlib.file_digest(exe, 'sha256').hexdigest()
    if digest != PANDOC_SHA256:
        raise SystemExit('Pinned Pandoc 3.12.1 executable digest mismatch')
    os.execv(PANDOC, [str(PANDOC), *args])


if __name__ == '__main__':
    main()
