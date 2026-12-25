"""CurlyB structural and translated-Python syntax validation."""

import ast

from .errors import CurlyBSyntaxError
from .translator import Translation, translate_with_map


def validate(source: str) -> Translation:
    translation = translate_with_map(source)
    try:
        ast.parse(translation.code)
    except SyntaxError as error:
        generated_line = error.lineno or 1
        if generated_line <= len(translation.line_map):
            source_line = translation.line_map[generated_line - 1]
        else:
            source_line = generated_line
        message = error.msg or "Invalid expression"
        raise CurlyBSyntaxError(source_line, f"Invalid expression or statement: {message}") from error
    return translation
