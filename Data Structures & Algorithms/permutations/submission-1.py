class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res, sol = [], []

        def backtracking(i):
            if i == n:
                res.append(sol[:])
                return

            for num in nums:
                if num not in sol:
                    sol.append(num)
                    backtracking(i + 1) 
                    sol.pop()
    
        backtracking(0)
        return res