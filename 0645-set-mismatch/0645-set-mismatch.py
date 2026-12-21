
class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        duplicate = 0
        missing = 0

        for i in range(1, len(nums) + 1):
            if i not in nums:
                missing = i
            elif nums.count(i) == 2:
                duplicate = i

        return [duplicate, missing]
