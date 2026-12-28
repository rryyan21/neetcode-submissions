class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n = len(board)
        m = len(board[0])
        seen = set()

        def bfs(r,c):
            edge = False
            toFlip = []
            q = collections.deque()
            q.append((r,c))
            seen.add((r,c)) 

            while q:
                row, col = q.popleft()
                toFlip.append((row,col))
                
                if row == 0 or row == n-1 or col == 0 or col == m-1:
                    edge = True 

                directions = [(1,0), (-1,0), (0,1), (0,-1)]
                for dr, dc in directions:
                    nr = row+dr
                    nc = col+dc

                    if 0 <= nr < n and 0 <= nc < m and board[nr][nc] == 'O' and (nr,nc) not in seen:
                        q.append((nr,nc))
                        seen.add((nr,nc))

            if edge == False:
                for r,c in toFlip:
                    board[r][c] = 'X'
            

        for i in range(n):
            for j in range(m):
                if board[i][j] == 'O' and (i,j) not in seen:
                    bfs(i,j)
