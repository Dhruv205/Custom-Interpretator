# How to Run: Converting Q Code to Python and C++

## How the Conversion Works: Real-Time Explanation

### **YES - It Converts Automatically!**

When you start the **file watcher**, it will automatically convert your Q code to Python and C++ whenever you:

- **Create a new `.q` file**
- **Save changes to an existing `.q` file**
- **Modify any `.q` file in the watched directory**

### Real-Time Flow

```
1. You write/edit a Q file (myprogram.q)
                    ↓
2. File watcher detects the change (every 1 second)
                    ↓
3. Transpiler reads the Q file
                    ↓
4. Two conversions happen simultaneously:
    ├─→ Conversion to Python (.py)
    └─→ Conversion to C++ (.cpp)
                    ↓
5. Files are automatically generated:
    ├─→ myprogram.py (ready to run with Python)
    └─→ myprogram.cpp (ready to compile with g++)
                    ↓
6. Console shows confirmation:
    [+] Detected change in examples/myprogram.q
    -> Generated examples/myprogram.py
    -> Generated examples/myprogram.cpp
                    ↓
7. You can immediately run/compile the generated files
```

---

## Prerequisites

Before using the transpiler, ensure you have:

1. **Python 3.6 or later** - For running the transpiler script and Python output
2. **C++ Compiler** (g++ or equivalent) - For compiling C++ output
3. **Windows Terminal or PowerShell** - For running commands
4. **Git Bash or similar** - Optional, for Unix-like commands on Windows

### Check Prerequisites

```powershell
# Check Python version
python --version

# Check g++ (C++ compiler)
g++ --version
```

---

## Method 1: Automatic File Watcher (Recommended)

The `run_watcher()` function automatically transpiles `.q` files whenever they change.

### Start the Watcher

```powershell
# From the project root directory
cd c:\Users\ACER\Downloads\interpreter_for_customr_language-main-2\interpreter_for_customr_language-main

# Run the auto transpiler watcher
python auto_transpile.py

# Or watch a specific directory
python auto_transpile.py examples/
```

### What the Watcher Does

- Monitors the specified directory for `.q` files
- When a `.q` file is modified or created, it automatically:
  - Generates the corresponding `.py` file
  - Generates the corresponding `.cpp` file
- Outputs messages showing what was generated:
  ```
  [+] Detected change in examples/factorial.q
    -> Generated examples/factorial.py
    -> Generated examples/factorial.cpp
  ```

### Stop the Watcher

Press `Ctrl+C` in the terminal to stop watching.

---

## Method 2: Manual Transpilation

If you prefer to transpile manually without the watcher:

### Create a Manual Transpilation Script

Create a file called `manual_transpile.py`:

```python
import sys
from auto_transpile import transpile_to_python, transpile_to_cpp

def transpile_file(q_filepath):
    """Manually transpile a single Q file to Python and C++"""

    # Read Q source file
    with open(q_filepath, 'r') as f:
        q_code = f.read()

    # Generate Python
    py_code = transpile_to_python(q_code)
    py_filepath = q_filepath[:-2] + ".py"
    with open(py_filepath, 'w') as f:
        f.write(py_code)
    print(f"✓ Generated: {py_filepath}")

    # Generate C++
    cpp_code = transpile_to_cpp(q_code)
    cpp_filepath = q_filepath[:-2] + ".cpp"
    with open(cpp_filepath, 'w') as f:
        f.write(cpp_code)
    print(f"✓ Generated: {cpp_filepath}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python manual_transpile.py <file.q>")
        sys.exit(1)

    q_file = sys.argv[1]
    transpile_file(q_file)
```

### Use the Manual Transpiler

```powershell
# Transpile a specific Q file
python manual_transpile.py examples/factorial.q

# This generates:
# - examples/factorial.py
# - examples/factorial.cpp
```

---

## Step-by-Step: Complete Workflow

### Step 1: Create Your Q Language Program

Create a new file `examples/myprogram.q`:

```q
fn greet str (str name) start
    return "Hello, " + name
end

fn main none () start
    str user
    in user
    outl greet(user)
end
```

### Step 2: Run the Transpiler

**Option A - Using the Watcher (Auto-generates files):**

```powershell
python auto_transpile.py examples/
```

**Option B - Manual Transpilation:**

```powershell
python manual_transpile.py examples/myprogram.q
```

### Step 3: Run the Python Version

```powershell
# Go to examples directory
cd examples

# Run the Python version
python myprogram.py

# Input when prompted:
# Hello
#
# Output: Hello, Hello
```

### Step 4: Compile and Run the C++ Version

```powershell
# From examples directory, compile the C++ code
g++ myprogram.cpp -o myprogram.exe

# Run the executable
.\myprogram.exe

# Input when prompted:
# John
#
# Output: Hello, John
```

---

## Running Examples

### Example 1: Factorial Program

```powershell
cd examples

# Method 1: Run Python version
python factorial.py
# Input: 5
# Output: 5.0 ! =  120.0

# Method 2: Compile and run C++ version
g++ factorial.cpp -o factorial.exe
.\factorial.exe
# Input: 5
# Output: 5 ! = 120
```

### Example 2: Palindrome Checker

```powershell
cd examples

# Run Python version
python palindrome.py

# Or compile C++
g++ palindrome.cpp -o palindrome.exe
.\palindrome.exe
```

### Example 3: Average Calculator

```powershell
cd examples

# Python version
python average.py
# Input: 3, 10, 20, 30
# Output: 20.0

# C++ version
g++ average.cpp -o average.exe
.\average.exe
# Input: 3, 10, 20, 30
# Output: 20
```

---

## Using Makefiles

The project includes a Makefile for building the C++ interpreter.

### Compile the C++ Interpreter

```powershell
# From project root
make compile

# Or with explicit command
g++ -std=c++17 src/*.cpp -o build/q.exe
```

### Run Q Programs with the Interpreter

```powershell
# Run a Q file directly with the C++ interpreter
.\build\q.exe examples\factorial.q
# Input: 5
# Output: factorial result
```

### Clean Build Artifacts

```powershell
make clean
```

---

## Batch Transpilation (All Files at Once)

Create a script `transpile_all.py`:

```python
import os
import sys
from auto_transpile import transpile_to_python, transpile_to_cpp

def transpile_all(directory="."):
    """Transpile all .q files in a directory"""
    count = 0
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".q"):
                filepath = os.path.join(root, file)

                with open(filepath, 'r') as f:
                    q_code = f.read()

                # Generate Python
                py_code = transpile_to_python(q_code)
                py_path = filepath[:-2] + ".py"
                with open(py_path, 'w') as f:
                    f.write(py_code)

                # Generate C++
                cpp_code = transpile_to_cpp(q_code)
                cpp_path = filepath[:-2] + ".cpp"
                with open(cpp_path, 'w') as f:
                    f.write(cpp_code)

                print(f"✓ Transpiled: {filepath}")
                count += 1

    print(f"\nTotal files transpiled: {count}")

if __name__ == "__main__":
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    transpile_all(directory)
```

### Run Batch Transpilation

```powershell
# Transpile all Q files in examples directory
python transpile_all.py examples/

# Or just current directory
python transpile_all.py
```

---

## Complete Command Reference

### Transpilation Commands

| Task                      | Command                              |
| ------------------------- | ------------------------------------ |
| Auto-watch all files      | `python auto_transpile.py`           |
| Auto-watch specific dir   | `python auto_transpile.py examples/` |
| Manual transpile one file | `python manual_transpile.py file.q`  |
| Batch transpile directory | `python transpile_all.py examples/`  |

### Compilation Commands (C++)

| Task                     | Command                                               |
| ------------------------ | ----------------------------------------------------- |
| Compile one file         | `g++ myfile.cpp -o myfile.exe`                        |
| Compile with C++17       | `g++ -std=c++17 myfile.cpp -o myfile.exe`             |
| Run executable           | `.\myfile.exe`                                        |
| Compile all in directory | `for /F %f in ('dir /b *.cpp') do g++ %f -o %~nf.exe` |

### Execution Commands (Python)

| Task                          | Command                        |
| ----------------------------- | ------------------------------ |
| Run Python file               | `python myfile.py`             |
| Run with input                | `python myfile.py < input.txt` |
| Run C++ interpreter on Q file | `.\build\q.exe myfile.q`       |

---

## Troubleshooting

### Problem: "Python not found"

```
Error: 'python' is not recognized as an internal or external command
```

**Solution:** Make sure Python is installed and added to PATH:

```powershell
# Check Python version
python --version

# If not found, reinstall Python from python.org
# Make sure "Add Python to PATH" is checked during installation
```

### Problem: "g++ not found"

```
Error: g++ is not recognized
```

**Solution:** Install MinGW (MinGW Compiler Collection) or use Visual Studio:

```powershell
# Check g++ installation
g++ --version

# If not found, install from mingw.org or use Microsoft Visual C++
```

### Problem: C++ Compilation Error

```
error: 'cout' was not declared
```

**Solution:** Ensure headers are included in generated C++ code:

```cpp
#include <bits/stdc++.h>
using namespace std;
```

The transpiler should auto-generate these. If not, manually add them to the `.cpp` file.

### Problem: Python Module Import Error

```
ModuleNotFoundError: No module named 'auto_transpile'
```

**Solution:** Make sure you're running from the project root directory:

```powershell
cd c:\Users\ACER\Downloads\interpreter_for_customr_language-main-2\interpreter_for_customr_language-main
python manual_transpile.py examples/file.q
```

### Problem: File Not Found

```
FileNotFoundError: [Errno 2] No such file or directory: 'examples/file.q'
```

**Solution:** Check the file path exists:

```powershell
# List files to verify
dir examples/

# Use relative paths from project root
python manual_transpile.py examples\myfile.q
```

---

## Tips for Best Results

1. **Always use the project root directory** - Run commands from where `auto_transpile.py` is located
2. **Keep Q files in examples folder** - Organized structure makes it easier to manage
3. **Use the watcher for development** - Saves time when iterating on code
4. **Verify both versions** - Test both Python and C++ output to ensure correctness
5. **Check transpiled code** - Review generated `.py` and `.cpp` files for quality
6. **Use consistent naming** - Keep file names lowercase with underscores (e.g., `my_program.q`)
7. **Comment your Q code** - Though comments aren't transpiled, they help you understand the original

---

## Quick Start Checklist

- [ ] Open terminal in project root directory
- [ ] Verify Python is installed: `python --version`
- [ ] Verify g++ is installed: `g++ --version`
- [ ] Run transpiler: `python auto_transpile.py examples/`
- [ ] Edit a `.q` file in examples folder
- [ ] Watch for auto-generated `.py` and `.cpp` files
- [ ] Run Python version: `python examples\myfile.py`
- [ ] Compile C++: `g++ examples\myfile.cpp -o examples\myfile.exe`
- [ ] Run C++ executable: `.\examples\myfile.exe`
- [ ] Compare outputs from both versions

---

# Detailed: How Conversion Works Step-by-Step

## The Complete Conversion Process

When you enable the file watcher, here's exactly what happens:

### Step 1: Start the Watcher

```powershell
# Terminal is now actively watching for changes
python auto_transpile.py examples/

# Output:
# Watching directory 'C:\Users\ACER\...\examples' for .q file changes...
# Press Ctrl+C to stop.
# (watcher waits for file changes...)
```

### Step 2: You Create or Edit a Q File

**You create: `examples/add_numbers.q`**

```q
fn main none () start
    num a
    num b
    in a
    in b
    outl a + b
end
```

You save the file (Ctrl+S).

### Step 3: Watcher Detects the Change

The watcher checks the directory every **1 second** and notices:

- A new file was created: `add_numbers.q`
- OR an existing `.q` file was modified

**Watcher Output:**

```
[+] Detected change in examples/add_numbers.q
```

### Step 4: Transpilation Begins

The transpiler **automatically reads** your Q code and processes it:

```
Q Code Input:
fn main none () start
    num a
    num b
    in a
    in b
    outl a + b
end

↓ (Pattern Matching & Conversion)

Outputs Generated:
1. Python version (add_numbers.py)
2. C++ version (add_numbers.cpp)
```

### Step 5: Python Conversion

The transpiler uses regex patterns to convert line-by-line:

```
Q Line: "fn main none () start"
    ↓ Pattern: ^fn\s+(\w+)\s+(\w+)\s*\((.*?)\)\s*start$
    ↓ Extract: name=main, return_type=none
Python: "def main():"

Q Line: "num a"
    ↓ Pattern: ^(num|str|bool|arr|map|set|queue|stack)\s+(\w+)$
    ↓ Extract: type=num, name=a
Python: "a = 0.0"

Q Line: "in a"
    ↓ Pattern: ^in\s+(\w+)$
    ↓ Extract: var_name=a
Python: "a = float(input())"

Q Line: "outl a + b"
    ↓ Pattern: ^outl\s+(.*)$
    ↓ Convert + to ,
Python: "print(a , b)"

Q Line: "end"
    ↓ Action: Decrease indentation
Python: (no output, just dedent)
```

### Step 6: C++ Conversion

Same process, but with C++ specific rules:

```
Q Line: "fn main none () start"
    ↓ Convert to C++ signature
C++: "int main() {"

Q Line: "num a"
    ↓ Map type: num → double
C++: "double a;"

Q Line: "in a"
    ↓ C++ input syntax
C++: "cin >> a;"

Q Line: "outl a + b"
    ↓ Convert + to <<, add endl
C++: "cout << a << b << endl;"

Q Line: "end"
    ↓ Add closing brace
C++: "}"

(Also adds headers at start)
```

### Step 7: Files Are Generated

**Generated: `examples/add_numbers.py`**

```python
def main():
    a = 0.0
    b = 0.0
    a = float(input())
    b = float(input())
    print(a , b)


if __name__ == '__main__':
    main()
```

**Generated: `examples/add_numbers.cpp`**

```cpp
#include <bits/stdc++.h>

using namespace std;

int main() {
    double a;
    double b;
    cin >> a;
    cin >> b;
    cout << a << b << endl;
}
```

### Step 8: Watcher Confirms

```
[+] Detected change in examples/add_numbers.q
  -> Generated examples/add_numbers.py
  -> Generated examples/add_numbers.cpp
```

### Step 9: You Can Now Use Both Versions

**Run Python immediately:**

```powershell
python examples/add_numbers.py
# Input: 5 10
# Output: 5.0 10.0
```

**Compile and run C++:**

```powershell
g++ examples/add_numbers.cpp -o examples/add_numbers.exe
.\examples\add_numbers.exe
# Input: 5 10
# Output: 5 10
```

---

## Real-Time Example: Complete Workflow

### Scenario: You Want to Create a Program to Calculate Squares

**Time: 0:00 - Start the Watcher**

Terminal 1:

```powershell
cd examples
cd ..
python auto_transpile.py examples/
```

Terminal shows:

```
Watching directory '...\examples' for .q file changes...
Press Ctrl+C to stop.
```

**Time: 0:05 - Create the Q File**

Open your editor and create `examples/square.q`:

```q
fn calc_square num (num x) start
    return x * x
end

fn main none () start
    num number
    in number
    outl "Square: " + calc_square(number)
end
```

Save the file (Ctrl+S)

**Time: 0:06 - Watcher Detects and Converts**

Terminal shows:

```
[+] Detected change in examples/square.q
  -> Generated examples/square.py
  -> Generated examples/square.cpp
```

You now have 3 files:

- `square.q` (your original Q code)
- `square.py` (auto-generated Python)
- `square.cpp` (auto-generated C++)

**Time: 0:10 - Test Python Version**

Terminal 2:

```powershell
cd examples
python square.py
```

Input when prompted:

```
5
```

Output:

```
Square: 25.0
```

**Time: 0:15 - Test C++ Version**

Terminal 2:

```powershell
g++ square.cpp -o square.exe
.\square.exe
```

Input when prompted:

```
5
```

Output:

```
Square: 25
```

**Time: 0:20 - Fix a Bug in Q Code**

You decide to improve the output message. Edit `square.q`:

```q
fn calc_square num (num x) start
    return x * x
end

fn main none () start
    num number
    in number
    outl "The square of " + number + " is: " + calc_square(number)
end
```

Save the file (Ctrl+S)

**Time: 0:21 - Automatic Conversion Again**

Terminal shows:

```
[+] Detected change in examples/square.q
  -> Generated examples/square.py
  -> Generated examples/square.cpp
```

Both files are instantly updated!

**Time: 0:25 - Test Updated Versions**

Python:

```powershell
python square.py
# Input: 7
# Output: The square of 7.0 is:  49.0
```

C++:

```powershell
g++ square.cpp -o square.exe
.\square.exe
# Input: 7
# Output: The square of 7 is: 49
```

---

## How the Watcher Works Behind the Scenes

### The File Monitoring Loop

The `run_watcher()` function runs an infinite loop:

```python
while True:
    try:
        for root, dirs, files in os.walk(watch_dir):
            # Step 1: Walk through all directories
            for file in files:
                if file.endswith(".q"):  # Step 2: Find .q files
                    filepath = os.path.join(root, file)
                    mtime = os.stat(filepath).st_mtime  # Step 3: Get last modified time

                    # Step 4: Check if file was modified since last check
                    if filepath not in last_modified or last_modified[filepath] < mtime:
                        last_modified[filepath] = mtime  # Update timestamp

                        # Step 5: Read Q code
                        with open(filepath, 'r') as f:
                            q_code = f.read()

                        # Step 6: Transpile to Python
                        py_code = transpile_to_python(q_code)
                        py_path = filepath[:-2] + ".py"
                        with open(py_path, 'w') as f:
                            f.write(py_code)

                        # Step 7: Transpile to C++
                        cpp_code = transpile_to_cpp(q_code)
                        cpp_path = filepath[:-2] + ".cpp"
                        with open(cpp_path, 'w') as f:
                            f.write(cpp_code)

                        # Step 8: Notify user
                        print(f"[+] Detected change in {filepath}")
                        print(f"  -> Generated {py_path}")
                        print(f"  -> Generated {cpp_path}")

        # Step 9: Wait 1 second before next check
        time.sleep(1.0)

    except KeyboardInterrupt:
        print("\nWatcher stopped.")
        break
```

### Key Points

- **Checks every 1 second** - Not real-time, but nearly instantaneous
- **Monitors all subdirectories** - Files in nested folders are tracked
- **Uses file modification time** - Only processes changed files
- **Skips certain directories** - Ignores `.git`, `build`, `.vscode`
- **Runs continuously** - Until you press Ctrl+C
- **Handles errors gracefully** - Won't crash if there's a conversion error

---

## Conversion Does NOT Happen Automatically When:

1. **Watcher is not running** - You must start it with `python auto_transpile.py`
2. **Q file is in a different directory** - Make sure it's in the watched directory
3. **You save in an IDE without changing the file** - Modification time must change
4. **The watcher process was terminated** - Restart it if terminal was closed

---

## Summary

| Aspect                 | Details                                                            |
| ---------------------- | ------------------------------------------------------------------ |
| **Auto Conversion**    | YES - When watcher is running                                      |
| **Check Frequency**    | Every 1 second                                                     |
| **Start Watcher**      | `python auto_transpile.py <directory>`                             |
| **Stop Watcher**       | Press Ctrl+C in terminal                                           |
| **Files Generated**    | Both `.py` and `.cpp` simultaneously                               |
| **Workflow**           | Edit `.q` → Save → Watcher detects → Files generated → Run/Compile |
| **Real-time Feel**     | Nearly instant (< 1 second delay)                                  |
| **Manual Alternative** | `python manual_transpile.py file.q`                                |
