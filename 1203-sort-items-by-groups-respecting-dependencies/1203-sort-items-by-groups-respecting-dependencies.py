from collections import deque
class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        def topo(graph, degree, size):
            q = deque(i for i in range(size) if degree[i] == 0)
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in graph[u]:
                    degree[v] -= 1
                    if degree[v] == 0:
                        q.append(v)
            return res if len(res) == size else []
        gg = [[] for _ in range(m)]
        gd = [0] * m
        ig = [[] for _ in range(n)]
        idg = [0] * n
        seen_g, seen_i = set(), set()
        for i in range(n):
            for j in beforeItems[i]:
                ig[j].append(i)
                idg[i] += 1
                if group[i] != group[j] and (group[j], group[i]) not in seen_g:
                    gg[group[j]].append(group[i])
                    gd[group[i]] += 1
                    seen_g.add((group[j], group[i]))
        go = topo(gg, gd, m)
        io = topo(ig, idg, n)
        if not go or not io:
            return []
        buckets = [[] for _ in range(m)]
        for i in io:
            buckets[group[i]].append(i)
        return [i for g in go for i in buckets[g]]
