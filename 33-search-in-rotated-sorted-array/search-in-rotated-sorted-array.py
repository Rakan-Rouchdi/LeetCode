class Solution:
    def search(self, nums: list[int], target: int) -> int:

        # Initialise the left and right pointers
        l, r = 0, len(nums) - 1

        # Keep searching while there are elements in our search space
        while l <= r:

            # Calculate the middle index
            mid = (l + r) // 2

            # Check if the middle element is our target
            if nums[mid] == target:
                return mid

            # Check if the left half is sorted
            if nums[l] <= nums[mid]:

                # Check if the target is outside the range of the sorted left half
                if target < nums[l] or target > nums[mid]:

                    # Eliminate the left half and search the right half
                    l = mid + 1
                else:
                    # The target is within the range of the sorted left half
                    # Eliminate the right half and continue searching the left
                    r = mid - 1

            else:
                # Otherwise, the right half must be sorted

                # Check if the target is outside the range of the sorted right half
                if target > nums[r] or target < nums[mid]:

                    # Eliminate the right half and search the left half
                    r = mid - 1
                else:
                    # The target is within the range of the sorted right half
                    # Eliminate the left half and continue searching the right
                    l = mid + 1

        # We exhausted our search space without finding the target
        return -1

    # Time Complexity: O(log n) - We eliminate half of our
    # search space in every iteration.

    # Space Complexity: O(1) - We only maintain three pointer variables.