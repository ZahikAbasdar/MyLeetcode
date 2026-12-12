class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = 0
        second = 0
        for num in nums:
            val = abs(num)
            if val > first:
                first, second = val, first
            elif val > second:
                second = val
        return first * second * (10**5)