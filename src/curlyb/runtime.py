"""Execution support for translated CurlyB programs."""

from __future__ import annotations

from pathlib import Path
import traceback
from types import FrameType, TracebackType
from typing import Any

from .errors import CurlyBRuntimeError
from .validator import validate


def run(source: str, filename: str = "<curlyb>") -> dict[str, Any]:
    translation = validate(source)
    namespace: dict[str, Any] = {
        "__name__": "__main__",
        "__file__": filename,
        "__curlyb_typecheck": _typecheck,
    }
    code = compile(translation.code, filename, "exec")
    try:
        exec(code, namespace)
    except Exception as error:
        generated_line = _generated_line(error.__traceback__, filename)
        if generated_line is None:
            raise CurlyBRuntimeError(1, f"{type(error).__name__}: {error}") from error
        source_line = (
            translation.line_map[generated_line - 1]
            if generated_line <= len(translation.line_map)
            else generated_line
        )
        raise CurlyBRuntimeError(
            source_line, f"{type(error).__name__}: {error}"
        ) from error
    return namespace


def run_file(path: str | Path) -> dict[str, Any]:
    source_path = Path(path)
    source = source_path.read_text(encoding="utf-8")
    return run(source, str(source_path.resolve()))


def _typecheck(value: Any, declared_type: str, line: int) -> Any:
    expected = {"int": int, "float": (int, float), "str": str, "bool": bool}[declared_type]
    is_boolean_number = declared_type in {"int", "float"} and isinstance(value, bool)
    if not isinstance(value, expected) or is_boolean_number:
        raise TypeError(
            f"Expected {declared_type}, got {type(value).__name__}"
        )
    if declared_type == "float":
        return float(value)
    return value


def _generated_line(trace: TracebackType | None, filename: str) -> int | None:
    frames: list[FrameType] = []
    while trace is not None:
        frames.append(trace.tb_frame)
        trace = trace.tb_next
    for frame in reversed(frames):
        if frame.f_code.co_filename == filename:
            return frame.f_lineno
    return None
