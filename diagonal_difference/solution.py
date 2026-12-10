"""Diagonal Difference: O(n) time and O(1) auxiliary space."""


def diagonalDifference(arr):
    difference = 0
    n = len(arr)
    for i in range(n):
        difference += arr[i][i] - arr[i][n - 1 - i]
    return abs(difference)


if __name__ == "__main__":
    n = int(input())
    matrix = [list(map(int, input().split())) for _ in range(n)]
    print(diagonalDifference(matrix))
