import numpy as np

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        N = np.cumsum([0] + nums)  # N[i] = sum(nums[:i])
        S = np.cumsum(cost[::-1])[::-1]  # S[i] = sum(cost[i:])

        dp = np.zeros(n + 1, dtype=np.int64)
        for j in range(1, n + 1):
            dp[j] = (dp[:j] + (N[j] - N[:j] + k) * S[:j]).min()

        return int(dp[n])