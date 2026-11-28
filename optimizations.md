# Optimizations

## Implemented
<!-- Describe any improvement to speed, memory use, reliability, clarity, or usability. Include a before-and-after measurement if you have one; do not invent measurements. -->

- In `net`, I keep the IDs I've already seen in a `set` instead of a list. A list has to scan every item on each check, so it gets slower as the input grows. A set checks an ID instantly, so `net` does one pass over the events.
- I didn't measure the speed difference, so I'm not claiming any numbers.

## Considered but not implemented
<!-- Describe other options and why you did not implement them within the evaluation scope. -->
- Sorting the events and comparing neighbours to find duplicates. It's slower (extra sorting), and it changes the order of the input for no reason.

## Future improvements
<!-- List the next improvements you would make with more time, data, or production infrastructure. -->
- Add a check that the same ID doesn't come with different amounts (the README says this won't happen, but real data might).
