class Solution:
    def maxSum(self, nums: list[int], k: int) -> int:
        MOD = 1_000_000_007
        MAX_BITS = 30  # nums[i] <= 10^9 < 2^30

        # Count how many elements have each bit set; operations only move 1s
        bit_counts = [0] * MAX_BITS
        for num in nums:
            for b in range(MAX_BITS):
                if (num >> b) & 1:
                    bit_counts[b] += 1

        # Greedily pack set bits into k elements to maximize each element's value
        chosen = [0] * k
        for b in range(MAX_BITS):
            mask = 1 << b
            limit = min(k, bit_counts[b])
            for i in range(limit):
                chosen[i] |= mask

        ans = 0
        for val in chosen:
            ans = (ans + val * val) % MOD

        return ans