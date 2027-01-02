class Solution:
    def secondHighest(self, s: str) -> int:
        res = []
        for ch in s:
            if ch.isdigit():
                res.append(int(ch))

        res = sorted(set(res))
        if len(res) < 2:
            return -1
        return res[-2]

        