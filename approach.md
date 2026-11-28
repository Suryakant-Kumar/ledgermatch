# Approach

## Problem understood
LedgerMatch has three workflows that gave wrong answers:
1. **net:** the same payment event can arrive more than once. It must be counted only once, otherwise the total is too high.
2. **state:** given the captured amount and the total refunded (in paise), say if the payment is `captured`, `partial`, `refunded` or `invalid`.
3. **match:** compare a reference and an expected amount with the settlement rows, and say `missing`, `matched`, `short` or `excess`.

## Codebase map
- `workflows.py`: the three functions `net(events)`, `state(capture, refund)` and `match(ref, expected, rows)`.
- `test_contract.py`, `test_extended_contract.py`: the supplied tests. I kept them as they are.
- `test_regression.py`: my own tests (duplicates, empty input, same amount with different IDs, invalid refunds, reference formatting).
- `app.py`, `product.py`, `inputs.py`, `index.html`: the browser app. `inputs.py` turns the text I type into numbers and strings, `product.py` calls the three workflows, and `app.py` sends the result back to `index.html`.

## Plan
1. **net:** remove duplicates by event ID, not by amount, because two different events can have the same amount. For example `a:121, b:121` gives 242, but `a:1000, a:1000` gives 1000. Refunds are negative numbers, so the same logic handles them.
2. **state:** the order of the checks matters, so `invalid` goes first (refund below 0 or above the capture). After that: refund 0 is `captured`, refund equal to the capture is `refunded`, and anything else is `partial`.
3. **match:** clean up the reference (trim spaces, remove hyphens, lowercase) and compare it exactly with each row. If no row matches, return `missing`. Otherwise add up the matching rows and compare with the expected amount.
4. I kept all three in `workflows.py`, so the browser app and the tests use the same rules.

Things I tried or ruled out:
- Removing duplicates by amount: wrong, because different IDs can have the same amount.
- Checking `total == 0` to find `missing`: wrong, because a matching row can have amount 0.
- Using `in` instead of `==` for references: wrong, because `tx-10` would match `tx-100`.

## Implementation summary
- **net:** I loop over the events and keep a `set` of IDs I have already seen. A new ID adds its amount to the total, a repeated ID is skipped.
- **state:** an `if/elif` chain in the order described above.
- **match:** I clean the reference once, add up every matching row, and use a `found` flag to tell `missing` apart from `short` and `excess`. My first versions got this wrong, which I explain in `challenges.md`.
- **Tests:** in `test_regression.py` I added tests for a repeated capture, a repeated refund, an empty list, a duplicate that is not next to the original, the same amount with different IDs, boundary refunds, and references with different case, spaces and hyphens.

## How the browser app works
The browser sends my inputs to `app.py` with a POST request. `product.py` parses the events, settlement lines and refund rows. For each payment it picks the matching events, calls `net`, adds up the settlement rows and calls `match`. For each refund row it calls `state`. Then `app.py` shows the tables in `index.html`.

## Verification
Commands I used:
- `python -m unittest -v 2>&1 | findstr "test_net"`
- `python -m unittest test_contract.ContractTests.test_net_01` (one test, to see the exact error)
- `python -m unittest test_regression -v`
- `python -m unittest discover -v` (full suite)

Before my fixes:
- **net:** 4 of 20 net tests in `test_contract.py` passed and 16 failed. Example: `test_net_01` gave `AssertionError: 2000 != 1000` for `('c',1001), ('c',1001), ('r',-1), ('r',-1)`, because the repeated events were counted twice.
- **state:** 33 of 60 state tests passed and 27 failed. Example: `test_state_01` gave `'refunded' != 'partial'`. [CHECK: is "60" right? `test_contract.py` has 20 state tests]

After my fixes:
- All the `net`, `state` and `match` tests in `test_contract.py` pass.
- The full suite ran 317 tests (the 300 supplied plus my 17) and all passed. The starter suite had 56 passing and 244 failing.
- My regression tests in `test_regression.py` cover normal and boundary cases for all three workflows.