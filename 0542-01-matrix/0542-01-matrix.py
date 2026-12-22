class Solution:
    def updateMatrix(self, a: list[list[int]]) -> list[list[int]]:
        n = len(a)
        m = len(a[0])
        q = deque()
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        for i in range(n):
            for j in range(m):
                if a[i][j]==0:
                    q.append((i,j))
                else:
                    a[i][j]=-1
        while q:
            r,c = q.popleft()
            for dr,dc in dirs:
                nr = r+dr
                nc = c+dc
                if (0<=nr<n and 0<=nc<m):
                    if a[nr][nc]==-1:
                        a[nr][nc] = a[r][c]+1
                        q.append((nr,nc))
        return a