class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        curr_alt = 0
        max_alt = 0
        for i in range(len(gain)):
            curr_alt = curr_alt + gain[i]
            max_alt = max(curr_alt, max_alt)
        return max_alt