# AI-assisted debugging example

## Input code

```python
def average(values):
    return sum(values) / len(values)
```

Problem: an empty list raises ZeroDivisionError. For this example, define the expected result for an empty list as 0.

## Suggested correction

```python
def average(values):
    return sum(values) / len(values) if values else 0
```

## Test cases

- `average([2, 4, 6])` should return 4.0.
- `average([])` should return 0.

The zero result is a task-specific convention, not the mathematical mean of an empty set. In other applications, raising an exception may be preferable.
