import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want the top k largest elements 
        count = Counter(nums)
        h = [] # defualt is minheap
        for key, val in count.items(): 
            heapq.heappush(h, (-val,key))
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(h)[1])
        return ans
