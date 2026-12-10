class Solution:
    def longestPalindrome(self, s: str) -> int:
        ans = 0
        for ch in set(s):
            ans += (s.count(ch) // 2) * 2
        if ans < len(s):
            ans += 1
        return ans