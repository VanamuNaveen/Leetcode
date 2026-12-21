class Solution:
    def wordBreak(self, a: str, wd: list[str]) -> bool:
        n = len(a)
        d = [False]*(n+1)
        d[0] = True
        for i in range(1,n+1):
            for j in range(i):
                if d[j] and a[j:i] in wd:
                    d[i] = True
        return d[n]