class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        p = list(range(n))
        def find(x):
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]
        for a, b in pairs:
            p[find(a)] = find(b)
        groups = {}
        for i in range(n):
            groups.setdefault(find(i), []).append(i)
        s = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, c in zip(sorted(indices), chars):
                s[i] = c
        return "".join(s)
