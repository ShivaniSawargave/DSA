
class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:

        result = []
        path = []

        def backtrack(start, total):

            if len(path) == k:
                if total == n:
                    result.append(path[:])
                return

            for i in range(start, 10):

                if total + i > n:
                    break

                path.append(i)

                backtrack(i + 1, total + i)

                path.pop()

        backtrack(1, 0)

        return result
