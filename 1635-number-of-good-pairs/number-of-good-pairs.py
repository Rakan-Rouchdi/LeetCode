class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        # a pair of indices where the numbers at those indices are equal and the second index is bigger than the first, index is always in increasing order
        hashMap = {}
        goodPairs = 0
        # key = num and value is frequency
        for i in range(len(nums)):
            if nums[i] not in hashMap:
                hashMap[nums[i]] = 0
            hashMap[nums[i]] += 1
        for num in hashMap.keys():
            goodPairs += (hashMap[num] * (hashMap[num] - 1)) // 2
        return goodPairs
        
            
        