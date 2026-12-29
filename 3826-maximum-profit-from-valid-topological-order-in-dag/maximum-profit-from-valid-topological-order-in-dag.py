from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # prereq[v] = bitmask of all nodes u such that u -> v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == NEG_INF:
                continue

            pos = mask.bit_count() + 1
            for node in range(n):
                bit = 1 << node
                if (mask & bit) == 0 and (prereq[node] & mask) == prereq[node]:
                    nxt = mask | bit
                    candidate = cur + score[node] * pos
                    if candidate > dp[nxt]:
                        dp[nxt] = candidate

        return dp[size - 1]