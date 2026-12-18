class Solution:
    def maxProduct(self, a: list[int]) -> int:
        n = len(a)
        if n==0:
            return 0
        if n==1:
            return a[0]
        d = [0]*n
        d[0] = a[0]
        d1 = [0]*n
        d1[0] = a[0]
        ans = a[0]
        for i in range(1,n):
            d[i] = max(a[i],a[i]*d[i-1],a[i]*d1[i-1])
            d1[i] = min(a[i],a[i]*d1[i-1],a[i]*d[i-1])
            ans = max(ans,d[i])
        return ans