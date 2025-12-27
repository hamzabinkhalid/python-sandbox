
# Retention Log

Rule: keep entries short (3–10 bullets). This log is for future retrieval.

---

## YYYY-MM-DD — Topic (course section)
### Recall (no notes)
- Concept:
- Purpose:
- When to use:
- Pitfalls:
- Tiny example:

### Wrap-up
- What clicked:
- What confused me:
- One rule to remember:

### Next review
- Day+1:
- Day+7:


## 2025-12-25 — Magic Methods (Python OOP course, Chapter 3)

### Recall (no notes)
- Magic methods are special `__dunder__` methods Python calls implicitly to implement built-in behavior (printing, comparisons, attribute access, callable objects).
- `__str__` is user-friendly output; `__repr__` is developer/debug output (ideally unambiguous).
- `==` uses `__eq__`; ordering/sorting relies on methods like `__lt__` (and friends).
- Pitfall: for unsupported comparisons, return `NotImplemented` rather than raising or returning False incorrectly.
- Attribute access:
  - `__getattr__` is fallback for missing attributes.
  - `__getattribute__` intercepts *every* access (easy to cause recursion if careless).
- `__call__` lets an instance behave like a function.

### Wrap-up
- What clicked: dunder methods are just “hooks” Python calls automatically.
- What confused me: attribute access methods can cause recursion if implemented wrongly.
- One rule to remember: return `NotImplemented` when `other` is a different type.

### Next review
- Day+1: rewrite `__str__` vs `__repr__`, implement `__eq__` + `NotImplemented` again from memory
- Day+7: rebuild the class from scratch and add a new dunder (e.g. `__hash__` or `__len__`)
