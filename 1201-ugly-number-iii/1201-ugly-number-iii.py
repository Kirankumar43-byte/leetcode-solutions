
class Solution:
    def nthUglyNumber(self, n, a, b, c):
        import math
        lcm = lambda x, y: x * y // math.gcd(x, y)
        ab, bc, ac = lcm(a,b), lcm(b,c), lcm(a,c)
        abc = lcm(ab,c)
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            count = mid//a + mid//b + mid//c - mid//ab - mid//bc - mid//ac + mid//abc
            if count < n:
                lo = mid + 1
            else:
                hi = mid
        return lo
