"""Time Conversion: fixed-format input, O(1) time and space."""


def timeConversion(s):
    hour = int(s[:2]) % 12
    if s[-2:] == "PM":
        hour += 12
    return f"{hour:02d}{s[2:8]}"


if __name__ == "__main__":
    print(timeConversion(input().strip()))
