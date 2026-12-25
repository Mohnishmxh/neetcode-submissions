from functools import cache
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)

        @cache
        def dfs(i: int) -> List[str]:
            if i == len(s):
                return [""]
            res = []
            for j in range(i + 1, min(i + 10, len(s)) + 1):
                word = s[i:j]
                if word in words:
                    for rest in dfs(j):
                        res.append(word + " " + rest if rest else word)
            return res

        return dfs(0)