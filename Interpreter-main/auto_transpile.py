import os
import time
import re
import sys

def transpile_to_python(q_code):
    lines = q_code.split('\n')
    py_lines = []
    indent = 0
    
    for line in lines:
        sline = line.strip()
        if not sline:
            py_lines.append("")
            continue
            
        py_line = ""
        
        # Function def
        m = re.match(r'^fn\s+(\w+)\s+(\w+)\s*\((.*?)\)\s*start$', sline)
        if m:
            name, ret_type, args_str = m.groups()
            args = []
            if args_str.strip():
                for arg in args_str.split(','):
                    parts = arg.strip().split()
                    if len(parts) >= 2:
                        args.append(parts[-1])
            py_line = f"def {name}({', '.join(args)}):"
            py_lines.append("    " * indent + py_line)
            indent += 1
            continue
            
        # If / While / For / Elsif / Else
        m = re.match(r'^(if|while)\s+(.*?)\s*start$', sline)
        if m:
            stmt, cond = m.groups()
            py_line = f"{stmt} {cond}:"
            py_lines.append("    " * indent + py_line)
            indent += 1
            continue
            
        m = re.match(r'^elsif\s+(.*?)\s*start$', sline)
        if m:
            cond = m.groups()[0]
            indent -= 1
            py_line = f"elif {cond}:"
            py_lines.append("    " * indent + py_line)
            indent += 1
            continue
            
        if sline == "else start":
            indent -= 1
            py_line = "else:"
            py_lines.append("    " * indent + py_line)
            indent += 1
            continue
            
        if sline == "end":
            indent -= 1
            continue
            
        # Variable declaration
        m = re.match(r'^(num|str|bool|arr|map|set|queue|stack)\s+(\w+)$', sline)
        if m:
            var_type, var_name = m.groups()
            if var_type == 'num':
                val = "0.0"
            elif var_type == 'str':
                val = '""'
            elif var_type == 'bool':
                val = "False"
            else:
                val = "None"
            py_line = f"{var_name} = {val}"
            py_lines.append("    " * indent + py_line)
            continue
            
        # Input
        m = re.match(r'^in\s+(\w+)$', sline)
        if m:
            var_name = m.groups()[0]
            py_line = f"{var_name} = float(input())"
            py_lines.append("    " * indent + py_line)
            continue
            
        # Output
        m = re.match(r'^outl\s+(.*)$', sline)
        if m:
            expr = m.groups()[0]
            # Replace + strings to commas for easier printing in python
            expr = re.sub(r'\+', ',', expr)
            py_line = f"print({expr})"
            py_lines.append("    " * indent + py_line)
            continue
            
        m = re.match(r'^out\s+(.*)$', sline)
        if m:
            expr = m.groups()[0]
            expr = re.sub(r'\+', ',', expr)
            py_line = f"print({expr}, end='')"
            py_lines.append("    " * indent + py_line)
            continue
            
        # Everything else
        py_lines.append("    " * indent + sline)
    
    if any(re.search(r'^def main\(', line) for line in py_lines):
        py_lines.append("")
        py_lines.append("if __name__ == '__main__':")
        py_lines.append("    main()")
        
    return "\n".join(py_lines)

def type_to_cpp(t):
    mapping = {
        'num': 'double',
        'str': 'std::string',
        'bool': 'bool',
        'none': 'void',
        'arr': 'std::vector<double>'
    }
    return mapping.get(t, 'auto')

def transpile_to_cpp(q_code):
    lines = q_code.split('\n')
    cpp_lines = ["#include <bits/stdc++.h>", "", "using namespace std;", ""]
    indent = 0
    
    for line in lines:
        sline = line.strip()
        if not sline:
            cpp_lines.append("")
            continue
            
        cpp_line = ""
        
        # Function def
        m = re.match(r'^fn\s+(\w+)\s+(\w+)\s*\((.*?)\)\s*start$', sline)
        if m:
            name, ret_type, args_str = m.groups()
            c_ret_type = 'int' if name == 'main' else type_to_cpp(ret_type)
            args = []
            if args_str.strip() and args_str != "none":
                for arg in args_str.split(','):
                    parts = arg.strip().split()
                    if len(parts) == 2:
                        args.append(f"{type_to_cpp(parts[0])} {parts[1]}")
            
            cpp_line = f"{c_ret_type} {name}({', '.join(args)}) {{"
            cpp_lines.append("    " * indent + cpp_line)
            indent += 1
            if name == 'main':
                pass
            continue
            
        # If / While
        m = re.match(r'^(if|while)\s+(.*?)\s*start$', sline)
        if m:
            stmt, cond = m.groups()
            cpp_line = f"{stmt} ({cond}) {{"
            cpp_lines.append("    " * indent + cpp_line)
            indent += 1
            continue
            
        m = re.match(r'^elsif\s+(.*?)\s*start$', sline)
        if m:
            cond = m.groups()[0]
            indent -= 1
            cpp_lines.append("    " * indent + "} else if (" + cond + ") {")
            indent += 1
            continue
            
        if sline == "else start":
            indent -= 1
            cpp_lines.append("    " * indent + "} else {")
            indent += 1
            continue
            
        if sline == "end":
            indent -= 1
            cpp_lines.append("    " * indent + "}")
            continue
            
        # Variable declaration
        m = re.match(r'^(num|str|bool|arr|map|set|queue|stack)\s+(\w+)$', sline)
        if m:
            var_type, var_name = m.groups()
            cpp_line = f"{type_to_cpp(var_type)} {var_name};"
            cpp_lines.append("    " * indent + cpp_line)
            continue
            
        # Input
        m = re.match(r'^in\s+(\w+)$', sline)
        if m:
            var_name = m.groups()[0]
            cpp_line = f"cin >> {var_name};"
            cpp_lines.append("    " * indent + cpp_line)
            continue
            
        # Output
        m = re.match(r'^outl\s+(.*)$', sline)
        if m:
            expr = m.groups()[0]
            expr = expr.replace('+', '<<')
            cpp_line = f"cout << {expr} << endl;"
            cpp_lines.append("    " * indent + cpp_line)
            continue
            
        m = re.match(r'^out\s+(.*)$', sline)
        if m:
            expr = m.groups()[0]
            expr = expr.replace('+', '<<')
            cpp_line = f"cout << {expr};"
            cpp_lines.append("    " * indent + cpp_line)
            continue
            
        # Return and other expressions
        if sline.startswith("return") or "=" in sline or "(" in sline:
            cpp_lines.append("    " * indent + sline + ";")
            continue
            
        cpp_lines.append("    " * indent + sline + ";")
            
    return "\n".join(cpp_lines)


def run_watcher(watch_dir="."):
    print(f"Watching directory '{os.path.abspath(watch_dir)}' for .q file changes...")
    print("Press Ctrl+C to stop.")
    
    last_modified = {}
    
    while True:
        try:
            for root, dirs, files in os.walk(watch_dir):
                # skip git, node_modules, build directories, etc.
                if '.git' in root or 'build' in root or '.vscode' in root:
                    continue
                    
                for file in files:
                    if file.endswith(".q"):
                        filepath = os.path.join(root, file)
                        mtime = os.stat(filepath).st_mtime
                        
                        if filepath not in last_modified or last_modified[filepath] < mtime:
                            last_modified[filepath] = mtime
                            print(f"\n[+] Detected change in {filepath}")
                            
                            with open(filepath, 'r') as f:
                                q_code = f.read()
                                
                            try:
                                # Generate Python
                                py_code = transpile_to_python(q_code)
                                py_path = filepath[:-2] + ".py"
                                with open(py_path, 'w') as f:
                                    f.write(py_code)
                                print(f"  -> Generated {py_path}")
                                
                                # Generate C++
                                cpp_code = transpile_to_cpp(q_code)
                                cpp_path = filepath[:-2] + ".cpp"
                                with open(cpp_path, 'w') as f:
                                    f.write(cpp_code)
                                print(f"  -> Generated {cpp_path}")
                            except Exception as e:
                                print(f"  -> Transpilation failed: {e}")
                                
            time.sleep(1.0)
        except KeyboardInterrupt:
            print("\nWatcher stopped.")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1.0)

if __name__ == "__main__":
    dir_to_watch = sys.argv[1] if len(sys.argv) > 1 else "."
    run_watcher(dir_to_watch)
