# Week 3 Assignment: Grade Reporter & Bug Hunt

## Files

- `grade_reporter.py` loops through the five scores, assigns a grade, counts passes and failures, and calculates the average.
- `bug_hunt.py` fixes the three bugs and prints the sum of the integers from 1 through 5.
- `README.md` explains the assignment files and the silent logic bug.

The hardest bug to spot was the loop condition that used `count < 5`. It did not cause an error, but it left out 5 and produced 10 instead of the required 15. Comparing the program's answer with the expected result showed that the loop stopped too early.
