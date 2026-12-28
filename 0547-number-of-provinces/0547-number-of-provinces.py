class Solution:
    def findCircleNum(self, e: List[List[int]]) -> int:
        c = 0
        visited = set()
        for i in range(len(e)):
            if i not in visited:
                visited.add(i)
                q = deque([i])
                c+=1
                while q:
                    a = q.popleft()
                    for i in range(len(e)):
                        if e[a][i]==1 and i not in visited:
                            visited.add(i)
                            q.append(i)
        return c                