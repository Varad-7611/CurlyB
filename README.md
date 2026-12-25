# CurlyB

CurlyB is a small Python-powered language prototype. It accepts Python-style
expressions and statements while requiring semicolons on statements and curly
braces around `if`, `else if`, `else`, `for`, and `while` blocks. The runtime
validates CurlyB source, translates it to Python, and executes the translation.

## Installation

Install the published package with:

```console
python -m pip install curlyb
```

To work from a source checkout:

```console
python -m pip install .
```

## Import and source file

CurlyB programs use the required `.py` extension (usually `main.py`). Start a
program with `import curlyb`, as shown below. When run by the CurlyB CLI this
line is treated as a language/runtime directive and removed from the generated
Python; it does not try to import a second copy of the package.

## Syntax

- End every ordinary statement with `;`.
- Wrap conditional and loop bodies in matching `{` and `}`.
- Use `else if` for an additional condition.
- Use `int`, `float`, `str`, or `bool` for checked typed declarations; these
  require an initializer. `float` declarations accept integers and convert
  them to floats.
- Assignment without a type is dynamic.
- Expressions use Python operators, built-ins, and literals.

```python
import curlyb

int a = 10;
int b = 20;

if(a < b){
    print("A is smaller");
}
else{
    print("B is smaller");
}

for(i in range(1, 5)){
    print(i);
}
```

The complete sample is in [examples/main.py](examples/main.py).

## Running programs

The recommended command is:

```console
python -m curlyb main.py
```

After installation, the equivalent console command is:

```console
curlyb main.py
```

`python main.py` cannot execute a file containing CurlyB-only syntax. The
standard Python interpreter parses the entire file before it can execute
`import curlyb`, and importing a package cannot change that parser. To use the
`python -m curlyb` command, install CurlyB in the active Python environment
first.

### VS Code diagnostics

Pylance treats `.py` files as Python, so it reports CurlyB braces and
semicolons as Python syntax errors even though the CurlyB runtime accepts
them. This workspace suppresses Pylance diagnostics for `examples/main.py`
using `python.analysis.ignore` in `.vscode/settings.json`; diagnostics remain
enabled for other files. For a CurlyB source file at a different path, add its
workspace-relative path to that setting in your VS Code workspace.

## Errors and security

Syntax and runtime errors include their CurlyB source line. For example, a
missing semicolon is reported as:

```text
CurlyB SyntaxError:
Line 1: Missing semicolon (;)
```

CurlyB is a translator and executor, not a security sandbox. Running a program
executes Python code with the permissions of the current user. Do not execute
untrusted CurlyB source.

## Tests

From the project root, run:

```console
python -m unittest discover -s tests -v
```

## Publishing to PyPI

The package metadata (including author `Varad Gotkhindikar`) is in
`pyproject.toml`; `setup.py` is included for setuptools compatibility.

1. Update the version in `pyproject.toml` and verify the package name is
   available on PyPI. The PyPI account must be authorized to publish the
   `curlyb` project.
2. Install the publishing tools in an isolated environment:

   ```console
   python -m pip install build twine
   ```

3. Build and validate the distributions:

   ```console
   python -m build
   python -m twine check dist/*
   ```

4. Upload using a configured PyPI API token:

   ```console
   python -m twine upload dist/*
   ```

Keep API tokens out of source control. Publishing requires a PyPI account and
the corresponding project permissions.
