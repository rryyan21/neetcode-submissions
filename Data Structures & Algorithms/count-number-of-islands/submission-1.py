class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        visited = set()
        numIslands = 0

        def dfs(r,c):
            if (r,c) in visited:
                return
            visited.add((r,c))
            directions = [
                (-1,0),
                (1,0),
                (0,-1),
                (0,1)
            ]

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == "1":
                    dfs(nr,nc)

        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1" and (i,j) not in visited:
                    dfs(i,j)
                    numIslands += 1

        

        return numIslands



