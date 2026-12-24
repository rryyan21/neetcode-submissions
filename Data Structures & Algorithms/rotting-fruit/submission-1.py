class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        q = collections.deque()
        time = 0
        fresh = 0

        def bfs():
            nonlocal time, fresh

            while q and fresh > 0:
                for _ in range(len(q)):
                    row, col = q.popleft()
                    directions = [(-1,0), (1,0), (0,-1), (0,1)]

                    for dr, dc in directions:
                        nr = row + dr
                        nc = col + dc
                        if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1:
                            q.append((nr,nc))
                            fresh -= 1
                            grid[nr][nc] = 2
                

                time += 1

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    fresh += 1
                if grid[i][j] == 2:
                    q.append((i,j))
        
        bfs()

        return time if fresh == 0 else -1

