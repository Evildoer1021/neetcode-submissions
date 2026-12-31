class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)
        res, chosen = [], []
        s = 0
    
        def backtrack(i, s):
            if s == target:
                res.append(chosen[:])
                return
            if s > target or i == n:
                return
            

            backtrack(i + 1, s)
            chosen.append(nums[i])
            s += nums[i]
            backtrack(i, s)
            chosen.pop()
            s -= nums[i]

        backtrack(0, 0)

        return res