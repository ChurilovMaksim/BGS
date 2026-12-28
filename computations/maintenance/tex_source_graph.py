"""One restricted literal TeX input graph for maintained manuscript tools.

This is not a general TeX macro expander. Dynamic/unbraced input commands
are rejected rather than silently omitted. Supported literal/comment forms
are shared by builder, source/citation audit, appendix and structure checks.
"""
from pathlib import Path
import re

EVEN_PREFIX = r'(?<!\\)(?:\\\\)*\\'
INPUT = re.compile(EVEN_PREFIX + r'(?:input|include)(?![A-Za-z@])')
LITERAL_BEGIN = re.compile(EVEN_PREFIX + r'begin\s*\{(verbatim\*?|Verbatim|lstlisting|minted)\}')
INLINE_VERB = re.compile(EVEN_PREFIX + r'verb\*?(?![A-Za-z@])([^\s])')
COMMENT = re.compile(r'(?<!\\)(?:\\\\)*%[^\n]*')


def active_tex(text: str) -> str:
    """Strip actual comments and supported literal blocks; keep following text."""
    lines=[];environment=None
    for line in text.splitlines():
        pieces=[];rest=line
        while rest:
            if environment is not None:
                close=re.search(EVEN_PREFIX+r'end\s*\{'+re.escape(environment)+r'\}',rest)
                if close is None:
                    rest=''
                    break
                environment=None;rest=rest[close.end():]
                continue
            comment=COMMENT.search(rest)
            begin=LITERAL_BEGIN.search(rest)
            verb=INLINE_VERB.search(rest)
            choices=[(m.start(),kind,m) for kind,m in [('comment',comment),('env',begin),('verb',verb)] if m is not None]
            if not choices:
                pieces.append(rest);break
            _,kind,m=min(choices,key=lambda x:x[0])
            pieces.append(rest[:m.start()])
            if kind=='comment':
                break
            if kind=='env':
                environment=m.group(1);rest=rest[m.end():]
                continue
            end=rest.find(m.group(1),m.end())
            if end<0:
                raise ValueError('Unterminated inline TeX verbatim')
            rest=rest[end+1:]
        lines.append(''.join(pieces))
    if environment is not None:
        raise ValueError('Unterminated TeX literal environment: '+environment)
    return '\n'.join(lines)


def literal_input_names(text: str, source: Path | str, *, cleaned: bool = False) -> list[str]:
    code=text if cleaned else active_tex(text)
    names=[]
    for match in INPUT.finditer(code):
        arg=re.match(r'\s*\{([^{}]+)\}',code[match.end():])
        if arg is None:
            raise ValueError(f'Unsupported nonliteral TeX input/include: {source}')
        rel=arg[1].strip()
        if (re.fullmatch(r'[A-Za-z0-9_./-]+',rel) is None
                or any(part in ('','.','..') for part in rel.split('/'))):
            raise ValueError(f'Unsupported or unsafe TeX input/include path: {rel!r}')
        names.append(rel)
    return names


def child_path(base: Path, rel: str) -> Path:
    p=base/rel
    if not p.suffix:
        p=p.with_suffix('.tex')
    if p.resolve()!=p or not p.is_relative_to(base):
        raise ValueError(f'Unsafe or nonlocal TeX input: {p}')
    return p


def reachable_tex_paths(root: Path) -> list[Path]:
    """Exact depth-first literal input order; reject duplicate/cyclic/missing."""
    base=root.resolve()/'manuscript'
    found=[];stack=[]
    def visit(path: Path):
        if path in stack:
            raise ValueError('Cyclic TeX include: '+' -> '.join(str(x.relative_to(base)) for x in [*stack,path]))
        if path in found:
            raise ValueError('TeX source included twice: '+str(path.relative_to(base)))
        if path.resolve()!=path or not path.is_relative_to(base) or not path.is_file():
            raise ValueError('Missing or unsafe TeX input: '+str(path))
        found.append(path);stack.append(path)
        for rel in literal_input_names(path.read_text(encoding='utf-8'),path):
            visit(child_path(base,rel))
        stack.pop()
    visit(base/'BGS_unified.tex')
    return found
