class DSU:

  def __init__(self, n: int):
    self.parent = list(range(n))
    self.size = [1] * n

  def find(self, x: int) -> int:
    if self.parent[x] != x:
      self.parent[x] = self.find(self.parent[x])
    return self.parent[x]

  def union(self, a: int, b: int) -> None:
    ra, rb = self.find(a), self.find(b)
    if ra == rb:
      return
    if self.size[ra] < self.size[rb]:
      ra, rb = rb, ra
    self.parent[rb] = ra
    self.size[ra] += self.size[rb]


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
    n = len(s)
    dsu = DSU(n)

    for a, b in pairs:
      dsu.union(a, b)

    # Group indices by their connected component root
    components: dict[int, list[int]] = {}
    for i in range(n):
      root = dsu.find(i)
      components.setdefault(root, []).append(i)

    res = list(s)

    # For each component, sort its indices and characters independently, then pair them
    for indices in components.values():
      chars = sorted(res[i] for i in indices)
      for idx, ch in zip(sorted(indices), chars):
        res[idx] = ch

    return "".join(res)