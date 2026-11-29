class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        res = []
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        for u, v in requests:
            a, b = find(u), find(v)
            if a == b:
                res.append(True)
                continue
            ok = True
            for x, y in restrictions:
                p, q = find(x), find(y)
                if (p == a and q == b) or (p == b and q == a):
                    ok = False
                    break
            if ok:
                parent[a] = b
            res.append(ok)
        return res