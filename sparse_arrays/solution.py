"""Sparse Arrays: count each distinct string once, then look up queries."""

from collections import Counter


def matchingStrings(stringList, queries):
    frequency = Counter(stringList)
    return [frequency[query] for query in queries]


if __name__ == "__main__":
    n = int(input())
    strings = [input().strip() for _ in range(n)]
    q = int(input())
    queries = [input().strip() for _ in range(q)]
    for answer in matchingStrings(strings, queries):
        print(answer)
