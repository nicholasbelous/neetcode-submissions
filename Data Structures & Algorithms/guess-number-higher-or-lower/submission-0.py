# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l, h = 0, n
        mg = (h + l) // 2
        while l <= h:
            mg = (h + l) // 2
            if guess(mg) == 0:
                return mg
            elif guess(mg) == -1:
                h = mg - 1
            else:
                l = mg + 1

        return (h - l) // 2
