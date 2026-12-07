class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def at_most(goal: int) -> int:
            if goal < 0:
                return 0
            
            left = 0
            odd_count = 0
            total_subarrays = 0
            
            for right, num in enumerate(nums):
                odd_count += num % 2
                
                while odd_count > goal:
                    odd_count -= nums[left] % 2
                    left += 1
                
                # All subarrays ending at `right` and starting in [left..right] have <= goal odds
                total_subarrays += right - left + 1
                
            return total_subarrays

        return at_most(k) - at_most(k - 1)