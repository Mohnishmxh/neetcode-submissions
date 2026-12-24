class Solution:
    def totalNQueens(self, n: int) -> int:
        def backtrack(row: int, cols: int, diag1: int, diag2: int) -> int:
            if row == n:
                return 1

            count = 0
            available = ((1 << n) - 1) & ~(cols | diag1 | diag2)

            while available:
                pick = available & -available
                available ^= pick

                count += backtrack(
                    row + 1,
                    cols | pick,
                    (diag1 | pick) << 1,
                    (diag2 | pick) >> 1,
                )

            return count

        return backtrack(0, 0, 0, 0)