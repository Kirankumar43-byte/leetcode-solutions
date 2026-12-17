class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [2] * n
        right = [2] * n
        ld = [0] * n
        rd = [0] * n
        left[0] = 1
        right[n - 1] = 1
        for i in range(1, n):
            ld[i] = nums[i] - nums[i - 1]
            if i > 1 and ld[i] == ld[i - 1]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            rd[i] = nums[i + 1] - nums[i]
            if i + 2 < n and rd[i] == rd[i + 1]:
                right[i] = right[i + 1] + 1
        ans = min(n, max(left) + 1)
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                l = left[i - 1] if ld[i - 1] == d else 1
                r = right[i + 1] if rd[i + 1] == d else 1
                ans = max(ans, l + r + 1)
        return ans
