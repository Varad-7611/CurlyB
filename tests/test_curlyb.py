import contextlib
import io
import unittest

from curlyb.errors import CurlyBRuntimeError, CurlyBSyntaxError
from curlyb.runtime import run
from curlyb.translator import translate
from curlyb.validator import validate


class CurlyBTests(unittest.TestCase):
    def test_typed_and_dynamic_variables(self):
        namespace = run("int count = 3;\nname = 'curly';\n")
        self.assertEqual(namespace["count"], 3)
        self.assertEqual(namespace["name"], "curly")

    def test_invalid_variable_type(self):
        with self.assertRaisesRegex(CurlyBSyntaxError, "Invalid variable type"):
            validate("integer count = 3;\n")

    def test_type_mismatch_is_a_runtime_error(self):
        with self.assertRaisesRegex(CurlyBRuntimeError, "Expected int, got str"):
            run('int count = "three";\n')
        with self.assertRaisesRegex(CurlyBRuntimeError, "Expected float, got bool"):
            run("float count = True;\n")

    def test_missing_semicolon_reports_line(self):
        with self.assertRaises(CurlyBSyntaxError) as error:
            validate("int value = 4\n")
        self.assertEqual(str(error.exception), "CurlyB SyntaxError:\nLine 1: Missing semicolon (;)")

    def test_missing_and_unexpected_braces(self):
        with self.assertRaisesRegex(CurlyBSyntaxError, "Missing closing brace"):
            validate("if (True) {\n    print('ok');\n")
        with self.assertRaisesRegex(CurlyBSyntaxError, "Missing opening brace"):
            validate("if (True)\n    print('ok');\n")
        with self.assertRaisesRegex(CurlyBSyntaxError, "Unexpected closing brace"):
            validate("}\n")

    def test_if_else_and_for_loop(self):
        output = io.StringIO()
        source = (
            "if (2 < 3) {\n"
            "    print('yes');\n"
            "} else {\n"
            "    print('no');\n"
            "}\n"
            "for (i in range(1, 4)) {\n"
            "    print(i);\n"
            "}\n"
        )
        with contextlib.redirect_stdout(output):
            run(source)
        self.assertEqual(output.getvalue(), "yes\n1\n2\n3\n")

    def test_else_if_and_while(self):
        output = io.StringIO()
        source = (
            "value = 0;\n"
            "while (value < 2) {\n"
            "    value = value + 1;\n"
            "}\n"
            "if (value == 1) {\n"
            "    print('one');\n"
            "} else if (value == 2) {\n"
            "    print('two');\n"
            "} else {\n"
            "    print('other');\n"
            "}\n"
        )
        with contextlib.redirect_stdout(output):
            run(source)
        self.assertEqual(output.getvalue(), "two\n")

    def test_python_elif_syntax(self):
        output = io.StringIO()
        source = (
            "value = 2;\n"
            "if (value == 1) {\n"
            "    print('one');\n"
            "} elif (value == 2) {\n"
            "    print('two');\n"
            "} else {\n"
            "    print('other');\n"
            "}\n"
        )
        with contextlib.redirect_stdout(output):
            run(source)
        self.assertEqual(output.getvalue(), "two\n")

    def test_curlyb_import_is_removed_and_translation_is_python(self):
        translated = translate("import curlyb\nint value = 1;\n")
        self.assertNotIn("import curlyb", translated)
        self.assertIn("value = __curlyb_typecheck(1, 'int', 2)", translated)
        compile(translated, "<test>", "exec")

    def test_runtime_error_has_source_line(self):
        with self.assertRaises(CurlyBRuntimeError) as error:
            run("value = 1;\nprint(1 / 0);\n")
        self.assertEqual(error.exception.line, 2)


if __name__ == "__main__":
    unittest.main()
