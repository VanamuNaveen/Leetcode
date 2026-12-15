class Solution:
    def numDecodings(self, a: str) -> int:
        n = len(a)
        if n==0 or a[0] == '0':
            return 0
        if n==1:
            return 1
        d = [0]*(n+1)
        d[0] = 1
        d[1] = 1
        for i in range(2,n+1):
            if a[i-1]!='0':
                d[i]+=d[i-1]

            if 10<=int(a[i-2:i])<=26:
                d[i]+=d[i-2]
        return d[n]