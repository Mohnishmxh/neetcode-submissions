from typing import List

class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def can_split(max_allowed_sum: int) -> bool:
            subarrays = 1
            current_sum = 0
            
            for num in nums:
                if current_sum + num > max_allowed_sum:
                    subarrays += 1
                    current_sum = num
                    if subarrays > k:
                        return False
                else:
                    current_sum += num
                    
            return True

        left, right = max(nums), sum(nums)
        
        while left < right:
            mid = left + (right - left) // 2
            if can_split(mid):
                right = mid      
            else:
                left = mid + 1   
                
        return left