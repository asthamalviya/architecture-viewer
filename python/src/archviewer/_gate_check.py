"""Throwaway: untested code to prove the coverage gate fails. Never merge."""


def untested(n: int) -> str:
    if n < 0:
        return "negative"
    if n == 0:
        return "zero"
    if n < 10:
        return "small"
    return "large"
