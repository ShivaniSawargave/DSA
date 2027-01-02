
class Solution:
    def gridIllumination(self, n, lamps, queries):
        rows = {}
        cols = {}
        diag = {}
        anti = {}
        active = set()

        for r, c in lamps:
            if (r, c) in active:
                continue

            active.add((r, c))

            rows[r] = rows.get(r, 0) + 1
            cols[c] = cols.get(c, 0) + 1
            diag[r - c] = diag.get(r - c, 0) + 1
            anti[r + c] = anti.get(r + c, 0) + 1

        ans = []

        for r, c in queries:

            if (rows.get(r, 0) or
                cols.get(c, 0) or
                diag.get(r - c, 0) or
                anti.get(r + c, 0)):
                ans.append(1)
            else:
                ans.append(0)

            for i in range(r - 1, r + 2):
                for j in range(c - 1, c + 2):

                    if (i, j) in active:
                        active.remove((i, j))

                        rows[i] -= 1
                        cols[j] -= 1
                        diag[i - j] -= 1
                        anti[i + j] -= 1

        return ans
