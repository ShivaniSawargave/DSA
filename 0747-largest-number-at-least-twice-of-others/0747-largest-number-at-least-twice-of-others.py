class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        max_num = max(nums)
        max_index = nums.index(max_num)

        for num in nums:
            if num != max_num and max_num < 2 * num:
                return -1

        return max_index