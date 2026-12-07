class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        odd_rows = [False] * m
        odd_cols = [False] * n

        for r, c in indices:
            odd_rows[r] = not odd_rows[r]
            odd_cols[c] = not odd_cols[c]

        r_odd = sum(odd_rows)
        c_odd = sum(odd_cols)
        r_even = m - r_odd
        c_even = n - c_odd

        # Cell (i, j) is odd iff row i and col j have opposite parity
        return r_odd * c_even + r_even * c_odd