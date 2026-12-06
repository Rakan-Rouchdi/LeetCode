class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        from collections import Counter
        # a pair of indices where the numbers at those indices are equal and the second index is bigger than the first, index is always in increasing order
        hashMap = Counter(nums)
        goodPairs = 0
        # key = num and value is frequency
        for num in hashMap.keys():
            goodPairs += (hashMap[num] * (hashMap[num] - 1)) // 2
        return goodPairs
        
            
        