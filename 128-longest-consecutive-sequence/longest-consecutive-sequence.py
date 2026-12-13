class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Convert the array into a set to remove duplicates
        # and allow us to look up numbers in O(1) average time
        numsSet = set(nums)
        longestSequence = 0

        # Iterate through every unique number in the set
        for n in numsSet:

            # A number is the start of a sequence if the number
            # immediately before it doesn't exist in the set
            # This prevents us from counting the same sequence multiple times
            if (n - 1) not in numsSet:

                # Start at 1 because the current number itself
                # is already part of the sequence
                sequence = 1

                # Keep checking if the next consecutive number exists
                while (n + 1) in numsSet:
                    sequence += 1  # Increment the length of our sequence
                    n += 1         # Move to the next consecutive number

                # Once the sequence ends, check if it's the
                # longest sequence we've found so far
                longestSequence = max(longestSequence, sequence)

        return longestSequence


# Time Complexity: O(n) on average
# - Creating the set takes O(n)
# - Iterating through the set takes O(n)
# - Although we have a nested while loop, we only start counting
#   from the beginning of each sequence, meaning each unique number
#   is traversed at most once across all the while loops combined.
# - Therefore, O(n) + O(n) + O(n) = O(n)

# Space Complexity: O(n)
# - In the worst case, every number is unique,
#   meaning our set will store all n numbers.
# - All other variables take O(1) extra space.