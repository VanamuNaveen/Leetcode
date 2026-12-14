class Solution:
    def maxSubArray(self, a: list[int]) -> int:
        n = len(a)
        d = [-1]*n
        def dfs(i):
            if i == 0:
                return a[0]
            if d[i]!=-1:
                return d[i]
            d[i] = max(a[i],a[i]+dfs(i-1))
            return d[i]
        ans = float('-inf')
        for i in range(n):
            ans = max(ans,dfs(i))
        return ans