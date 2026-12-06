import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myheap = []

        num_counts = Counter(nums)

        for k, v in num_counts.items():
            myheap.append([-v, k])

        heapq.heapify(myheap)

        sol_lis = []

        for _ in range(k - 1):
            if myheap:
                sol_lis.append(heapq.heappop(myheap)[1])

        return sol_lis
