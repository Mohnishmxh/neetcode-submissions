from typing import List


class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 != 0:
            return False

        target = total // 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False

        sides = [0] * 4
        n = len(matchsticks)

        def backtrack(idx: int) -> bool:
            if idx == n:
                return all(s == target for s in sides)

            stick = matchsticks[idx]
            seen = set()

            for i in range(4):
                if sides[i] + stick > target or sides[i] in seen:
                    continue
                seen.add(seen_val := sides[i])
                sides[i] += stick

                if backtrack(idx + 1):
                    return True

                sides[i] -= stick

            return False

        return backtrack(0)