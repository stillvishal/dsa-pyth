class Solution(object):
    def uniquePaths(self, m, n):
        row = [1] * n
        for _ in range(m - 1):
            for j in range(n - 2, -1, -1):
                row[j] += row[j + 1]
        return row[0]