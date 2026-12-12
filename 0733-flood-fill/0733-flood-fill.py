class Solution:
    def floodFill(self, a: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        oc = a[sr][sc]
        if oc==color:
            return a
        n,m = len(a),len(a[0])
        def dfs(r,c):
            if r<0 or r>=n or c<0 or c>=m or a[r][c]!=oc:
                return
            a[r][c]=color
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)
            return a
        return dfs(sr,sc)