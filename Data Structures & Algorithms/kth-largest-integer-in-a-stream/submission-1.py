class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self._nums = nums
        heapq.heapify(nums)
        self._integer = k
        while len(self._nums) > self._integer:
            heapq.heappop(self._nums)
        

    def add(self, val: int) -> int:
        heapq.heappush(self._nums, val)
        if len(self._nums) > self._integer:
            heapq.heappop(self._nums)
        return self._nums[0]

        
