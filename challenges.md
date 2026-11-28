# Challenges

<!-- This file is compulsory. Write a truthful account of the work, including places where you got stuck. A challenge can be a confusing data shape, a bug that was hard to reproduce, an unfamiliar library, or an approach that did not work. -->
- What happened? I didn't get what was inside `data.jsonl`. Every line had pairs like `["c", 1000]` and `["r", -1]`. I thought `c` meant charge, `r` meant refund, and the number was some person's ID.
- What did I try first? I just guessed from the letters and numbers. That left me confused about what to add and what to skip.
- How did I find the cause? I read the Issue 1 text in the README, then opened `test_contract.py`. The tests call `workflows.net(...)` with pairs like `('c', 1001), ('c', 1001), ('r', -1), ('r', -1)` and expect 1000. That's when I saw that `c` and `r` are just event IDs, and the number is the amount in paise, negative for a refund.
- What change fixed it? Once I understood that, the rule was easy: add an amount only the first time an event ID shows up, and skip repeats.
- What would I do differently next time? Read the test file first. The expected outputs explain the data much faster than guessing

## Challenge 1
<!-- - What happened?
- What did you try first, and what did you observe?
- How did you find the cause?
- What change resolved it?
- What would you do differently next time? -->
- What happened? `python3 -m unittest` didn't work on my laptop. When I ran the tests with `python`, the output was over 2500 lines and I couldn't find my results.
- What did I try? I used `python` instead of `python3`, and saved the output to a file.
- How did I find the cause? Most of those lines were long error messages from the 244 tests that are meant to fail at the start, not from `net`.
- What fixed it? I filtered the output with `python -m unittest -v 2>&1 | findstr "test_net"`. To see one error properly, I ran a single test: `python -m unittest test_contract.ContractTests.test_net_01`.
- What would I do differently next time? Filter the output from the start, and check the baseline numbers in `STUDENT-START.md` first.

## Other challenges
<!-- Add a section for each significant obstacle. If you had no major blockers, explain what you checked to confirm the work was straightforward. -->
- `state` had no major blockers.