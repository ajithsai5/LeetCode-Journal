from collections import Counter
from functools import cache


class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        @cache
        def dfs(a: str, b: str) -> bool:
            if a == b:
                return True
            if Counter(a) != Counter(b):
                return False

            n = len(a)
            for i in range(1, n):
                # Case 1: Substrings are not swapped
                if dfs(a[:i], b[:i]) and dfs(a[i:], b[i:]):
                    return True
                # Case 2: Substrings are swapped
                if dfs(a[:i], b[n - i :]) and dfs(a[i:], b[: n - i]):
                    return True

            return False

        return dfs(s1, s2)
