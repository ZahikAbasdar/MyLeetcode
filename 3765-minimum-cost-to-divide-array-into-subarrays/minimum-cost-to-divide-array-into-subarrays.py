from typing import List


class LiChaoTree:
    """Maintains minimum of lines y = m * x + b over integer x in [lo, hi]."""

    def __init__(self, xs: List[int]):
        self.xs = xs
        self.n = len(xs)
        self.INF = 10**30
        self.m = [0] * (4 * self.n)
        self.b = [self.INF] * (4 * self.n)

    def _eval(self, m: int, b: int, idx: int) -> int:
        if b == self.INF:
            return self.INF
        return m * self.xs[idx] + b

    def add_line(self, nm: int, nb: int, node: int = 1, l: int = 0, r: int = -1) -> None:
        if r == -1:
            r = self.n - 1
        mid = (l + r) // 2

        cm, cb = self.m[node], self.b[node]
        left_better = self._eval(nm, nb, l) < self._eval(cm, cb, l)
        mid_better = self._eval(nm, nb, mid) < self._eval(cm, cb, mid)

        if mid_better:
            self.m[node], self.b[node] = nm, nb
            nm, nb = cm, cb

        if l == r:
            return
        if left_better != mid_better:
            self.add_line(nm, nb, node * 2, l, mid)
        else:
            self.add_line(nm, nb, node * 2 + 1, mid + 1, r)

    def query(self, x_idx: int, node: int = 1, l: int = 0, r: int = -1) -> int:
        if r == -1:
            r = self.n - 1
        res = self._eval(self.m[node], self.b[node], x_idx)
        if l == r:
            return res
        mid = (l + r) // 2
        if x_idx <= mid:
            sub = self.query(x_idx, node * 2, l, mid)
        else:
            sub = self.query(x_idx, node * 2 + 1, mid + 1, r)
        return sub if sub < res else res


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total_cost = C[n]
        # Coordinate-compress C[0..n] for queries
        coords = sorted(set(C))
        coord_to_idx = {v: i for i, v in enumerate(coords)}
        tree = LiChaoTree(coords)

        # Base DP from right: dp[n] = 0
        # For a split at r in [i+1 .. n]:
        # Wait: standard forward DP is even easier to verify with the suffix identity:
        # Let dp[i] = min cost to divide nums[0..i-1] (with i subarrays? No, use suffix-sum
        # formulation: cost of [l, r) when preceded by cost C[l] is (P[r] + k * cuts) * (C[r] - C[l])).
        # Note: if you use the exact editorial identity:
        #   sum_{j=1}^m (P[r_j] + k*j)*(C[r_j] - C[r_{j-1}])
        # = sum_{j=1}^m P[r_j]*(C[r_j] - C[r_{j-1}]) + k * sum_{j=1}^m (C[n] - C[r_{j-1}])
        # Wait: in backward DP from i = n-1 down to 0, each cut at r adds k*(C[n] - C[i])
        # to the *current* subarray's k-term if you track suffix sums in reverse.

        # Clean O(n^2) -> O(n log n) exact DP using dp[i][cuts]? No, use exact CHT:
        # dp[i] = min_{0 <= j < i} ( dp[j] + (P[i] + k) * (C[i] - C[j]) + k * (total_cost - C[i]) )
        # Let's check: line j has slope m_j = -C[j], intercept b_j = dp[j] - (P[i] ... wait, P[i] depends on i).
        # Because P[i] is non-decreasing, use the exact 2D/Li-Chao formulation below:
        dp = [0] * (n + 1)
        # Seed j = 0:
        # For i in 1..n, if we keep the exact formula:
        #   cost_seg(j, i) = (P[i] + k) * (C[i] - C[j]) + k * (total_cost - C[i])
        # Notice P[i] * C[i] is constant for fixed i, so we insert line (m = -P[i], b = dp[i] + P[i]*C[i] ...)
        # Actually, because both P[i] and C[i] vary with i, the clean Li Chao formulation is:
        #   dp[i] = min_{0 <= j < i} ( dp[j] + k * (total_cost - C[j]) + P[i] * (C[i] - C[j]) )
        # Wait: check (P[i] + k)*(C[i] - C[j]) + k*(total_cost - C[i])
        #     = P[i]*C[i] - P[i]*C[j] + k*total_cost - k*C[j]
        #     = (P[i]*C[i] + k*total_cost) + (-C[j]) * P[i] - k * C[j]
        # Line j: slope = -C[j], intercept = dp[j] - k * C[j] (Wait: + k*(total_cost - C[j]) already has -k*C[j]).
        # Exact line j: y(x) = (-C[j]) * x + (dp[j] - k * C[j]), evaluated at x = P[i],
        # then add P[i] * C[i] + k * total_cost.

        # Re-build tree over P[0..n] coordinates:
        p_coords = sorted(set(P))
        p_idx = {v: i for i, v in enumerate(p_coords)}
        tree = LiChaoTree(p_coords)

        # Base case at j = 0:
        tree.add_line(-C[0], -k * C[0])

        for i in range(1, n + 1):
            best_line = tree.query(p_idx[P[i]])
            dp[i] = best_line + P[i] * C[i] + k * total_cost
            if i < n:
                tree.add_line(-C[i], dp[i] - k * C[i])

        return dp[n]