class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        right = n - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] > nums[left] and nums[mid] > nums[right]:
                left = mid
            elif nums[mid] < nums[right]:
                right = mid
            elif nums[left] == nums[mid]:
                if nums[mid] < nums[right]:
                    return nums[mid]
                else: 
                    return nums[right]
        