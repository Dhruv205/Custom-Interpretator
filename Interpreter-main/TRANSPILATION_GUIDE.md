# Code Transpilation Guide

## Overview

This project converts code written in **Q** (a custom programming language) into both **Python** and **C++** using pattern-based transpilation. The transpiler uses regular expressions to parse Q language constructs and generate equivalent code in the target languages.

---

## Transpilation Architecture

```
Q Language Source Code (.q)
        |
        ├─────────────────────────────┐
        |                             |
        v                             v
   Python Transpiler          C++ Transpiler
        |                             |
        v                             v
   Python Code (.py)          C++ Code (.cpp)
        |                             |
        v                             v
   Python Interpreter         C++ Compiler (g++)
        |                             |
        v                             v
   Program Output             Executable (.exe)
```

---

## How Transpilation Works

### **1. Input Processing**

- Q language code is read from `.q` files
- Code is split into individual lines
- Each line is processed through pattern matching

### **2. Pattern Recognition**

- Uses **regular expressions** to identify Q language constructs
- Extracts components (names, types, arguments, conditions)
- Maps Q syntax to target language syntax

### **3. Type Mapping**

The transpiler converts Q types to target language equivalents:

| Q Type  | Python          | C++                   |
| ------- | --------------- | --------------------- |
| `num`   | numeric (float) | `double`              |
| `str`   | string          | `std::string`         |
| `bool`  | boolean         | `bool`                |
| `arr`   | list/None       | `std::vector<double>` |
| `map`   | dict/None       | (custom)              |
| `set`   | set/None        | (custom)              |
| `queue` | deque/None      | (custom)              |
| `stack` | list/None       | (custom)              |

### **4. Output Generation**

- Generates properly indented code
- Adds necessary imports/headers
- Returns complete, runnable code

---

## Q Language Constructs and Transpilation

### **1. Function Declarations**

#### Q Language Syntax

```q
fn <function_name> <return_type> (<param_type1> <param_name1>, <param_type2> <param_name2>, ...) start
    // function body
end
```

#### Regex Pattern

```regex
^fn\s+(\w+)\s+(\w+)\s*\((.*?)\)\s*start$
```

#### Example

**Q Code:**

```q
fn calculate num (num a, num b) start
    return a + b
end
```

**Python Output:**

```python
def calculate(a, b):
    return a + b
```

**C++ Output:**

```cpp
double calculate(double a, double b) {
    return a + b;
}
```

#### Conversion Rules

- **Python**: Removes type annotations, keeps parameter names
- **C++**: Converts Q types to C++ types, maintains full signatures
- Function body remains structurally unchanged

---

### **2. Variable Declarations**

#### Q Language Syntax

```q
<type> <variable_name>
```

#### Regex Pattern

```regex
^(num|str|bool|arr|map|set|queue|stack)\s+(\w+)$
```

#### Example

**Q Code:**

```q
num count
str message
arr scores
bool flag
```

**Python Output:**

```python
count = 0.0
message = ""
scores = None
flag = False
```

**C++ Output:**

```cpp
double count;
std::string message;
std::vector<double> scores;
bool flag;
```

#### Default Value Assignment

- `num` → `0.0` (Python) | no initialization (C++)
- `str` → `""` (Python) | no initialization (C++)
- `bool` → `False` (Python) | no initialization (C++)
- Collections → `None` (Python) | no initialization (C++)

---

### **3. Input Statement**

#### Q Language Syntax

```q
in <variable_name>
```

#### Regex Pattern

```regex
^in\s+(\w+)$
```

#### Example

**Q Code:**

```q
in age
in name
```

**Python Output:**

```python
age = float(input())
name = float(input())
```

**C++ Output:**

```cpp
cin >> age;
cin >> name;
```

#### Behavior

- Always reads as `float`/`double` type
- Python uses `input()` with `float()` conversion
- C++ uses `cin` stream operator

---

### **4. Output Statements**

#### Q Language Syntax

**Output with newline (outl):**

```q
outl <expression>
```

**Output without newline (out):**

```q
out <expression>
```

#### Regex Patterns

```regex
^outl\s+(.*)$
^out\s+(.*)$
```

#### Example

**Q Code:**

```q
outl "Result: " + value
out "Loading"
outl count
```

**Python Output:**

```python
print("Result: " , value)
print("Loading", end='')
print(count)
```

**C++ Output:**

```cpp
cout << "Result: " << value << endl;
cout << "Loading";
cout << count << endl;
```

#### Conversion Rules

- **String concatenation** `+` → Python `,` | C++ `<<`
- **outl** (output line) → Python `print()` | C++ `cout << ... << endl;`
- **out** (output) → Python `print(..., end='')` | C++ `cout << ...;`

---

### **5. Control Flow Statements**

#### If / While Statements

**Q Language Syntax:**

```q
if <condition> start
    // statements
end

while <condition> start
    // statements
end
```

**Regex Pattern:**

```regex
^(if|while)\s+(.*?)\s*start$
```

**Example:**

Q Code:

```q
if x > 0 start
    outl "positive"
end

while count < 10 start
    count = count + 1
end
```

**Python Output:**

```python
if x > 0:
    print("positive")

while count < 10:
    count = count + 1
```

**C++ Output:**

```cpp
if (x > 0) {
    cout << "positive" << endl;
}

while (count < 10) {
    count = count + 1;
}
```

#### If-Elsif-Else Statements

**Q Language Syntax:**

```q
if <condition> start
    // statements
elsif <condition> start
    // statements
else start
    // statements
end
```

**Example:**

Q Code:

```q
if grade >= 90 start
    outl "A"
elsif grade >= 80 start
    outl "B"
else start
    outl "C"
end
```

**Python Output:**

```python
if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
else:
    print("C")
```

**C++ Output:**

```cpp
if (grade >= 90) {
    cout << "A" << endl;
} else if (grade >= 80) {
    cout << "B" << endl;
} else {
    cout << "C" << endl;
}
```

#### Conversion Rules

- **if/while** → Same keywords in Python and C++
- **condition** → Parentheses added for C++: `(condition)`
- **start** → Removed, replaced with `:` (Python) or `{` (C++)
- **elsif** → `elif` (Python) | `else if` (C++)
- **end** → Removed, replaced with dedent (Python) | `}` (C++)

---

### **6. Block Termination**

#### Q Language Syntax

```q
end
```

#### Conversion Rules

- **Python**: Decrease indentation level
- **C++**: Add closing brace `}`

#### Example

Q Code:

```q
if x > 0 start
    outl x
end
outl "done"
```

**Python Output:**

```python
if x > 0:
    print(x)
print("done")
```

**C++ Output:**

```cpp
if (x > 0) {
    cout << x << endl;
}
cout << "done" << endl;
```

---

## Complete Example: Factorial Program

### **Input (Q Language)**

```q
fn f num (num n) start
    if n == 0 start
        return 1
    end
    return n * f(n - 1)
end

fn main none () start
    num fact
    in fact
    outl fact + "! = " + f(fact)
end
```

### **Python Output**

```python
def f(n):
    if n == 0:
        return 1
    return n * f(n - 1)

def main():
    fact = 0.0
    fact = float(input())
    print(fact , "! = " , f(fact))


if __name__ == '__main__':
    main()
```

### **C++ Output**

```cpp
#include <bits/stdc++.h>

using namespace std;

double f(double n) {
    if (n == 0) {
        return 1;
    }
    return n * f(n - 1);
}

int main() {
    double fact;
    cin >> fact;
    cout << fact << "! = " << f(fact) << endl;
}
```

---

## Transpilation Process (Step-by-Step)

### **Python Transpilation Function: `transpile_to_python(q_code)`**

```
1. Split Q code into lines
2. Initialize empty Python lines list
3. For each line:
   a. Strip whitespace
   b. Match against regex patterns (in order):
      - Function declaration
      - If/While statement
      - Elsif statement
      - Else statement
      - End statement
      - Variable declaration
      - Input statement
      - Output (outl) statement
      - Output (out) statement
      - Other expressions (pass through)
   c. Generate Python equivalent
   d. Add proper indentation
4. If main() function found, add:
   if __name__ == '__main__':
       main()
5. Join lines and return
```

### **C++ Transpilation Function: `transpile_to_cpp(q_code)`**

```
1. Add C++ headers and namespace
   #include <bits/stdc++.h>
   using namespace std;

2. Split Q code into lines
3. Initialize empty C++ lines list
4. For each line:
   a. Strip whitespace
   b. Match against regex patterns (in order):
      - Function declaration
      - If/While statement
      - Elsif statement
      - Else statement
      - End statement
      - Variable declaration
      - Input statement
      - Output (outl) statement
      - Output (out) statement
      - Other expressions (add semicolons)
   c. Generate C++ equivalent
   d. Add proper indentation
   e. Add braces {} for blocks
   f. Add semicolons to statements
5. Join lines and return
```

---

## Indentation Handling

Both transpilers track indentation levels:

- **indent = 0** → Base level (no indentation)
- **start keyword** → Increment indent
- **end keyword** → Decrement indent
- **elsif/else** → Decrement, generate block, increment

### Example

Q Code:

```q
if x > 0 start
    if y > 0 start
        outl "both positive"
    end
end
```

Python Output (with indentation):

```python
if x > 0:
    if y > 0:
        print("both positive")
```

C++ Output (with indentation):

```cpp
if (x > 0) {
    if (y > 0) {
        cout << "both positive" << endl;
    }
}
```

---

## Special Cases and Handling

### **Main Function**

- Q: `fn main none () start`
- Python: `def main():` + auto-generated `if __name__ == '__main__': main()`
- C++: `int main() {` (return type changed to `int`)

### **No Return Type**

- Q: `none` as return type
- Python: Functions with no explicit type
- C++: Functions with `void` return type

### **Type Conversion Table (Detailed)**

| Q Type  | Python                       | C++                    |
| ------- | ---------------------------- | ---------------------- |
| `num`   | float literal or `float()`   | `double` type          |
| `str`   | string literal or `str()`    | `std::string` type     |
| `bool`  | boolean literal or `bool()`  | `bool` type            |
| `arr`   | list or `[]`                 | `std::vector<double>`  |
| `map`   | dict or `{}`                 | custom or `std::map`   |
| `set`   | set or `set()`               | custom or `std::set`   |
| `queue` | deque or `collections.deque` | custom or `std::queue` |
| `stack` | list                         | custom or `std::stack` |
| `none`  | None (implicit)              | `void`                 |

---

## Regex Pattern Reference

| Construct     | Regex Pattern                                             |
| ------------- | --------------------------------------------------------- |
| Function      | `^fn\s+(\w+)\s+(\w+)\s*\((.*?)\)\s*start$`                |
| If/While      | `^(if\|while)\s+(.*?)\s*start$`                           |
| Elsif         | `^elsif\s+(.*?)\s*start$`                                 |
| Else          | `^else start$`                                            |
| End           | `^end$`                                                   |
| Variable      | `^(num\|str\|bool\|arr\|map\|set\|queue\|stack)\s+(\w+)$` |
| Input         | `^in\s+(\w+)$`                                            |
| Output (line) | `^outl\s+(.*)$`                                           |
| Output        | `^out\s+(.*)$`                                            |

---

## File Structure

```
project/
├── auto_transpile.py          # Main transpiler script
├── examples/
│   ├── factorial.q            # Q language source
│   ├── factorial.py           # Generated Python
│   ├── factorial.cpp          # Generated C++
│   └── ... (more examples)
├── src/
│   ├── main.cpp               # C++ interpreter entry point
│   ├── lexer.cpp/h            # Lexical analyzer
│   ├── interpreter.cpp/h      # Interpreter implementation
│   └── ... (more components)
└── Makefile                   # Build configuration
```

---

## Execution Workflow

### **Option 1: Direct Q Language Interpretation**

```
Q Source → C++ Interpreter (built from src/) → Output
```

### **Option 2: Transpile to Python**

```
Q Source → Python Transpiler → Python Code → Python Interpreter → Output
```

### **Option 3: Transpile to C++**

```
Q Source → C++ Transpiler → C++ Code → C++ Compiler (g++) → Executable → Output
```

---

## Key Features of the Transpiler

1. **Automatic Type Mapping** - Converts Q types intelligently to target languages
2. **Indentation Management** - Properly handles nested blocks
3. **Syntax Transformation** - Converts language-specific syntax (e.g., `start`/`end` to `:` or `{}`)
4. **String Concatenation** - Converts `+` operator appropriately for each language
5. **I/O Conversion** - Transforms input/output statements to language idioms
6. **File Watching** - Auto-transpiles when Q files change (in `run_watcher()`)

---

## Benefits of This Architecture

| Benefit              | Description                                   |
| -------------------- | --------------------------------------------- |
| **Multi-target**     | Single Q source generates both Python and C++ |
| **Rapid Testing**    | Python version runs immediately               |
| **Production Ready** | C++ version for performance-critical code     |
| **Easy Maintenance** | Change one Q file, get all versions           |
| **Educational**      | Learn how transpilers work                    |
| **Flexible**         | Customize transpilation rules as needed       |

---

## Limitations and Considerations

1. **Simple Pattern Matching** - Works for straightforward Q syntax
2. **No Advanced Optimization** - Generated code is direct translation
3. **Type System** - Q's type system is simplified
4. **Library Support** - Limited to built-in types and functions
5. **Error Handling** - Minimal error reporting in transpilation

---
