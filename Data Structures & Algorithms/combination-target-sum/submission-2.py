class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)
        res, chosen = [], []
        s = 0
    
        def backtrack(i):
            nonlocal s
            if s == target:
                res.append(chosen[:])
                return
            if s > target or i == n:
                return
            

            backtrack(i + 1)
            chosen.append(nums[i])
            s += nums[i]
            backtrack(i)
            chosen.pop()
            s -= nums[i]

        backtrack(0)

        return res