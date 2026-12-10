class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x

        res = 0
        while l <= r:
            mid = (l + r) // 2

            square = mid * mid

            if square > x:
                r = mid - 1
            elif square < x:
                l = mid + 1
                res = mid
            else:
                return mid


        return res
            