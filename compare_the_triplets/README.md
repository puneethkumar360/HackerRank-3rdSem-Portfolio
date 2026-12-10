# Compare the Triplets

[Official challenge](https://www.hackerrank.com/challenges/compare-the-triplets/problem)

## Task

Compare exactly three corresponding ratings and award one point to the larger rating; ties award none.

## Approach

Use two counters and compare each pair once. Return the first person's score, then the second person's score.

## Why it works

Each position contributes exactly the point specified by its comparison, and counters accumulate all three positions.

## Complexity

O(1) time and space for three ratings. Generalising to K ratings gives O(K) time.

## Check

Ratings [5,6,7] and [3,6,10] return [1,1]; equal triplets return [0,0].

Run `python3 solution.py` with challenge-format standard input. Local correctness tests are in `../tests/test_solutions.py`; all five mandatory platform submissions are accepted.
