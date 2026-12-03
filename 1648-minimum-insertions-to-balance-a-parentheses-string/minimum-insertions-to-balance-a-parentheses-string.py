class Solution:
    def minInsertions(self, s: str) -> int:
        ans = 0   # Total insertions performed so far
        need = 0  # Number of ')' needed to balance open '('s

        for ch in s:
            if ch == "(":
                # Each '(' needs two ')'. If 'need' is odd, close the previous
                # '(' with one inserted ')' before opening a new one.
                if need % 2 == 1:
                    ans += 1
                    need -= 1
                need += 2
            else:  # ch == ')'
                need -= 1
                # If need becomes -1, we saw a ')' without a matching '('.
                # Insert one '(' (+1 insertion), which supplies one ')' match
                # and leaves one ')' still needed for this new '('.
                if need == -1:
                    ans += 1
                    need = 1

        return ans + need