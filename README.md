# HackerRank 3rd Semester Portfolio

Prepared for Puneeth Kumar V. Python 3 solutions for all five mandatory problems, with local verification and complexity notes.

**Verified on 10 December 2026:** all five mandatory problems accepted on HackerRank; 75/75 available points. A 3-star C++ badge is publicly visible on the profile (70 C++ track points).

## Portfolio links

- [Public HackerRank profile](https://www.hackerrank.com/profile/puneeth360720)
- [GitHub repository](https://github.com/puneethkumar360/HackerRank-3rdSem-Portfolio)
- The five required solutions use Python 3. Additional C++ practice in `badge_practice/` earned the allowed 3-star language badge.

## Accepted submissions

| Problem | Result | Points | Submission |
| --- | --- | --- | --- |
| Diagonal Difference | Accepted | 10 | [View result](https://www.hackerrank.com/challenges/diagonal-difference/submissions/code/488459272) |
| Dynamic Array | Accepted | 15 | [View result](https://www.hackerrank.com/challenges/dynamic-array/submissions/code/488459302) |
| Time Conversion | Accepted | 15 | [View result](https://www.hackerrank.com/challenges/time-conversion/submissions/code/488459357) |
| Compare the Triplets | Accepted | 10 | [View result](https://www.hackerrank.com/challenges/compare-the-triplets/submissions/code/488459395) |
| Sparse Arrays | Accepted | 25 | [View result](https://www.hackerrank.com/challenges/sparse-arrays/submissions/code/488459445) |

![Five mandatory challenges accepted](evidence/Activity_8_Five_Accepted.png)

![Public three-star C++ badge](evidence/Activity_8_Public_Three_Star_Badge.png)

## Problems and analysis

| Problem | Approach | Time | Auxiliary space |
| --- | --- | --- | --- |
| [Diagonal Difference](https://www.hackerrank.com/challenges/diagonal-difference/problem) | Add only primary and secondary diagonal cells | O(N) | O(1), excluding input matrix |
| [Dynamic Array](https://www.hackerrank.com/challenges/dynamic-array/problem) | N sequences, XOR indexing, amortized append | O(N+Q) amortized | O(N+A+R), hence O(N+Q) worst case |
| [Time Conversion](https://www.hackerrank.com/challenges/time-conversion/problem) | Modulo-12 hour plus PM adjustment | O(1) | O(1) for fixed-size strings |
| [Compare the Triplets](https://www.hackerrank.com/challenges/compare-the-triplets/problem) | Compare each of three corresponding ratings | O(1) | O(1) |
| [Sparse Arrays](https://www.hackerrank.com/challenges/sparse-arrays/problem) | Frequency dictionary then query lookups | O(N+Q) expected under bounded string length | O(U+Q) including returned answers |

Dynamic Array notation: A is the number of appended elements; R is the number of type-2 answers, both at most Q. Stored sequence elements must be counted: the sheet's O(N) space target omits them. Python append is amortized O(1).

Sparse Arrays notation: U is the distinct input string count. Excluding returned results, the dictionary uses O(U) auxiliary entries, at most O(N). Python dictionary operations have expected, not guaranteed worst-case, constant cost. If string lengths are unbounded, hashing/comparison includes the total characters processed; dictionary storage includes distinct key characters. Input parsing storage is excluded from the function-level auxiliary-space table.

Each problem folder contains `solution.py` and a short problem/approach note. These are explanations in our own words; the linked platform statement controls input constraints.

## Run locally

```sh
python3 tests/test_solutions.py
python3 diagonal_difference/solution.py < sample_input.txt
```

The standalone scripts read standard input and print answers. For HackerRank's function-based editors, retain its supplied wrapper and paste the named function plus any import it uses (Sparse Arrays needs `from collections import Counter`). Function names: `diagonalDifference`, `dynamicArray`, `timeConversion`, `compareTriplets`, `matchingStrings`. Do not paste a second main block into a platform wrapper.

## Evidence and reproducibility

The screenshots above were captured directly from the HackerRank website. The badge capture uses a signed-out incognito browser, confirming public visibility. Source code, individual approach notes and complexity analysis are included. Run `python3 tests/test_solutions.py` for the local verification suite; GitHub Actions also runs it on pushes.

The C++ badge practice covers variable-length arrays, reversing an array, functions, pointer updates, and typed input/output. Each source has its own main function and can be compiled with `g++ -std=c++11 source.cpp -o solution`.

Prepared with coding assistance. Review the algorithms and their trade-offs so you can explain the submission.

## Submission report

[Two-page submission report](Activity_8_Report.pdf) includes live repository/profile links, all five accepted submission links, complexity analysis, a 200-word reflection and real platform screenshots. The reflection is also available as [plain text](Reflection.txt).

[Successful GitHub Actions verification](https://github.com/puneethkumar360/HackerRank-3rdSem-Portfolio/actions/runs/48519158678).
