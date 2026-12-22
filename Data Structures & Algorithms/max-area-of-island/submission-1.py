class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        maxIsland = 0
        visited = set()

        def bfs(r,c):
            currArea = 1
            if ((r,c)) in visited:
                return 1
            q = collections.deque()
            visited.add((r,c))
            q.append((r,c))

            while q:
                row, col = q.popleft()
                directions = [(-1,0), (1,0), (0,1), (0,-1)]
                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc
                    if 0 <= nr < n and 0 <= nc < m and (nr,nc) not in visited and grid[nr][nc] == 1:
                        q.append((nr,nc))
                        visited.add((nr,nc))
                        currArea += 1
            return currArea
                    
                        
                

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and (i,j) not in visited:
                    area = bfs(i,j)
                    maxIsland = max(area, maxIsland)

        return maxIsland


