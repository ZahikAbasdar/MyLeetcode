from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Step 1: Give each ungrouped item (-1) its own unique group ID
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        # Step 2: Build item graph and group graph
        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                # Item edge: prev must come before curr
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                # Group edge: different groups impose ordering between groups
                prev_grp = group[prev]
                if prev_grp != curr_grp and curr_grp not in group_adj[prev_grp]:
                    group_adj[prev_grp].add(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(
            num_nodes: int, adj: list[list[int]] | list[set[int]], indegree: list[int]
        ) -> list[int]:
            queue = deque([i for i in range(num_nodes) if indegree[i] == 0])
            order: list[int] = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in adj[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == num_nodes else []

        item_order = topo_sort(n, item_adj, item_indegree)
        if not item_order:
            return []

        group_order = topo_sort(total_groups, group_adj, group_indegree)
        if not group_order:
            return []

        # Step 3: Bucket items by their item-topological order, then emit by group order
        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result