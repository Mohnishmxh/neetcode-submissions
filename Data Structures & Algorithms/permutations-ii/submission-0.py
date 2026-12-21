from collections import Counter
class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        counts = Counter(nums)
        n = len(nums)
        res: list[list[int]] = []
        path: list[int] = []
        def backtrack() -> None:
            if len(path) == n:
                res.append(path.copy())
                return
            for num in counts:
                if counts[num] > 0:
                    counts[num] -= 1
                    path.append(num)
                    backtrack()
                    path.pop()
                    counts[num] += 1
        backtrack()
        return res