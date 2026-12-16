from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = max(max(pref), max(suff))

        for i in range(n):
            if i > 0:
                ans = max(ans, pref[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, suff[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])

        return ans