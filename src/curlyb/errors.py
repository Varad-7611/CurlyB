class CurlyBError(Exception):
    """Base class for CurlyB errors."""


class CurlyBSyntaxError(CurlyBError):
    def __init__(self, line: int, message: str):
        self.line = line
        self.message = message
        super().__init__(f"CurlyB SyntaxError:\nLine {line}: {message}")


class CurlyBRuntimeError(CurlyBError):
    def __init__(self, line: int, message: str):
        self.line = line
        self.message = message
        super().__init__(f"CurlyB RuntimeError:\nLine {line}: {message}")
