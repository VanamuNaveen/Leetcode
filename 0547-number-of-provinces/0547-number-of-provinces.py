class Solution:
    def findCircleNum(self, e: List[List[int]]) -> int:
        n = len(e)
        q = deque()
        visited = set()
        ans = 0
        for i in range(n):
            if i not in visited:
                ans+=1
                q.append(i)
                visited.add(i)
                while q:
                    a = q.popleft()
                    for j in range(n):
                        if j not in visited and e[a][j]==1:
                            q.append(j)
                            visited.add(j)
        return ans