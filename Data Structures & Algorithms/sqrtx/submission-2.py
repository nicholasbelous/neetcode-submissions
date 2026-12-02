class Solution:
    def mySqrt(self, x: int) -> int:
        l, h = 0, x

        while l < h:
            mid = (h + l) // 2

            if mid * mid == x:
                return mid
            elif mid * mid >= x:
                h = mid - 1
            else:
                l = mid + 1
        if l * l > x:
            return l -1

        return l

            
