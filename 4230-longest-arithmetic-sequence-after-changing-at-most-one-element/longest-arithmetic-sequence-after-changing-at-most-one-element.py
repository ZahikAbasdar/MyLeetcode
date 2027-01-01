from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_len[i]: length of longest arithmetic subarray ending at i
        # using difference (nums[i] - nums[i - 1]) for i >= 1
        left_len = [1] * n
        left_len[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2

        # right_len[i]: length of longest arithmetic subarray starting at i
        # using difference (nums[i + 1] - nums[i]) for i < n - 1
        right_len = [1] * n
        right_len[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2

        ans = max(max(left_len), max(right_len))

        # Replace endpoint nums[0] or nums[-1] to extend adjacent subarray by 1
        ans = max(ans, right_len[1] + 1, left_len[-2] + 1)

        for i in range(1, n - 1):
            # Replace nums[i] to extend left or right subarray by 1
            ans = max(ans, left_len[i - 1] + 1, right_len[i + 1] + 1)

            # Replace nums[i] to bridge nums[i - 1] and nums[i + 1]
            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                d = span // 2
                l_count = (
                    left_len[i - 1]
                    if (i == 1 or nums[i - 1] - nums[i - 2] == d)
                    else 1
                )
                r_count = (
                    right_len[i + 1]
                    if (i == n - 2 or nums[i + 2] - nums[i + 1] == d)
                    else 1
                )
                ans = max(ans, l_count + r_count + 1)

        return ans