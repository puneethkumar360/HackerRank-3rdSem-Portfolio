# Diagonal Difference

[Official challenge](https://www.hackerrank.com/challenges/diagonal-difference/problem)

## Task

Given a square matrix, return the absolute difference of the sums of its two diagonals.

## Approach

Visit each row once and update a signed difference using only its two diagonal cells. The shared centre of an odd-sized matrix cancels out.

## Why it works

The loop accumulates the primary-diagonal sum minus the secondary-diagonal sum; taking its absolute value gives the requested result.

## Complexity

O(N) time, O(1) auxiliary space. Reading the full matrix in the standalone wrapper takes O(N squared) time and storage.

## Check

The 3 by 3 sample returns 15; any 1 by 1 matrix returns 0.

Run `python3 solution.py` with challenge-format standard input. Local correctness tests are in `../tests/test_solutions.py`; all five mandatory platform submissions are accepted.
