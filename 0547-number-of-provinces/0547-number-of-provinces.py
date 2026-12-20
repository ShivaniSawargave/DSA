
class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:

        n = len(isConnected)
        visited = set()
        count = 0

        def dfs(city):
            visited.add(city)

            for neighbour in range(n):
                if isConnected[city][neighbour] == 1 and neighbour not in visited:
                    dfs(neighbour)

        for city in range(n):
            if city not in visited:
                dfs(city)
                count += 1

        return count
