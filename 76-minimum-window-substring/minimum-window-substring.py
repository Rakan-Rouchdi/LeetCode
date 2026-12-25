class Solution:
    def minWindow(self, s: str, t: str) -> str:

        # Two hash maps: key = character | value = frequency
        # countT stores the required frequencies of characters in t
        # window stores the current frequencies of characters in our window
        countT, window = {}, {}

        # Build the required character frequencies from t
        for c in t:
            countT[c] = countT.get(c, 0) + 1

        # have = number of distinct character requirements currently satisfied
        # need = total number of distinct character requirements
        # When have == need, our window contains all the required characters
        have, need = 0, len(countT)

        # Store the starting and ending indices of our smallest valid window
        # We store indices to avoid repeatedly creating substring copies
        res = [-1, -1]

        # Every possible window has a length of at most len(s)
        # This ensures the first valid window will always update our result
        minLen = len(s) + 1

        l = 0  # Left pointer of our sliding window

        # Expand our window by moving the right pointer through s
        for r in range(len(s)):

            # Include the incoming character by increasing its frequency
            window[s[r]] = window.get(s[r], 0) + 1

            # Check if the incoming character is required and its frequency
            # has just reached the required frequency
            # We use == to avoid counting the same requirement multiple times
            if s[r] in countT and window[s[r]] == countT[s[r]]:
                have += 1

            # While all character requirements are satisfied, our window is valid
            # Since we want the minimum window, we try to shrink it from the left
            while have == need:

                # Check if this valid window is shorter than our best result
                # We record it BEFORE shrinking because removing a character
                # could make our window invalid
                if (r - l + 1) < minLen:
                    res = [l, r]
                    minLen = r - l + 1

                # Decrease the frequency of the character leaving our window
                window[s[l]] -= 1

                # If the outgoing character is required and its frequency
                # falls below the required frequency, we have lost a requirement
                # Decrementing have will make our window invalid
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1

                # Move the left pointer forward to shrink the window
                l += 1

            # Once the window becomes invalid, continue expanding
            # to find another potentially smaller valid window

        # Slice the string using the indices of our smallest valid window
        # Add 1 to the ending index because Python slicing excludes it
        # If no valid window was found, res remains [-1, -1],
        # and s[-1:0] returns an empty string
        return s[res[0]:res[1] + 1]

    # Time Complexity: O(n + m), where n = len(s) and m = len(t)
    # Building countT takes O(m).
    # Both pointers traverse s at most once, taking O(n).

    # Auxiliary Space Complexity: O(1)
    # Both hash maps store at most 52 distinct English letters
    # (uppercase and lowercase), excluding the returned substring.