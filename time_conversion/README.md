# Time Conversion

[Official challenge](https://www.hackerrank.com/challenges/time-conversion/problem)

## Task

Convert a valid fixed-length 12-hour time string to 24-hour format.

## Approach

Reduce the hour modulo 12, add 12 for PM, and preserve the minute/second portion.

## Why it works

Modulo maps 12 AM to 0 and 12 PM to 0 before the PM adjustment restores noon to 12; other hours map directly.

## Complexity

O(1) time and space because input and output lengths are fixed.

## Check

07:05:45PM becomes 19:05:45. Midnight becomes 00:00:00; noon stays 12:00:00.

Run `python3 solution.py` with challenge-format standard input. Local correctness tests are in `../tests/test_solutions.py`; all five mandatory platform submissions are accepted.
