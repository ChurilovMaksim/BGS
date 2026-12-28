"""Static project-module graph for the conventional Lean source header.

This is not a Lean parser or an elaboration oracle. It handles the repository's
literal module/import forms, line comments, nested block comments, and conventional string/character literals.
All three structural consumers use the same graph and comment masking.
"""
from __future__ import annotations

import re
from pathlib import Path


class LeanSourceError(ValueError):
    pass


LOCAL_MODULE = re.compile(r"Bgs(?:\.[A-Za-z0-9_]+)*\Z")
MODULE_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*\Z")
IMPORT = re.compile(r"^(public\s+)?(meta\s+)?import(?:\s+|$)(.*)$")
RAW_STRING = re.compile(r'r(#*)"')
CHAR_LITERAL = re.compile(r"'(?:\\(?:x[0-9A-Fa-f]{2}|u[0-9A-Fa-f]{4}|[^\n])|[^'\\\n])'")
ADMISSION = re.compile(r"(?<![\w'])\b(?:sorry|admit|sorryAx|axiom)\b(?![\w'])")


def active_lean_text(text: str) -> str:
    """Mask comments and conventional literals, preserving token boundaries."""
    result = []
    depth = 0
    i = 0
    while i < len(text):
        if text.startswith("/-", i):
            depth += 1
            result.append(" ")
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            result.append(" ")
            i += 2
        elif depth:
            if text[i] == "\n":
                result.append("\n")
            i += 1
        elif text.startswith("--", i):
            j = text.find("\n", i)
            i = len(text) if j < 0 else j
        elif (text[i] == "r"
                and (i == 0 or not (text[i - 1].isalnum() or text[i - 1] in "_'"))
                and (raw := RAW_STRING.match(text, i))):
            terminator = '"' + raw[1]
            end = text.find(terminator, raw.end())
            if end < 0:
                raise LeanSourceError("unterminated raw Lean string")
            end += len(terminator)
            result.append(" " + "\n" * text.count("\n", i, end))
            i = end
        elif (text[i] == "'"
                and (i == 0 or not (text[i - 1].isalnum() or text[i - 1] in "_'"))
                and (char := CHAR_LITERAL.match(text, i))):
            result.append(" ")
            i = char.end()
        elif text[i] == '"':
            result.append(" ")
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                elif text[i] == '"':
                    i += 1
                    break
                else:
                    if text[i] == "\n":
                        result.append("\n")
                    i += 1
            else:
                raise LeanSourceError("unterminated ordinary Lean string")
        else:
            result.append(text[i])
            i += 1
    if depth:
        raise LeanSourceError("unterminated Lean block comment")
    return "".join(result)


def local_imports(text: str) -> set[str]:
    """Read only the initial literal header; ignore imports quoted in the body."""
    imports = set()
    module_mode = False
    for raw in active_lean_text(text).splitlines():
        line = raw.strip()
        if not line or line == "prelude":
            continue
        if line == "module":
            module_mode = True
            continue
        match = IMPORT.fullmatch(line)
        if not match:
            break
        public, meta, body = match.groups()
        names = body.split()
        all_modifier = bool(names and names[0] == "all")
        if all_modifier:
            names = names[1:]
        if ((public or meta or all_modifier) and not module_mode
                or public and all_modifier
                or len(names) != 1
                or not MODULE_NAME.fullmatch(names[0])):
            raise LeanSourceError(f"unsupported literal Lean import: {line!r}")
        name = names[0]
        if name == "Bgs" or name.startswith("Bgs."):
            if not LOCAL_MODULE.fullmatch(name):
                raise LeanSourceError(f"unsupported local Lean module name: {name!r}")
            imports.add(name)
    return imports


def active_lean_paths(root: Path) -> set[Path]:
    base = root.resolve() / "formalization"
    if base.resolve() != base or not base.is_dir():
        raise LeanSourceError("missing or symlinked formalization source directory")
    seen: set[str] = set()
    stack: set[str] = set()
    paths: set[Path] = set()

    def visit(module: str) -> None:
        if module in stack:
            raise LeanSourceError(f"cyclic active Lean import: {module}")
        if module in seen:
            return
        source = base.joinpath(*module.split(".")).with_suffix(".lean")
        resolved = source.resolve()
        if (resolved != source or not resolved.is_relative_to(base)
                or not resolved.is_file()):
            raise LeanSourceError(f"missing or out-of-tree active Lean import: {module}")
        stack.add(module)
        paths.add(resolved)
        for dependency in sorted(local_imports(source.read_text(encoding="utf-8"))):
            visit(dependency)
        stack.remove(module)
        seen.add(module)

    visit("Bgs")
    return paths


def require_all_project_modules(root: Path, active: set[Path]) -> None:
    base = (root / "formalization").resolve()
    expected = set((base / "Bgs").rglob("*.lean")) | {base / "Bgs.lean"}
    missing = sorted(expected - active)
    if missing:
        names = ", ".join(p.relative_to(base).as_posix() for p in missing)
        raise LeanSourceError(f"Bgs.lean does not reach active module(s): {names}")


def reject_explicit_admissions(active: set[Path]) -> None:
    """Fail on explicit lexical admissions or new axioms in active sources.

    This is a conservative source check, not an exhaustive compiled axiom
    policy. Native-decide trust remains reported separately.
    """
    for p in sorted(active):
        masked = active_lean_text(p.read_text(encoding="utf-8"))
        match = ADMISSION.search(masked)
        if match:
            lineno = 1 + masked.count("\n", 0, match.start())
            raise LeanSourceError(
                f"explicit Lean admission/custom axiom: {p.name}:{lineno}: {match[0]}")
