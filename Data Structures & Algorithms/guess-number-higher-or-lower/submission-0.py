# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        l, r  = 1, n

        mid = (l + r) // 2
        while l <= r:
            res = guess(mid)

            if res == - 1: # result < input
                r = mid - 1
            elif res == 1: # result > input
                l = mid + 1
            else:  # Correct
                return mid

            mid = (l + r) // 2

        return n