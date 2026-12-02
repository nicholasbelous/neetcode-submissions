class Solution:
    def mySqrt(self, x: int) -> int:
        l, h = 0, x

        while l < h:
            mid = (h + l) // 2

            if mid * mid == x:
                return mid
            elif mid * mid <= x:
                l = mid + 1
            else:
                h = mid - 1

        return l

            
