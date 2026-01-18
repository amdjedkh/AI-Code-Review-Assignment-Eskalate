# AI Code Review Assignment (Python)

## Candidate
- Name: Amdjed Mohammed Said Khelifi
- Approximate time spent: 70 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- The function divides by len(orders) which means all orders, but it only sums non-cancelled orders. which is basically not the right average because when there are cancelled orders it will become too small.
- If order is empty, we have count = 0, so total divided count causes an error (zero division error).

### Edge cases & risks
- If amount has a type rather than a number for example string (fifteen), it can crash.
- If an order has missed keys like it has no amount or status, it will raise a KeyError.
- If all orders cancelled the function returns 0 however it is undefined.

### Code quality / design issues
- The code assumes the input is always correct and does not check for errors or bad data.
- The code does not say what should happen if there are no valid orders (for example, when the list is empty or all orders are cancelled).
- There are no comments to explain important decisions in the code.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Fixed the average calculation by dividing by the number of valid (non-cancelled) orders, not the total number of orders.
- Prevented division by zero when there are no valid orders (empty list or all cancelled) by returning 0.0.
- Added defensive checks to avoid crashes when status or amount keys are missing.
- Ensured amount is numeric before adding it to the total (skip invalid values).

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Empty input list: should not crash; should return 0.0.

- All orders cancelled: should return 0.0 and not divide by zero.

- Mix of cancelled and non-cancelled orders: cancelled orders must not affect the result; average should use only valid orders.

- Single valid order: average should equal that order’s amount.

- Missing keys: order should be skipped safely.

- Invalid amount types (like "fifteen", None): should be skipped safely (no TypeError).

- Amount edge values (0, negative, large numbers): function should still compute correctly and remain stable.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- It is inaccurate: the code sums non-cancelled orders but divides by the total number of orders, so the average can be wrong.

- It ignores the division-by-zero risk when the order list is empty.

- It does not mention what happens when all orders are cancelled (no valid orders).

- It assumes perfect input and does not mention missing keys or non-numeric amounts that can crash the function.

### Rewritten explanation
- This function calculates the average order value by considering only valid, non-cancelled orders. It safely ignores cancelled orders and any orders with missing or invalid data, then divides the total amount by the number of valid orders. If no valid orders exist, the function returns 0.0 to avoid division by zero.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code produces incorrect average values when cancelled orders exist and can fail on empty input. These issues must be fixed before approval.
- Confidence & unknowns: High confidence in the identified issues. Business rules for handling cases with no valid orders should be clarified.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- The validation logic is too weak. For example, strings like "@", "name@", "@gmail.com", or "a@@2@.com" are counted as valid emails even though they are not.
- The function assumes all items are strings. For example, if the list contains None or a number like 123, the check "@" in email can cause an error or unexpected behavior.

### Edge cases & risks
- If the input contains unusual types (example: dictionaries, lists), the function may fail or behave in unexpected ways.
- The function does not clearly define what to do with borderline cases like "user@domain" (no dot) or "user@domain." (ends with a dot). Different systems may treat these differently.

### Code quality / design issues
- The meaning of “valid” is not documented, so it is unclear what formats should be accepted or rejected.
- There are no comments, examples, or tests to clarify expected input formats or expected outputs.
- The function assumes all elements in the input list are strings, which reduces robustness and makes the function unsafe for real data.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Add defensive checks to skip non-string items to prevent runtime errors.

- Trim leading/trailing whitespace and reject emails that contain spaces.

- Require exactly one @ and ensure both the local part and domain part are non-empty.

- Enforce a simple “looks like abc@def.ghi” rule by requiring a dot in the domain and rejecting domains that start or end with a dot.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Typical valid emails: ["abc@def.ghi", "user@domain.com"] to confirm correct counting.

- Missing parts: ["@", "name@", "@gmail.com"] should not be counted.

- Missing domain dot: ["abc@def", "user@domain"] should not be counted under the abc@def.ghi rule.

- Domain dot in wrong place: ["user@domain.", "user@.com"] should not be counted.

- Multiple @: ["a@@b.com", "a@b@c.com"] should not be counted.

- Whitespace: [" user@example.com ", "user @example.com"] to confirm trimming works and internal spaces are rejected.

- Mixed types: ["a@b.com", None, 123, [], {}] to ensure the function does not crash and only counts valid strings.

- Empty list: [] should return 0.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- It is misleading: the original code does not truly validate emails; it only checks for the presence of "@", so many invalid strings are counted.

- It is not fully safe: the original code can crash with a TypeError if list items are not strings.

- It does not mention common invalid formats (multiple @, missing local/domain, missing dot in domain).

### Rewritten explanation
- This function counts how many items in the list look like valid email addresses using a simple rule. It skips non-string values, trims extra spaces, and requires exactly one @ with text on both sides and a dot in the domain (for example abc@def.ghi). It returns the number of emails that meet these conditions.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original implementation is not reliable because it counts many invalid strings as valid emails and can crash on non-string inputs. It also does not enforce a basic domain structure like abc@def.ghi, which is often expected for “valid email” checks.
- Confidence & unknowns: High confidence in the identified issues. The main unknown is how strict the assignment expects validation to be. The proposed checks are a reasonable middle ground: simple, readable, and much more correct than the original.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- The code sums only non-None values, but divides by len(values) (all values). This makes the average too small when the list contains None.
- If values is empty, len(values) == 0, so total / count will crash.
- Can crash on non-numeric values: float(v) will raise an error if v is "abc", "", or another non-numeric type.

### Edge cases & risks
- converting everything with float() may hide bad input instead of making problems clear.
- strings like "12.5" work, but "", "NaN", "inf", or objects can produce exceptions or non-useful results (NaN can poison the average).

### Code quality / design issues
- The meaning of “valid” is not fully defined (only checks None, but does not define what to do with non-numeric values).

- No clear rule for “no valid measurements” (empty list or all values invalid).

- No documentation, comments or examples to communicate expected input and output.

- Uses count = len(values) even though count should represent valid measurements, which hurts readability and correctness.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only valid measurements (non-None and numeric) and divide by that count.
- Prevent division by zero by returning 0.0 when there are no valid measurements.
- Skip values that cannot be converted to a finite number.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Empty input: [] should not crash; should return 0.0.

- No missing values: [1, 2, 3] should return 2.0.

- Some missing values: [1, None, 3] should average only valid values → 2.0.

- All missing: [None, None] should return 0.0 (or whatever rule is defined) and not crash.

- Numeric strings: ["1.5", "2.5"] should work and return 2.0.

- Non-numeric values: ["x", 2] should skip "x" and return 2.0.

- Special floats: [1, float("nan"), 3] should not return NaN if you choose to skip non-finite values.

- Large values: confirm no overflow issues in typical ranges and correct float handling.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- It is inaccurate: the function ignores None in the sum but still divides by the total length, so it does not correctly average “remaining values”.
- It does not mention division-by-zero risk on empty input.
- It claims “ensures an accurate average”, but the denominator bug breaks accuracy.

### Rewritten explanation
- This function computes the average of valid measurements by ignoring missing values (None) and values that cannot be converted to numbers. It adds only valid numeric measurements and counts how many valid values are included. The average is calculated by dividing the total by the number of valid measurements, and if no valid measurements exist, the function returns 0.0.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code gives incorrect averages when None values exist, can crash on empty input, and can fail on non-numeric values. These are correctness and robustness issues that must be fixed before approval.
- Confidence & unknowns: High confidence in the identified bugs and fixes. The only unknown is the desired business rule for “no valid measurements” (return 0.0 vs None vs raising an error), and whether NaN/Infinity should be accepted or ignored.
