from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj: dict[int, list[int]] = defaultdict(list)
        in_deg: dict[int, int] = defaultdict(int)
        out_deg: dict[int, int] = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start = node
                break

        stack: list[int] = [start]
        circuit: list[int] = []

        while stack:
            curr = stack[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                stack.append(nxt)
            else:
                circuit.append(stack.pop())

        circuit.reverse()
        return [[circuit[i], circuit[i + 1]] for i in range(len(circuit) - 1)]