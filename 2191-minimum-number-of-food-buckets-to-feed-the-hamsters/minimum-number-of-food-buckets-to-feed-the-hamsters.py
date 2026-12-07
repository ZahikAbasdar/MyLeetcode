class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                # 1. Prefer placing a bucket at i + 1 so it can also feed i + 2 if needed
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Index i + 1 has a bucket; if i + 2 is 'H', it is already fed
                    i += 3
                    continue
                # 2. Otherwise, place a bucket at i - 1 if empty
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets += 1
                # 3. Neither side can hold a bucket
                else:
                    return -1
            i += 1

        return buckets