from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        length = defaultdict(int)
        l = 0
        max_freq = 0
        best = 0
        for r, ch in enumerate(s):
            length[ch] += 1
            print(length[ch])
            max_freq = max(max_freq, length[ch])

            while (r - l + 1 - max_freq) > k:
                length[s[l]] -= 1
                l += 1
            best = max(best, r - l + 1)
        return best