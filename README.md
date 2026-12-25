# CurlyB

**CurlyB** is a Python-powered programming language that combines Python-style expressions with mandatory curly braces `{}` and semicolons `;`.

It validates CurlyB syntax, translates the code into Python, and executes it through its runtime.

## ✨ Features

- Python-style expressions and operators.
- Mandatory curly braces `{}` for code blocks.
- Mandatory semicolons `;` after statements.
- Typed variables: `int`, `float`, `str`, `bool`.
- Dynamic variable declarations.
- Conditional statements: `if`, `else if`, `else`.
- Loops: `for` and `while`.
- Syntax validation with line-specific errors.
- Python-powered execution engine.

## 📦 Installation

Install CurlyB using pip:

```bash
pip install curlyb
```

## 🚀 Getting Started

### 1. Create a file

Create a file named `file.py`.

### 2. Write CurlyB code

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

### 3. Run your CurlyB program

```bash
curlyb file.py
```

### 4. Expected output

```text
A is smaller
1
2
3
4
```

**Note:** CurlyB source files use the `.py` extension but contain custom syntax. Execute them using `curlyb file.py`, not `python file.py`.

## 📝 Syntax Examples

### Variables

```python
int age = 21;
float price = 99.50;
str name = "Varad";
bool is_active = True;

score = 100;
```

### If-Else

```python
int age = 21;

if(age >= 18){
    print("Eligible");
}
else{
    print("Not eligible");
}
```

### For Loop

```python
for(i in range(1, 6)){
    print(i);
}
```

### While Loop

```python
int count = 0;

while(count < 5){
    print(count);
    count = count + 1;
}
```

## ⚠️ Syntax Rules

| Rule | Description |
|---|---|
| Semicolons | Every ordinary statement must end with `;` |
| Curly braces | Required for conditional and loop blocks |
| Typed variables | Support `int`, `float`, `str`, and `bool` |
| Dynamic variables | Type declaration is optional |
| Expressions | Use supported Python-style expressions |

## ❌ Error Handling

CurlyB detects syntax errors such as missing semicolons and unmatched braces.

Example:

```python
int a = 10
```

Output:

```text
CurlyB SyntaxError:
Line 1: Missing semicolon (;)
```

## 🔐 Security

CurlyB translates and executes Python code. It is not a security sandbox. Only execute CurlyB programs you trust.

## 👨‍💻 Author

**Varad Gotkhindikar**

GitHub: [Varad-7611](https://github.com/Varad-7611)

## 📄 License

MIT License.

---

**CurlyB – Python-powered programming with curly braces and semicolons.**
