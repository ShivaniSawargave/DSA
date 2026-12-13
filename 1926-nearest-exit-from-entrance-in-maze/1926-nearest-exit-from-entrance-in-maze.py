
from collections import deque

class Solution:
    def nearestExit(self, maze, entrance):

        m = len(maze)
        n = len(maze[0])

        r, c = entrance

        q = deque([(r, c, 0)])

        maze[r][c] = '+'

        directions = [
            (0, 1),   # Right
            (0, -1),  # Left
            (1, 0),   # Down
            (-1, 0)   # Up
        ]

        while q:

            r, c, steps = q.popleft()

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < m and 0 <= nc < n and maze[nr][nc] == '.':

                    if nr == 0 or nr == m-1 or nc == 0 or nc == n-1:
                        return steps + 1

                    maze[nr][nc] = '+'

                    q.append((nr, nc, steps + 1))

        return -1
