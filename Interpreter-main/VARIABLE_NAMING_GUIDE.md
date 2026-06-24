# Variable Naming and Declaration Guide

## Overview

This guide explains how to declare and name variables in the Q language, used by this custom interpreter.

---

## Variable Declaration Syntax

### Basic Format

```
<TYPE> <VARIABLE_NAME>
```

Variables are declared by specifying the type followed by the variable name. Each declaration should be on its own line.

---

## Supported Data Types

### 1. **num** (Numeric/Double)

- Represents floating-point numbers
- Default value: `0.0`
- Usage:

```
num x
num temperature
num pi
```

### 2. **str** (String)

- Represents text/character sequences
- Default value: `""` (empty string)
- Usage:

```
str name
str message
str input_data
```

### 3. **bool** (Boolean)

- Represents true/false values
- Default value: `False`
- Usage:

```
bool is_valid
bool flag
bool condition
```

### 4. **arr** (Array)

- Represents a collection of numeric values
- Default value: `None` (empty array/list)
- Supports methods like `.push()` and `.at()`
- Usage:

```
arr numbers
arr temperatures
arr values
```

### 5. **map** (Map/Dictionary)

- Represents key-value pairs
- Default value: `None` (empty map)
- Usage:

```
map data
map student_grades
```

### 6. **set** (Set)

- Represents a collection of unique values
- Default value: `None` (empty set)
- Usage:

```
set unique_values
set tags
```

### 7. **queue** (Queue)

- Represents a FIFO (First-In-First-Out) collection
- Default value: `None` (empty queue)
- Usage:

```
queue tasks
queue message_queue
```

### 8. **stack** (Stack)

- Represents a LIFO (Last-In-First-Out) collection
- Default value: `None` (empty stack)
- Usage:

```
stack call_stack
stack undo_stack
```

---

## Variable Naming Conventions

### Rules for Valid Variable Names

1. **Alphanumeric characters**: Use letters (a-z, A-Z) and digits (0-9)
2. **Underscore allowed**: You can use underscores (\_) in names
3. **Start with letter or underscore**: Variable names must begin with a letter or underscore
4. **Case-sensitive**: `myVar` and `myvar` are different variables
5. **No spaces**: Variable names cannot contain spaces
6. **No special characters**: Cannot use symbols like `@`, `#`, `$`, `%`, etc.

### Valid Examples

```
num count
num _count
num count2
str user_name
arr student_scores
bool isValidInput
map data_dictionary
```

### Invalid Examples

```
num 2count        // Starts with number
str user-name     // Contains hyphen
arr @values       // Contains special character
bool is valid     // Contains space
num count.value   // Contains period (reserved for methods)
```

---

## Declaration Examples by Type

### Numeric Variables

```
num age
num height
num temperature
num _internal_value
```

### String Variables

```
str name
str address
str _username
str phone_number
```

### Boolean Variables

```
bool is_active
bool _flag
bool isValidated
bool condition
```

### Array Variables

```
arr scores
arr _values
arr temperatures
arr student_list
```

### Collection Variables

```
map users
set unique_ids
queue pending_tasks
stack execution_stack
```

---

## Multiple Declarations

Each variable must be declared separately:

```
num x
num y
num z
```

**NOT:**

```
num x, y, z  // This syntax is not supported
```

---

## Initialization and Assignment

### Default Initialization

When a variable is declared, it is automatically initialized with a default value:

- `num` → `0.0`
- `str` → `""` (empty string)
- `bool` → `False`
- `arr`, `map`, `set`, `queue`, `stack` → `None` (empty)

### Explicit Assignment

After declaration, assign values using the assignment operator (`=`):

```
num x
x = 42.5

str name
name = "John"

bool is_valid
is_valid = True

arr numbers
numbers.push(10)
numbers.push(20)
```

---

## Function Parameters

Variables declared as function parameters follow the same naming rules:

```
fn calculate num (num a, num b) start
    // 'a' and 'b' are variable names with 'num' type
    return a + b
end
```

---

## Input Variables

Variables that receive input from users:

```
num age
in age           // Reads numeric input into 'age'

str name
in name          // Reads string input into 'name'
```

---

## Best Practices

1. **Use Descriptive Names**: Choose names that clearly describe the variable's purpose

   ```
   // Good
   num student_average
   str user_email

   // Avoid
   num x
   str s
   ```

2. **Use Consistent Naming Conventions**:
   - `snake_case` for multi-word variables: `user_name`, `total_score`
   - Avoid `camelCase` unless preferred by your coding style

3. **Avoid Single-Letter Names**: Except in mathematical contexts

   ```
   // Good
   for i of range(10) start
       // Loop counter 'i' is acceptable
   end

   // Better for other cases
   num total_sum
   ```

4. **Declare Near Usage**: Declare variables close to where they're used for better code organization

5. **Use Meaningful Boolean Names**: Start with `is_`, `has_`, `can_`, or `should_`
   ```
   bool is_valid
   bool has_permission
   bool can_execute
   ```

---

## Common Patterns

### Example 1: Reading and Processing Numeric Input

```
num n
num total
num value

in n
for i of range(n) start
    in value
    total = total + value
end
outl total
```

### Example 2: String Processing

```
str user_name
str greeting

in user_name
greeting = "Hello, " + user_name
outl greeting
```

### Example 3: Array Operations

```
arr numbers
num size
num sum

in size
for i of range(size) start
    num temp
    in temp
    numbers.push(temp)
end
```

### Example 4: Boolean Flags

```
bool is_running
bool should_continue

is_running = True
while is_running start
    should_continue = True
    // ... code ...
end
```

---

## Scope Considerations

- Variables declared inside a function are local to that function
- Variables declared at the main scope are accessible throughout the program
- Function parameters create local variables within the function scope

```
fn process_data num (num input) start
    num local_var   // Local to this function
    local_var = input * 2
    return local_var
end

fn main none () start
    num global_num   // Accessible in main scope
    global_num = process_data(5)
end
```

---

## Summary

| Aspect              | Details                                                                 |
| ------------------- | ----------------------------------------------------------------------- |
| **Syntax**          | `<TYPE> <VARIABLE_NAME>`                                                |
| **Naming Rules**    | Alphanumeric + underscore, start with letter/underscore, case-sensitive |
| **Supported Types** | num, str, bool, arr, map, set, queue, stack                             |
| **Default Values**  | num→0.0, str→"", bool→False, collections→None                           |
| **Multiple Vars**   | Must declare separately, one per line                                   |
| **Assignment**      | Use `=` operator after declaration                                      |
