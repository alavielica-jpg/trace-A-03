# Four bugs in judge.py

## Bug 1 — split_line()
**Reason**: The function checks only the first field (fields[0]) for an empty string. However, the docstring requires checking all five fields. Any empty field should make the line invalid.

**Fix**:
```python
if any(field == '' for field in fields):
    return None
return fields
```

## Bug 2 — hour_of()
**Reason**: time_text[:2] extracts the first two characters. This works for "07:14:22" but fails for "7:14:22" because the extracted string becomes "7:", which cannot be converted to an integer, and it will cause ValueError.

**Fix**:
```python
return int(time_text.split(':')[0])
```

## Bug 3 — top()
**Reason**: Python list indexing starts at zero. Using items[1:k + 1] skips the first (most frequent) item and returns the wrong results.

**Fix**:
```python
return items[:k]
```

## Bug 4 — busiest()
**Reason**: The condition >= replaces the current best hour even when another hour has the same number of requests. The docstring requires choosing the smaller hour in case of a tie.

**Fix:**
```python
if best is None or hours[h] > hours[best]:
    best = h
```