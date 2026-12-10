# Dynamic Array

[Official challenge](https://www.hackerrank.com/challenges/dynamic-array/problem)

## Task

Maintain N sequences. Append values or read a value according to XOR-based routing and the most recent answer.

## Approach

Start with N empty Python lists and last_answer = 0. Route every query to (x XOR last_answer) modulo N. Append for type 1; for type 2, read y modulo the selected sequence length, update last_answer, and collect it.

## Why it works

Each query uses the current last_answer and performs exactly the defined update, so induction over the query sequence preserves all lists and output answers.

## Complexity

O(N+Q) amortized time; O(N+A+R) space, where A counts appends and R returned answers. Worst case O(N+Q), including stored elements. Valid type-2 queries never target an empty list.

## Check

The standard five-query example with N=2 returns 7 and 3.

Run `python3 solution.py` with challenge-format standard input. Local correctness tests are in `../tests/test_solutions.py`; all five mandatory platform submissions are accepted.
