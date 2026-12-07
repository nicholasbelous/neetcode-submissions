class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        pointer = 0
        cur_s = 0

        while pointer < len(t):
            print(pointer, cur_s)
            if cur_s == len(s):
                return True
            if s[cur_s] == t[pointer]:
                cur_s += 1
                pointer += 1
            else:
                pointer += 1

        if cur_s == len(s):
                return True
            
        return False