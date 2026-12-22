class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {} # key: character | value: frequency
        l = 0
        res = 0 # stores the current longest substring 

        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1

            # while the length is greater than the allowed number of replacements
            # we need to shrink the window
            while (r - l + 1) - max(count.values()) > k:
                # decrease the frequency of the character at the start of the substrng
                count[s[l]] = count.get(s[l], 0) - 1
                # move the left pointer forward to shrink the window
                l += 1
            res = max(res, (r - l + 1))
        
        return res


        