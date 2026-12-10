"""Dynamic Array: O(n+q) amortized time; O(n+a+r) space.

a = appended elements, r = returned answers. Worst case O(n+q) space.
"""


def dynamicArray(n, queries):
    sequences = [[] for _ in range(n)]
    last_answer = 0
    answers = []
    for kind, x, y in queries:
        index = (x ^ last_answer) % n
        if kind == 1:
            sequences[index].append(y)
        else:
            sequence = sequences[index]
            last_answer = sequence[y % len(sequence)]
            answers.append(last_answer)
    return answers


if __name__ == "__main__":
    n, q = map(int, input().split())
    queries = [list(map(int, input().split())) for _ in range(q)]
    for answer in dynamicArray(n, queries):
        print(answer)
