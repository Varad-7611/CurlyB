"""Tokenizer for CurlyB source, retaining source locations for diagnostics."""

from dataclasses import dataclass
import re

from .errors import CurlyBSyntaxError


@dataclass(frozen=True)
class Token:
    kind: str
    value: str
    line: int
    start: int
    end: int


_NUMBER = re.compile(
    r"(?:0[xX][0-9a-fA-F]+|0[bB][01]+|0[oO][0-7]+|"
    r"(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?)"
)
_OPERATORS = (
    "**=", "//=", ">>=", "<<=", "+=", "-=", "*=", "/=", "%=", "@=", "&=",
    "|=", "^=", "==", "!=", "<=", ">=", "**", "//", ">>", "<<", "->",
    "+", "-", "*", "/", "%", "@", "&", "|", "^", "~", "=", "<", ">",
)
_PUNCTUATION = set("()[]{},:.;")


def tokenize(source: str) -> list[Token]:
    tokens: list[Token] = []
    i = 0
    line = 1
    length = len(source)

    while i < length:
        char = source[i]
        if char in " \t\f":
            i += 1
            continue
        if char == "\r":
            i += 1
            continue
        if char == "\n":
            tokens.append(Token("NEWLINE", char, line, i, i + 1))
            line += 1
            i += 1
            continue
        if char == "#":
            end = source.find("\n", i)
            i = length if end < 0 else end
            continue
        if char in "'\"":
            start = i
            quote = char
            triple = source.startswith(char * 3, i)
            delimiter = char * (3 if triple else 1)
            i += len(delimiter)
            while i < length:
                if source[i] == "\\":
                    if i + 1 < length and source[i + 1] == "\n":
                        line += 1
                    i += 2
                    continue
                if source.startswith(delimiter, i):
                    i += len(delimiter)
                    break
                if source[i] == "\n":
                    if not triple:
                        raise CurlyBSyntaxError(line, "Unterminated string literal")
                    line += 1
                i += 1
            else:
                raise CurlyBSyntaxError(line, "Unterminated string literal")
            tokens.append(Token("STRING", source[start:i], line, start, i))
            continue
        if char.isalpha() or char == "_":
            start = i
            i += 1
            while i < length and (source[i].isalnum() or source[i] == "_"):
                i += 1
            tokens.append(Token("IDENT", source[start:i], line, start, i))
            continue
        number = _NUMBER.match(source, i)
        if number:
            start = i
            i = number.end()
            tokens.append(Token("NUMBER", number.group(), line, start, i))
            continue
        if char in _PUNCTUATION:
            tokens.append(Token(char, char, line, i, i + 1))
            i += 1
            continue
        operator = next((op for op in _OPERATORS if source.startswith(op, i)), None)
        if operator is not None:
            tokens.append(Token("OP", operator, line, i, i + len(operator)))
            i += len(operator)
            continue
        raise CurlyBSyntaxError(line, f"Unexpected character {char!r}")

    tokens.append(Token("EOF", "", line, length, length))
    return tokens
