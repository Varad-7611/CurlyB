"""Recursive-descent parser for statements and brace-delimited blocks."""

from dataclasses import dataclass
import re

from .errors import CurlyBSyntaxError
from .lexer import Token, tokenize


@dataclass
class Statement:
    kind: str
    text: str
    line: int
    children: list["Statement"]


@dataclass
class Program:
    statements: list[Statement]


_BLOCK_WORDS = {"if", "elif", "else", "for", "while"}


class Parser:
    def __init__(self, source: str):
        self.source = source
        self.tokens = tokenize(source)
        self.position = 0
        self.line_offsets = [0]
        self.line_offsets.extend(
            index + 1 for index, char in enumerate(source) if char == "\n"
        )

    def parse(self) -> Program:
        statements = self._parse_statements(in_block=False)
        return Program(statements)

    def _parse_statements(self, in_block: bool) -> list[Statement]:
        statements: list[Statement] = []
        while True:
            self._skip_newlines()
            token = self._current()
            if token.kind == "EOF":
                if in_block:
                    raise CurlyBSyntaxError(token.line, "Missing closing brace (})")
                return statements
            if token.kind == "}":
                if not in_block:
                    raise CurlyBSyntaxError(token.line, "Unexpected closing brace (})")
                self.position += 1
                return statements
            statements.append(self._parse_statement())

    def _parse_statement(self) -> Statement:
        first = self._current()
        collected: list[Token] = []
        while True:
            token = self._current()
            if token.kind == "{":
                if not self._is_block_header(collected):
                    raise CurlyBSyntaxError(token.line, "Unexpected opening brace ({)")
                self.position += 1
                header = self._source_text(collected).strip()
                children = self._parse_statements(in_block=True)
                return Statement("block", header, first.line, children)
            if token.kind == ";":
                if not collected:
                    raise CurlyBSyntaxError(token.line, "Empty statement")
                self.position += 1
                return Statement("simple", self._source_text(collected).strip(), first.line, [])
            if token.kind in ("NEWLINE", "EOF", "}"):
                if not collected:
                    raise CurlyBSyntaxError(token.line, "Expected a statement")
                text = self._source_text(collected).strip()
                if self._is_curlyb_import(text):
                    if token.kind == "NEWLINE":
                        self.position += 1
                    return Statement("simple", text, first.line, [])
                if self._starts_block_header(collected):
                    raise CurlyBSyntaxError(first.line, "Missing opening brace ({) for block")
                raise CurlyBSyntaxError(first.line, "Missing semicolon (;)")
            if token.kind == "}":
                raise CurlyBSyntaxError(first.line, "Missing semicolon (;)")
            if token.kind == "{":
                continue
            if token.kind == "NEWLINE":
                if collected and self._starts_block_header(collected):
                    raise CurlyBSyntaxError(first.line, "Missing opening brace ({) for block")
                raise CurlyBSyntaxError(first.line, "Missing semicolon (;)")
            collected.append(token)
            self.position += 1

    def _is_block_header(self, tokens: list[Token]) -> bool:
        return self._starts_block_header(tokens)

    @staticmethod
    def _starts_block_header(tokens: list[Token]) -> bool:
        if not tokens or tokens[0].kind != "IDENT":
            return False
        return tokens[0].value in _BLOCK_WORDS

    @staticmethod
    def _is_curlyb_import(text: str) -> bool:
        return re.fullmatch(r"import\s+curlyb", text) is not None

    def _source_text(self, tokens: list[Token]) -> str:
        if not tokens:
            return ""
        return self.source[tokens[0].start:tokens[-1].end]

    def _current(self) -> Token:
        return self.tokens[self.position]

    def _skip_newlines(self) -> None:
        while self._current().kind == "NEWLINE":
            self.position += 1


def parse(source: str) -> Program:
    return Parser(source).parse()
