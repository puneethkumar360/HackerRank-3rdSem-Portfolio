"""Compare the Triplets: exactly three ratings, O(1) time and space."""


def compareTriplets(a, b):
    alice = bob = 0
    for x, y in zip(a, b):
        alice += x > y
        bob += x < y
    return [alice, bob]


if __name__ == "__main__":
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(*compareTriplets(a, b))
