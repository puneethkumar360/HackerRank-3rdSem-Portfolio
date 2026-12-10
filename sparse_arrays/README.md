# Sparse Arrays

[Official challenge](https://www.hackerrank.com/challenges/sparse-arrays/problem)

## Task

For every query string, return its exact occurrence count in the input strings, in query order.

## Approach

Build a frequency dictionary with Counter, then look up each query. Missing strings have count zero.

## Why it works

After counting, each dictionary value equals the number of matching input entries; each lookup therefore supplies the required count.

## Complexity

Expected O(N+Q) time for bounded-length strings. O(U) dictionary entries, or O(U+Q) including answers, where U is the distinct input count. Variable string lengths add hashing/comparison and key-character costs.

## Check

For strings aba, baba, aba, xzxb and queries aba, xzxb, ab, return [2,1,0].

Run `python3 solution.py` with challenge-format standard input. Local correctness tests are in `../tests/test_solutions.py`; all five mandatory platform submissions are accepted.
