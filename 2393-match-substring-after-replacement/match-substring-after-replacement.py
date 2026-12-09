from collections import defaultdict


class Solution:

  def matchReplacement(
      self, s: str, sub: str, mappings: list[list[str]]
  ) -> bool:
    allowed = defaultdict(set)
    for old_char, new_char in mappings:
      allowed[old_char].add(new_char)

    n, m = len(s), len(sub)

    for start in range(n - m + 1):
      matched = True
      for offset in range(m):
        target = s[start + offset]
        original = sub[offset]
        if target != original and target not in allowed[original]:
          matched = False
          break
      if matched:
        return True

    return False