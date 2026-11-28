# Approach

## Problem understood
<!-- In your own words, describe the user problem and the behavior that needs to change. -->
1. The merchant can receive duplicate notification for the same event. So the events should get summed only once so the total doesnt get inflated.
2. Given the captured amount and the total refunded (in paise),
and we need to return "captured", "partial", "refunded" or "invalid".

## Codebase map
<!-- List the files or modules you inspected and explain how data moves through the application. -->
1. Workflows.py - It has 3 Functions 
    1. net() - this return the net of caputured and refunded amount
    2. state - 
    3. match -

## Plan
<!-- Describe the implementation steps and why you chose them. Include important alternatives you considered. --> 
1. Remove duploicates by event id not by amounnt as two different ids can have same outputs. 
    for example- 
    - a:121,b:121 >> 242 as total
    - a:1000,a:1000 >> 1000 as total duplicates removed (same for the refunds) 
2. For `state`, the order of the checks matters. I check "invalid" first
    (refund below 0 or above the capture), otherwise a value like -2 or 115 would
    end up as "partial" or "refunded". After that: 0 refund is "captured",
    refund equal to capture is "refunded", and everything else is "partial".

    So after changes the outputs would be-
    - capture = 100,refund = 101 >> `invalid`
    - capture = 101,refund = 101 >> `refunded`
    - capture = 101,refund = -1 >> `invalid`
    - capture = 101,refund = 1 >> `partial`
    - capture = 101,refund = 0 >> `captured`
    
    


## Implementation summary
<!-- Link each change to its GitHub issue, commit, or PR file. Explain how the pieces fit together. -->
1. to remove duplicates from net, I looped ove the event and saved the first occurence in a set and checked over that set that whether the event as occured previously or not, if not then add the amount(as refund has negative amount so no need to check for if the event is for the refund or capture) in total else pass.
2. I added a if elif chain to impliment for the required output

## Verification
<!-- List commands run, tests added or changed, and observed results. Include screenshots or sample output where useful. -->

Commands:
- python -m unittest -v 2>&1 | findstr "test_net"
- python -m unittest test_contract.ContractTests.test_net_01
- python -m unittest test_regression -v

Before my fix (original `net`):
- 4 of 20 net tests in test_contract.py passed, 16 failed.
- Example: test_net_01 gave `AssertionError: 2000 != 1000`.
  Input was ('c',1001), ('c',1001), ('r',-1), ('r',-1). The duplicates
  were counted twice (1001 + 1001 - 1 - 1 = 2000).

Before my fix (original `state`):
- 33 of 60 state tests in test_contract.py passed, 27 failed.
- Example: test_state_01 gave `AssertionError: 'refunded' != 'partial`.

After my fix:
- All 20 net tests in test_contract.py pass.
- Regression tests added: test_regression.py (class NetRegressionTests), 2 tests, both pass:
  - test_duplicate_counted_once: [("a",100),("a",100)] gives 100 (a repeated
    capture is counted once).
  - test_duplicate_refund_once: [("a",101),("b",-1),("b",-1)] gives 100 (a
    repeated refund is subtracted once).
  Run with: python -m unittest test_regression -v
  - after fixing the state function i still

