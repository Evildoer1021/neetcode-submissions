from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        original = defaultdict(int)
        testing = defaultdict(int)
        for ch in s1:
            original[ch] += 1
        print(f"original: {original}")
        l = 0
        while l <= (len(s2) - len(s1)):
            for r, ch in enumerate(s2):
                testing[ch] += 1
                print(testing[ch])
                if (r - l + 1) == len(s1):
                    print(f"testing: {testing}")
                    if original == testing:
                        return True
                    else:
                        testing[s2[l]] -= 1
                        if testing[s2[l]] == 0:
                            testing.pop(s2[l])
                        l += 1
        return False
