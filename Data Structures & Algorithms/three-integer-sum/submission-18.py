class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums.sort()
        n = len(nums)

        for left in range(n-2):
            #works since nums is sorted numerically now
            if nums[left] > 0:
                break                      
            if left > 0 and nums[left] == nums[left - 1]:
                continue

            middle, right = left + 1, n - 1
    
            #can move up or down depending on sum
            while middle < right:
                total = nums[left] + nums[middle] + nums[right]
                if total < 0:
                    middle += 1
                elif total > 0:
                    right -= 1
                else:
                    triplets.append([nums[left], nums[middle], nums[right]])
                    middle += 1
                    right -= 1
                    while middle < right and nums[middle] == nums[middle - 1]:
                        middle += 1
        return triplets