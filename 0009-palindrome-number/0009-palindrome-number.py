class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False

        original = str(x)
        reversed_num = original[::-1]

        if original == reversed_num:
            return True
        else:
            return False

        