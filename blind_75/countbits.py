class Solution(object):
    def countBits(self, n):
        ans = []
        for i in range(n + 1):
            x = i
            count = 0
            while x > 0:
                count += x & 1
                x >>= 1
            ans.append(count)
        return ans


class Solution(object):
    def countBits(self, n):
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans