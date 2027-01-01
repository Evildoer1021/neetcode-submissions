class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        n = len(candidates)
        res, sol = [], []

        def backtracking(i, s):
            if s == target:
                res.append(sol[:])
                return
            if i == n or s + candidates[i]> target:
                return

            j = i + 1
            while j < n and candidates[j] == candidates[i]:
                j += 1
        
            backtracking(j, s)

            sol.append(candidates[i])
            
            backtracking(i + 1, s + candidates[i])

            sol.pop()

        backtracking(0, 0)
        return res