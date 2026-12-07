class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        a = list(hamsters)
        count = 0
        for i in range(len(a)):
            if a[i] == 'H':
                if i > 0 and a[i-1] == 'B':
                    continue
                if i+1 < len(a) and a[i+1] == '.':
                    a[i+1] = 'B'
                elif i > 0 and a[i-1] == '.':
                    a[i-1] = 'B'
                else:
                    return -1
                count += 1
        return count