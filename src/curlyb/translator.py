"""Translation from the parsed CurlyB statement tree to Python source."""

from __future__ import annotations

from dataclasses import dataclass
import re

from .errors import CurlyBSyntaxError
from .parser import Program, Statement, parse


_TYPES = {"int": "int", "float": "float", "str": "str", "bool": "bool"}
_DECLARATION = re.compile(
    r"^(?P<type>[A-Za-z_]\w*)\s+(?P<name>[A-Za-z_]\w*)\s*=\s*(?P<value>.+)$",
    re.DOTALL,
)


@dataclass
class Translation:
    code: str
    line_map: list[int]


def translate(source: str) -> str:
    return translate_with_map(source).code


def translate_with_map(source: str) -> Translation:
    program = parse(source)
    output: list[str] = []
    line_map: list[int] = []
    _emit_statements(program.statements, 0, output, line_map)
    return Translation("\n".join(output) + ("\n" if output else ""), line_map)


def _emit_statements(
    statements: list[Statement],
    depth: int,
    output: list[str],
    line_map: list[int],
) -> None:
    for statement in statements:
        if statement.kind == "block":
            output.append("    " * depth + _translate_header(statement))
            line_map.append(statement.line)
            _emit_statements(statement.children, depth + 1, output, line_map)
        else:
            translated = _translate_simple(statement.text, statement.line)
            if translated is not None:
                output.append("    " * depth + translated)
                line_map.append(statement.line)


def _translate_header(statement: Statement) -> str:
    header = statement.text
    match = re.match(r"^(else\s+if|elif|if|else|for|while)\b(.*)$", header, re.DOTALL)
    if match is None:
        raise CurlyBSyntaxError(statement.line, "Invalid block syntax")
    keyword, remainder = match.groups()
    keyword = "elif" if keyword == "else if" else keyword
    remainder = remainder.strip()
    if keyword == "else":
        if remainder:
            raise CurlyBSyntaxError(statement.line, "Invalid else block syntax")
        return "else:"
    if not remainder.startswith("(") or not remainder.endswith(")"):
        raise CurlyBSyntaxError(
            statement.line, f"{keyword} block condition must be enclosed in parentheses"
        )
    expression = remainder[1:-1].strip()
    if not expression:
        raise CurlyBSyntaxError(statement.line, "Block condition cannot be empty")
    return f"{keyword} {expression}:"


def _translate_simple(text: str, line: int) -> str | None:
    if re.fullmatch(r"import\s+curlyb", text):
        return None
    declaration = _DECLARATION.match(text)
    if declaration:
        declared_type = declaration.group("type")
        name = declaration.group("name")
        value = declaration.group("value")
        if declared_type not in _TYPES:
            raise CurlyBSyntaxError(line, f"Invalid variable type {declared_type!r}")
        return (
            f"{name} = __curlyb_typecheck({value}, "
            f"{_TYPES[declared_type]!r}, {line})"
        )
    if re.match(r"^(int|float|str|bool)\b", text):
        raise CurlyBSyntaxError(line, "Invalid variable declaration")
    return text
