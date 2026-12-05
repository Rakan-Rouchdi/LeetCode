class Solution:
    def longestPalindrome(self, s: str) -> str:
        # this handles empty strings
        result = ""
        resultLen = 0


        # handle odd, even substring palindromes
        for i in range(len(s)):
            # odd
            l, r = i, i # set both pointers to be center
            # if they are within bounds and the characters are the same
            while l >= 0 and r < len(s) and s[l] == s[r]:
                # if this palindrome substring is longer than the current one
                if (r - l + 1) > resultLen:
                    result = s[l:r+1]
                    resultLen = r - l + 1
                # update the pointers
                l -= 1 
                r += 1

            l, r = i, i+1 # set r to be index higher as there is no center
            # even
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resultLen:
                    result = s[l:r+1]
                    resultLen = r - l + 1
                l -= 1
                r += 1
        
        return result