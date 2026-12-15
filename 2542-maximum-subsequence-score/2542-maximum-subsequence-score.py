
import heapq

class Solution:
    def maxScore(self, nums1, nums2, k):
        pairs = sorted(
            zip(nums2, nums1),
            reverse=True
        )

        min_heap = []
        total = 0
        ans = 0

        for n2, n1 in pairs:
            heapq.heappush(min_heap, n1)
            total += n1

            if len(min_heap) > k:
                total -= heapq.heappop(min_heap)

            if len(min_heap) == k:
                ans = max(ans, total * n2)

        return ans
