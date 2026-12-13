
import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.next_num = 1
        self.heap = []
        self.seen = set()

    def popSmallest(self) -> int:
        if self.heap:
            smallest = heapq.heappop(self.heap)
            self.seen.remove(smallest)
            return smallest

        smallest = self.next_num
        self.next_num += 1
        return smallest

    def addBack(self, num: int) -> None:
        if num < self.next_num and num not in self.seen:
            heapq.heappush(self.heap, num)
            self.seen.add(num)
