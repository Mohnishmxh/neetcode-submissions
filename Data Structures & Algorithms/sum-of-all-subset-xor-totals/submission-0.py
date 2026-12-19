class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        or_all = 0
        for x in nums:
            or_all |= x
        return or_all << (len(nums) - 1)