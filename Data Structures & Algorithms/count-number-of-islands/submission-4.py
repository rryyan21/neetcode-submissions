class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        seen = set()
        count = 0

        def bfs(r,c):
            q = collections.deque()
            q.append((r,c))
            seen.add((r,c))

            while q:
                row, col = q.popleft()
                directions = [(-1,0), (1,0), (0,1), (0,-1)]

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if 0 <= nr < n and 0 <= nc < m and (nr,nc) not in seen and grid[nr][nc] == '1':
                        q.append((nr,nc))
                        seen.add((nr,nc))


        for i in range(n):
            for j in range(m):
                if grid[i][j] == '1' and (i,j) not in seen:
                    bfs(i,j)
                    count += 1

        return count