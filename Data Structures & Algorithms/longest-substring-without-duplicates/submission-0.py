class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l =0
        
        thing = set()
        n = len(s)
        longest = 0
        for r in range(n):
            while s[r] in thing:
                thing.remove(s[l])
                l += 1
            
            w =  (r-l) + 1
            longest = max(w, longest)
            thing.add(s[r])
                
        return longest