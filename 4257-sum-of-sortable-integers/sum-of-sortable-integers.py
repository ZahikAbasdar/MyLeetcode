from math import isqrt


class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        target = sorted(nums)

        def can_sort_with_k(k: int) -> bool:
            num_blocks = n // k

            for b_idx in range(num_blocks):
                start = b_idx * k
                goal = target[start : start + k]

                # Adjacent blocks in sorted order must not overlap in value range
                if b_idx > 0 and goal[0] < target[start - 1]:
                    return False

                # Count descents in `nums[start : start + k]` cyclically in O(k)
                drops = 0
                drop_pos = 0
                for offset in range(k):
                    curr_val = nums[start + offset]
                    prev_val = nums[start + ((offset - 1) % k)]
                    if prev_val > curr_val:
                        drops += 1
                        drop_pos = offset
                        if drops > 1:
                            return False

                # At most one candidate rotation can match non-decreasing `goal`
                rotated = (
                    nums[start + drop_pos : start + k]
                    + nums[start : start + drop_pos]
                )
                if rotated != goal:
                    return False

            return True

        ans = 0
        for d in range(1, isqrt(n) + 1):
            if n % d == 0:
                if can_sort_with_k(d):
                    ans += d
                pair = n // d
                if pair != d and can_sort_with_k(pair):
                    ans += pair

        return ans