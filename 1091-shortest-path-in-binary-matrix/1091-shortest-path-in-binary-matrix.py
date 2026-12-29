class Solution:
    def shortestPathBinaryMatrix(self, a: list[list[int]]) -> int:
        n = len(a)
        m = len(a[0])
        if n==0 or m==0 or a[0][0]==1:
            return -1
        dist = [[float('inf')]*m for _ in range(n)]
        dirs = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]
        q = [(1,0,0)]
        while q:
            d,r,c = heapq.heappop(q)
            if d>dist[r][c]:
                continue
            if r==n-1 and c==m-1:
                return d
            for dr,dc in dirs:
                nr = r+dr
                nc = c+dc
                if (0<=nr<n and 0<=nc<m):
                    if a[nr][nc]==0:
                        n_d = d+1
                        if n_d < dist[nr][nc]:
                            dist[nr][nc]=n_d
                            heapq.heappush(q,(n_d,nr,nc))
        return -1