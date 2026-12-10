from collections import defaultdict

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)

        l, r = 0, 0
        letter_dict = defaultdict(int)
        max_total = 0
        cur_total = 0
        
        while r < len(s):
            max_total = max(max_total, cur_total)
            letter_dict[s[r]] += 1
            cur_total += 1
            if letter_dict[s[r]] == 2:
                while letter_dict[s[r]] == 2:
                    letter_dict[s[l]] -= 1
                    cur_total -= 1
                    l += 1
            r += 1
        
        max_total = max(max_total, cur_total)

        return max_total
        
        




            