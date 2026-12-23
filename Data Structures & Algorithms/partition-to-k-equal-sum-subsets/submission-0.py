class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False

        n = len(nums)
        full_mask = (1 << n) - 1
        failed: set[tuple[int, int]] = set()

        def backtrack(mask: int, curr_sum: int, buckets_done: int) -> bool:
            if buckets_done == k - 1:
                return True

            if curr_sum == target:
                return backtrack(mask, 0, buckets_done + 1)

            state = (mask, curr_sum)
            if state in failed:
                return False

            prev_val = -1
            for i in range(n):
                bit = 1 << i
                if mask & bit:
                    continue
                val = nums[i]
                if val == prev_val or curr_sum + val > target:
                    continue

                prev_val = val
                if backtrack(mask | bit, curr_sum + val, buckets_done):
                    return True

            failed.add(state)
            return False

        return backtrack(0, 0, 0)