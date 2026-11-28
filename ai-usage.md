# AI Tool Use

<!-- State either “No AI tools used” or list the tools and the parts of the work they assisted with.

For each use, describe what you asked for, what you accepted or changed, and how you verified the result. Do not paste private data or secrets into AI tools. You are responsible for understanding and defending all submitted code. -->
Tool used: Claude (Anthropic chat).

- Understanding the data: Claude explained what `data.jsonl` and the tests
  mean. I checked it against `test_contract.py` and by running the tests.
- Regression tests: Claude explained what they are and gave one example.
  I wrote my own tests in `test_regression.py` and ran them.
- Docs: Claude drafted approach.md, challenges.md and optimizations.md from
  what I told it. I edited them and checked the facts.
- `state` fix: I gave my own rules. Claude pointed out the missing case
  (refund greater than capture) and that "invalid" must be checked first.
  I wrote the function myself and Claude reviewed it.

Verification: I ran `python -m unittest` myself. 16 of 20 net tests failed
before my fix, and all 20 pass after it.
