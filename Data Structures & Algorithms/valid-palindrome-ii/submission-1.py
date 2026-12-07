class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while(l < r):
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1

        return True

    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        remove_left = False
        remove_right = False
        while(l < r):
            if s[l] != s[r]:
                # try remove left
                # r+1 is to go to the current index r
                left_str = s[l+1:r+1]
                right_str = s[l:r]

                if self.isPalindrome(left_str):
                    return True
                elif self.isPalindrome(right_str):
                    return True
                else: return False

            l += 1
            r -= 1
        return True