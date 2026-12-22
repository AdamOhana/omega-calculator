# omega-calculator

A python command-line calculator.

## Supported Operators

| Operation | Symbol | Syntax | Precedence | Type |
|:---|:---:|:---:|:---:|:---|
| Addition | `+` | `X + Y` | 1 | Binary |
| Subtraction | `-` | `X - Y` | 1 | Binary |
| Minus|`-`|`-X`|1| Unary (Prefix)|
| Multiplication | `*` | `X * Y` | 2 | Binary |
| Division | `/` | `X / Y` | 2 | Binary |
| Exponentiation | `^` | `X ^ Y` | 3 | Binary |
| Modulo | `%` | `X % Y` | 4 | Binary |
| Maximum | `$` | `X $ Y` | 5 | Binary |
| Minimum | `&` | `X & Y` | 5 | Binary |
| Average | `@` | `X @ Y` | 5 | Binary |
| Negation | `~` | `~X` | 6 | Unary (Prefix) |
| Factorial | `!` | `X!` | 6 | Unary (Postfix) |
| Sum|`#`|`X#`|6| Unary (Postfix)|
| Sign Minus|`-`|`operator - X`|bound to operand| Unary (Prefix)|

## Limitations

- Factorial is only supported for non-negative integers.
- Division by zero is not allowed.
- Due to the tasks requirements, floating point precision errors are NOT rounded.
  Do note when using operators that require integer behavior
- Extremely large calculations may result in an overflow error.

## General Architecture
Input → Parser → Validator → Infix to Postfix → Postfix evaluation → Result

## Usage

Run the calculator (run main.py):

```bash
python main.py
```

## Requirements

- Python 3.14 or higher

