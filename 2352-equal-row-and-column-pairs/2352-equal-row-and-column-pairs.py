class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        count = 0
        n = len(grid)
        for i in range(n):
            for j in range(n):
                row = grid[i]
                col = []
                for k in range(n):
                    col.append(grid[k][j])
                if col == row:
                    count +=1
        return count