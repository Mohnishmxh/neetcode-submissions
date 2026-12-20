from typing import List

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        current = []

        def backtrack(start: int) -> None:
            if len(current) == k:
                result.append(current[:])
                return

            need = k - len(current)
            
            for i in range(start, n - need + 2):
                current.append(i)
                backtrack(i + 1)
                current.pop()

        backtrack(1)
        return result