class Solution:
    def search(self, nums: list[int], target: int) -> int:

        # set the pointers
        l, r = 0, len(nums) - 1

        # while loop to keep going until both pointers point to 1 element or cross each other
        while l <= r:
            # calculate the midpoint
            mid = (l + r) // 2

            # check to see if this number at index mid is equal to our target
            if nums[mid] == target:
                return mid
            
            # check if we are on the left sorted array
            # and then update pointer accordingly
            if nums[l] <= nums[mid]:
                # check if our target is out the range of our left sorted array
                # then its in the other sorted array
                if target < nums[l] or target > nums[mid]:
                    l = mid + 1
                else:
                    # its on our current array
                    r = mid - 1
            else:
                # we are on the right sorted array
                # now check if we are out of the range of the array
                if target > nums[r] or target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            
        return -1
            
            # if our target is within the bounds of the left part of the array
             
